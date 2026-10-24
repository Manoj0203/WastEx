"""
WASTEX - Dynamic Industry Discovery Engine
Author: Aravint

Discovers candidate industries for a given recovered resource and
seller location.  It combines two data sources:
  1. Live registered buyers from the Neon PostgreSQL database.
  2. Built-in industry registry (always available, offline-capable).

Results are pre-enriched with distance, transport cost, and
coordinates so the downstream evaluator has everything it needs.
"""

from typing import Any, Optional
from matching.src.industry_discovery.registry import get_candidate_industries
from matching.src.location.distance import (
    haversine,
    estimate_transport_cost_per_ton,
)
from matching.src.location.coordinates import get_coordinates

import logging

logger = logging.getLogger(__name__)

# Radius within which candidates are considered (km)
DEFAULT_SEARCH_RADIUS_KM = 500.0


def discover_industries(
    recovered_resource: str,
    seller_location: str,
    quantity_kg: float,
    transport_type: str = "Dry Bulk",
    search_radius_km: float = DEFAULT_SEARCH_RADIUS_KM,
    db_session: Any = None,
) -> list[dict]:
    """
    Discovers and enriches candidate buyer industries for a given
    recovered resource and seller location.

    Steps:
      1. Pull candidates from built-in registry.
      2. Optionally pull live DB buyers if a session is provided.
      3. Deduplicate entries.
      4. Compute distance and transport cost for every candidate.
      5. Filter out candidates beyond search_radius_km.
      6. Sort by distance (nearest first).

    Returns a list of enriched candidate dicts, each containing:
      - All original profile fields
      - 'distance_km'            : float
      - 'transport_cost_per_ton' : float (INR)
      - 'seller_coords'          : (lat, lng)
      - 'buyer_coords'           : (lat, lng) or None
    """
    quantity_tons = quantity_kg / 1000.0

    # ── Step 1: Built-in registry candidates ──────────────────────────────
    registry_candidates = get_candidate_industries(recovered_resource)
    logger.info(
        f"[Discovery] Built-in registry returned {len(registry_candidates)} "
        f"candidates for '{recovered_resource}'"
    )

    # ── Step 2: Live DB candidates ─────────────────────────────────────────
    db_candidates = []
    if db_session is not None:
        try:
            db_candidates = _fetch_db_buyers(db_session, recovered_resource)
            logger.info(
                f"[Discovery] DB returned {len(db_candidates)} buyers for '{recovered_resource}'"
            )
        except Exception as exc:
            logger.warning(f"[Discovery] DB lookup failed, using registry only. Error: {exc}")

    # ── Step 3: Merge and deduplicate (by company name) ───────────────────
    seen_names: set[str] = set()
    all_candidates: list[dict] = []
    for candidate in db_candidates + registry_candidates:
        name = candidate.get("company_name", "").lower()
        if name not in seen_names:
            seen_names.add(name)
            all_candidates.append(dict(candidate))   # shallow copy

    if not all_candidates:
        logger.warning(
            f"[Discovery] No candidates found for resource: '{recovered_resource}'"
        )
        return []

    # ── Step 4: Resolve seller location ───────────────────────────────────
    seller_coords = get_coordinates(seller_location)
    if seller_coords is None:
        logger.warning(
            f"[Discovery] Could not resolve seller location '{seller_location}'. "
            f"Returning all candidates without distance filtering."
        )
        for c in all_candidates:
            c["distance_km"] = 999.0
            c["transport_cost_per_ton"] = estimate_transport_cost_per_ton(
                999.0, transport_type, quantity_tons
            )
            c["seller_coords"] = None
            c["buyer_coords"] = None
        return all_candidates

    # ── Step 5: Enrich each candidate with geo data ────────────────────────
    enriched: list[dict] = []
    for candidate in all_candidates:
        buyer_loc = candidate.get("location_district", "")
        buyer_state = candidate.get("location_state", "")
        buyer_coords = (
            get_coordinates(buyer_loc) or
            get_coordinates(f"{buyer_loc}, {buyer_state}") or
            get_coordinates(buyer_state)
        )

        if buyer_coords is not None:
            dist_km = haversine(*seller_coords, *buyer_coords)
        else:
            dist_km = 999.0   # Unknown → large penalty

        transport_cost = estimate_transport_cost_per_ton(
            dist_km, transport_type, quantity_tons
        )

        candidate["distance_km"] = round(dist_km, 2)
        candidate["transport_cost_per_ton"] = transport_cost
        candidate["seller_coords"] = seller_coords
        candidate["buyer_coords"] = buyer_coords
        enriched.append(candidate)

    # ── Step 6: Filter by radius ───────────────────────────────────────────
    within_radius = [c for c in enriched if c["distance_km"] <= search_radius_km]

    if not within_radius:
        logger.info(
            f"[Discovery] No candidates within {search_radius_km} km. "
            f"Expanding to include top 5 nearest."
        )
        enriched.sort(key=lambda x: x["distance_km"])
        within_radius = enriched[:5]

    # Sort nearest first
    within_radius.sort(key=lambda x: x["distance_km"])

    logger.info(
        f"[Discovery] Returning {len(within_radius)} candidates "
        f"within {search_radius_km} km of '{seller_location}'."
    )
    return within_radius


def _fetch_db_buyers(db_session: Any, recovered_resource: str) -> list[dict]:
    """
    Fetches registered buyers from the Neon database whose
    target_waste_type (or industry) partially matches the recovered resource.
    """
    try:
        from backend.app.models import BuyerInput
    except ImportError:
        from app.models import BuyerInput

    resource_lower = recovered_resource.lower()
    buyers = db_session.query(BuyerInput).all()

    results = []
    for b in buyers:
        # Match if target_waste_type or industry contains the resource keyword
        target = (b.target_waste_type or "").lower()
        industry = (b.industry or "").lower()
        if resource_lower in target or any(
            word in target for word in resource_lower.split()
        ) or resource_lower in industry:
            results.append({
                "id": f"DB-{b.id}",
                "company_name": b.company_name,
                "industry": b.industry,
                "location_district": b.location_district,
                "location_state": b.location_state,
                "monthly_capacity": b.monthly_capacity,
                "buying_price_per_ton": b.buying_price_per_ton,
                "sustainability_rating": b.sustainability_rating,
                "max_distance_km": b.max_distance_km,
                "strict_reject_criteria": b.strict_reject_criteria or "",
                "accepted_resources": [b.target_waste_type or recovered_resource],
                "source": "database",
            })
    return results
