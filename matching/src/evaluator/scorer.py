"""
WASTEX - 6-Parameter Weighted Scoring Engine
Author: Aravint

This is the mathematical core of the WASTEX matching system.
It calculates a normalised score (0–100) for each compatible
candidate across six dimensions and combines them into a
single Overall Match Score using the defined weights.

SCORING WEIGHTS
───────────────
  Profit Score         30%  — Net economic value after all costs
  Transport Score      20%  — Lower transport cost = higher score
  Compatibility Score  20%  — Resource quality fit and spec match
  Quantity Score       15%  — How well seller qty matches buyer needs
  Distance Score       10%  — Proximity (shorter = better)
  Environmental Score   5%  — Sustainability tier of the pathway

Each sub-score is normalised to a 0–100 scale before weighting.
"""

import logging
from typing import Any

logger = logging.getLogger(__name__)

# ── Scoring Weights ────────────────────────────────────────────────────────
WEIGHTS = {
    "profit":        0.30,
    "transport":     0.20,
    "compatibility": 0.20,
    "quantity":      0.15,
    "distance":      0.10,
    "environment":   0.05,
}

# ── Environmental tier mapping ─────────────────────────────────────────────
ENV_TIER_SCORES = {
    "high":   100.0,
    "medium":  60.0,
    "low":     25.0,
}

# ── Constants ──────────────────────────────────────────────────────────────
MAX_ECONOMIC_VALUE_INR   = 2000.0   # INR/ton — upper bound for normalisation
MAX_TRANSPORT_COST_INR   = 5000.0   # INR/ton — anything above this scores 0
MAX_DISTANCE_KM          = 500.0    # km       — above this, distance score = 0
SUSTAINABILITY_MAX_RATING = 5.0     # scale used by DB buyers


def score_candidate(
    candidate: dict,
    est_value_per_ton: float,
    est_cost_per_ton: float,
    env_tier: str,
    quantity_kg: float,
    moisture_percent: float = 0.0,
    contaminants: str = "",
) -> dict:
    """
    Calculates all six sub-scores and the weighted overall score
    for a single candidate buyer.

    Parameters
    ----------
    candidate          : enriched + filtered candidate dict
    est_value_per_ton  : market value from KnowledgeSeed (INR/ton)
    est_cost_per_ton   : processing cost from KnowledgeSeed (INR/ton)
    env_tier           : 'High' / 'Medium' / 'Low' from KnowledgeSeed
    quantity_kg        : seller's quantity in kg
    moisture_percent   : seller's moisture %
    contaminants       : contaminant description text

    Returns
    -------
    dict with all sub-scores, overall_score, and the raw metrics
    """
    quantity_tons  = quantity_kg / 1000.0
    transport_cost = candidate.get("transport_cost_per_ton", 0.0)
    buying_price   = candidate.get("buying_price_per_ton", est_value_per_ton * 0.9)
    distance_km    = candidate.get("distance_km", 0.0)
    capacity_tons  = (candidate.get("monthly_capacity", 1000.0)) / 1000.0
    sust_rating    = candidate.get("sustainability_rating", 3.0)

    # ── 1. Profit Score (30%) ──────────────────────────────────────────────
    # Net profit = buyer's price - processing cost - transport cost
    net_profit = buying_price - est_cost_per_ton - transport_cost
    # Normalize against the realistic max profit for THIS specific pathway.
    # Theoretical max = buyer pays full market value with zero transport cost.
    max_possible_profit = max(est_value_per_ton - est_cost_per_ton, 1.0)
    profit_score = _normalise(net_profit, 0.0, max_possible_profit)

    # ── 2. Transport Score (20%) ───────────────────────────────────────────
    # Lower transport cost = higher score (inverse normalisation)
    transport_score = _normalise_inverse(transport_cost, 0.0, MAX_TRANSPORT_COST_INR)

    # ── 3. Compatibility Score (20%) ───────────────────────────────────────
    # Composed of:
    #   a. Sustainability rating (40%)
    #   b. Moisture penalty      (30%)
    #   c. Resource match bonus  (30%)
    sust_component = (sust_rating / SUSTAINABILITY_MAX_RATING) * 100.0
    moisture_max   = _parse_moisture_limit_from_candidate(candidate)
    if moisture_max > 0:
        moisture_margin   = max(0.0, moisture_max - moisture_percent)
        moisture_component = min(100.0, (moisture_margin / moisture_max) * 100.0)
    else:
        moisture_component = 85.0    # no moisture spec = comfortable default

    resource_match_component = 100.0   # candidate survived the compatibility filter

    compatibility_score = (
        0.40 * sust_component +
        0.30 * moisture_component +
        0.30 * resource_match_component
    )
    compatibility_score = round(min(100.0, compatibility_score), 2)

    # ── 4. Quantity Score (15%) ────────────────────────────────────────────
    # Ideal: seller quantity = 10–50% of buyer monthly capacity.
    # Score falls off if seller is too small (< 1%) or too large (>100%).
    if capacity_tons > 0:
        ratio = quantity_tons / capacity_tons
        if ratio < 0.01:
            quantity_score = ratio * 100.0 / 0.01 * 40.0   # very small → poor score
        elif ratio <= 0.50:
            quantity_score = 100.0                           # sweet spot
        elif ratio <= 1.00:
            quantity_score = 100.0 - ((ratio - 0.50) / 0.50 * 30.0)   # slight overfit
        else:
            quantity_score = max(0.0, 70.0 - (ratio - 1.0) * 20.0)    # overfit → penalty
    else:
        quantity_score = 50.0

    quantity_score = round(min(100.0, max(0.0, quantity_score)), 2)

    # ── 5. Distance Score (10%) ────────────────────────────────────────────
    distance_score = _normalise_inverse(distance_km, 0.0, MAX_DISTANCE_KM)

    # ── 6. Environmental Score (5%) ────────────────────────────────────────
    env_score = ENV_TIER_SCORES.get(env_tier.lower(), 50.0)

    # ── Overall Weighted Score ──────────────────────────────────────────────
    overall = round(
        WEIGHTS["profit"]        * profit_score +
        WEIGHTS["transport"]     * transport_score +
        WEIGHTS["compatibility"] * compatibility_score +
        WEIGHTS["quantity"]      * quantity_score +
        WEIGHTS["distance"]      * distance_score +
        WEIGHTS["environment"]   * env_score,
        2,
    )

    return {
        "company_name":         candidate.get("company_name"),
        "industry":             candidate.get("industry"),
        "location_district":    candidate.get("location_district"),
        "location_state":       candidate.get("location_state"),
        "distance_km":          round(distance_km, 2),
        "transport_cost_per_ton": round(transport_cost, 2),
        "buying_price_per_ton": round(buying_price, 2),
        "net_profit_per_ton":   round(net_profit, 2),
        "monthly_capacity_kg":  candidate.get("monthly_capacity"),
        "sustainability_rating": sust_rating,
        "scores": {
            "profit":        round(profit_score, 2),
            "transport":     round(transport_score, 2),
            "compatibility": round(compatibility_score, 2),
            "quantity":      round(quantity_score, 2),
            "distance":      round(distance_score, 2),
            "environment":   round(env_score, 2),
        },
        "weights": WEIGHTS,
        "overall_score": overall,
        "_raw_candidate": candidate,
    }


def score_all_candidates(
    candidates: list[dict],
    est_value_per_ton: float,
    est_cost_per_ton: float,
    env_tier: str,
    quantity_kg: float,
    moisture_percent: float = 0.0,
    contaminants: str = "",
) -> list[dict]:
    """
    Scores every candidate and returns the full list of scored dicts.
    """
    scored = []
    for c in candidates:
        try:
            result = score_candidate(
                candidate        = c,
                est_value_per_ton= est_value_per_ton,
                est_cost_per_ton = est_cost_per_ton,
                env_tier         = env_tier,
                quantity_kg      = quantity_kg,
                moisture_percent = moisture_percent,
                contaminants     = contaminants,
            )
            scored.append(result)
        except Exception as exc:
            logger.warning(
                f"[Scorer] Failed to score '{c.get('company_name')}': {exc}"
            )
    logger.info(f"[Scorer] Scored {len(scored)} candidates.")
    return scored


# ── Utility helpers ───────────────────────────────────────────────────────────

def _normalise(value: float, min_val: float, max_val: float) -> float:
    """Linear normalisation to 0–100. Clamps below 0 and above 100."""
    if max_val == min_val:
        return 50.0
    score = (value - min_val) / (max_val - min_val) * 100.0
    return round(max(0.0, min(100.0, score)), 2)


def _normalise_inverse(value: float, min_val: float, max_val: float) -> float:
    """Inverse normalisation: lower value = higher score (0–100)."""
    if max_val == min_val:
        return 50.0
    score = (1.0 - (value - min_val) / (max_val - min_val)) * 100.0
    return round(max(0.0, min(100.0, score)), 2)


def _parse_moisture_limit_from_candidate(candidate: dict) -> float:
    """Extracts moisture limit from buyer's reject criteria."""
    import re
    criteria = candidate.get("strict_reject_criteria", "")
    match = re.search(r"[Mm]oisture\s*[>>=]+\s*(\d+\.?\d*)", criteria)
    if match:
        return float(match.group(1))
    return 0.0
