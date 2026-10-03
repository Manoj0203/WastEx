"""
WASTEX - Compatibility Filter
Author: Aravint

Performs strict, rule-based elimination of candidate industries that
cannot technically accept the recovered resource under the given conditions.

A candidate is REJECTED if ANY of the following hard constraints are violated:
  1. Reject criteria match     — material's known contaminants appear in reject list.
  2. Quantity below minimum    — seller's quantity < buyer's monthly_capacity minimum.
  3. Distance limit exceeded   — buyer's max_distance_km < actual distance.

All rejections are logged with a clear, human-readable reason so the
frontend can optionally display "Why didn't this factory qualify?"
"""

import logging
from typing import Any

logger = logging.getLogger(__name__)

# Minimum plausible % of monthly capacity the seller quantity must cover.
# Buyers won't bother for extremely small deliveries.
MINIMUM_CAPACITY_FRACTION = 0.0001   # 0.01% of monthly capacity


def filter_compatible(
    candidates: list[dict],
    recovered_resource: str,
    quantity_kg: float,
    moisture_percent: float = 0.0,
    contaminants: str = "",
    reject_criteria: str = "",
) -> tuple[list[dict], list[dict]]:
    """
    Splits candidate list into (compatible, rejected).

    Parameters
    ----------
    candidates         : enriched candidate list from discovery.py
    recovered_resource : the recovered resource (e.g. 'Biomass Pellets')
    quantity_kg        : seller's quantity in kg
    moisture_percent   : seller's reported moisture %
    contaminants       : free-text description of contaminants (e.g. 'Low')
    reject_criteria    : pathway-level reject criteria from KnowledgeSeed
                         (e.g. 'Moisture >25%; Toxic glues')

    Returns
    -------
    compatible : list[dict]  — candidates that passed all checks
    rejected   : list[dict]  — candidates with 'rejection_reason' added
    """
    quantity_tons = quantity_kg / 1000.0
    compatible: list[dict] = []
    rejected: list[dict] = []

    # Parse pathway-level moisture limit from reject_criteria string
    pathway_max_moisture = _parse_moisture_limit(reject_criteria)
    # Parse pathway-level toxic keywords
    pathway_toxic_keywords = _parse_toxic_keywords(reject_criteria)

    for candidate in candidates:
        rejection_reason = _evaluate_candidate(
            candidate=candidate,
            quantity_tons=quantity_tons,
            moisture_percent=moisture_percent,
            contaminants=contaminants,
            pathway_max_moisture=pathway_max_moisture,
            pathway_toxic_keywords=pathway_toxic_keywords,
        )

        if rejection_reason:
            c = dict(candidate)
            c["rejection_reason"] = rejection_reason
            rejected.append(c)
            logger.debug(
                f"[Filter] REJECTED '{candidate.get('company_name')}': {rejection_reason}"
            )
        else:
            compatible.append(candidate)
            logger.debug(
                f"[Filter] PASSED  '{candidate.get('company_name')}'"
            )

    logger.info(
        f"[Filter] {len(compatible)} compatible, {len(rejected)} rejected "
        f"from {len(candidates)} candidates for '{recovered_resource}'."
    )
    return compatible, rejected


# ── Internal helpers ──────────────────────────────────────────────────────────

def _evaluate_candidate(
    candidate: dict,
    quantity_tons: float,
    moisture_percent: float,
    contaminants: str,
    pathway_max_moisture: float,
    pathway_toxic_keywords: list[str],
) -> str:
    """Returns rejection reason string, or '' if compatible."""

    buyer_reject = candidate.get("strict_reject_criteria", "")
    buyer_max_dist = candidate.get("max_distance_km", 99999.0)
    actual_dist = candidate.get("distance_km", 0.0)
    monthly_capacity_tons = candidate.get("monthly_capacity", 0.0) / 1000.0

    # 1. Distance check
    if actual_dist > buyer_max_dist:
        return (
            f"Distance {actual_dist:.0f} km exceeds buyer's maximum "
            f"delivery radius of {buyer_max_dist:.0f} km."
        )

    # 2. Quantity check — buyer won't take trivially small quantities
    if monthly_capacity_tons > 0 and quantity_tons < monthly_capacity_tons * MINIMUM_CAPACITY_FRACTION:
        return (
            f"Seller quantity {quantity_tons:.2f} tons is too small for "
            f"this buyer's scale ({monthly_capacity_tons:.0f} tons/month)."
        )

    # 3. Moisture check against pathway-level limit
    if pathway_max_moisture > 0 and moisture_percent > pathway_max_moisture:
        return (
            f"Material moisture {moisture_percent}% exceeds "
            f"pathway limit of {pathway_max_moisture}%."
        )

    # 4. Buyer-specific reject criteria moisture check
    buyer_max_moisture = _parse_moisture_limit(buyer_reject)
    if buyer_max_moisture > 0 and moisture_percent > buyer_max_moisture:
        return (
            f"Material moisture {moisture_percent}% exceeds this "
            f"buyer's maximum of {buyer_max_moisture}%."
        )

    # 5. Toxic / contamination keyword check (pathway level)
    for kw in pathway_toxic_keywords:
        if kw and kw.lower() in contaminants.lower():
            return f"Contaminant '{kw}' matches pathway reject criteria."

    # 6. Buyer-specific toxic keyword check
    for kw in _parse_toxic_keywords(buyer_reject):
        if kw and kw.lower() in contaminants.lower():
            return (
                f"Contaminant '{kw}' violates this buyer's "
                f"strict reject criteria."
            )

    return ""   # All checks passed


def _parse_moisture_limit(criteria_str: str) -> float:
    """
    Extracts numeric moisture limit from a reject criteria string.
    e.g. 'Moisture >25%; Toxic glues' -> 25.0
    Returns 0.0 if no moisture limit found.
    """
    import re
    match = re.search(r"[Mm]oisture\s*[>>=]+\s*(\d+\.?\d*)", criteria_str)
    if match:
        return float(match.group(1))
    return 0.0


def _parse_toxic_keywords(criteria_str: str) -> list[str]:
    """
    Extracts contaminant keywords from reject criteria.
    Splits on semicolons and ignores moisture-related parts.
    """
    keywords = []
    for part in criteria_str.split(";"):
        part = part.strip()
        if part and "moisture" not in part.lower() and ">" not in part:
            keywords.append(part)
    return keywords
