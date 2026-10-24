"""
WASTEX - Master Match Service
Author: Aravint

This is the single entry-point Vishal calls from backend/app/main.py.
It orchestrates the complete 4-stage matching pipeline:

  Stage 1: DISCOVER  — Find candidate industries near the seller location
  Stage 2: FILTER    — Eliminate technically incompatible candidates
  Stage 3: SCORE     — Run the 6-parameter weighted scoring algorithm
  Stage 4: RANK      — Sort, explain, and return the top recommendation

Usage in backend:
  from matching import run_matching
  result = run_matching(
      recovered_resource="Biomass Pellets",
      seller_location="Madurai",
      quantity_kg=2000.0,
      est_value_per_ton=120.0,
      est_cost_per_ton=20.0,
      env_tier="High",
      transport_type="Dry Bulk",
      moisture_percent=12.0,
      contaminants="Low",
      reject_criteria="Moisture >25%; Toxic glues",
      db_session=None,   # pass SQLAlchemy session to include DB buyers
  )
"""

import logging
from typing import Any, Optional

from matching.src.industry_discovery.discovery import discover_industries
from matching.src.compatibility.filter import filter_compatible
from matching.src.evaluator.scorer import score_all_candidates
from matching.src.ranking.ranker import rank_and_explain

logger = logging.getLogger(__name__)


def run_matching(
    recovered_resource:  str,
    seller_location:     str,
    quantity_kg:         float,
    est_value_per_ton:   float,
    est_cost_per_ton:    float,
    env_tier:            str,
    transport_type:      str   = "Dry Bulk",
    moisture_percent:    float = 0.0,
    contaminants:        str   = "",
    reject_criteria:     str   = "",
    search_radius_km:    float = 500.0,
    top_k:               int   = 5,
    db_session:          Any   = None,
) -> dict:
    """
    Runs the complete WASTEX 4-stage matching pipeline and returns a
    structured result ready for the frontend.

    Returns
    -------
    {
      "success":           bool,
      "recovered_resource": str,
      "seller_location":   str,
      "quantity_kg":       float,
      "pipeline_summary": {
          "candidates_discovered": int,
          "candidates_compatible": int,
          "candidates_rejected":   int,
          "candidates_scored":     int,
      },
      "top_recommendation": { ...full scored result with explanation },
      "ranked_list":        [ ...top_k scored results ],
      "rejected_list":      [ ...rejected candidates with reasons ],
      "error":              str or None,
    }
    """

    logger.info(
        f"[MatchService] START | resource='{recovered_resource}' | "
        f"location='{seller_location}' | qty={quantity_kg}kg | "
        f"value=₹{est_value_per_ton}/ton | cost=₹{est_cost_per_ton}/ton"
    )

    base_result = {
        "success":            False,
        "recovered_resource": recovered_resource,
        "seller_location":    seller_location,
        "quantity_kg":        quantity_kg,
        "pipeline_summary":   {},
        "top_recommendation": None,
        "ranked_list":        [],
        "rejected_list":      [],
        "error":              None,
    }

    try:
        # ── Stage 1: DISCOVER ──────────────────────────────────────────────
        candidates = discover_industries(
            recovered_resource = recovered_resource,
            seller_location    = seller_location,
            quantity_kg        = quantity_kg,
            transport_type     = transport_type,
            search_radius_km   = search_radius_km,
            db_session         = db_session,
        )
        n_discovered = len(candidates)
        logger.info(f"[MatchService] Stage 1 DISCOVER → {n_discovered} candidates")

        if n_discovered == 0:
            base_result["error"] = (
                f"No industries found for '{recovered_resource}' "
                f"near '{seller_location}'. "
                f"Consider expanding the search radius or registering new buyers."
            )
            base_result["pipeline_summary"] = {
                "candidates_discovered": 0,
                "candidates_compatible": 0,
                "candidates_rejected":   0,
                "candidates_scored":     0,
            }
            return base_result

        # ── Stage 2: FILTER ────────────────────────────────────────────────
        compatible, rejected = filter_compatible(
            candidates         = candidates,
            recovered_resource = recovered_resource,
            quantity_kg        = quantity_kg,
            moisture_percent   = moisture_percent,
            contaminants       = contaminants,
            reject_criteria    = reject_criteria,
        )
        n_compatible = len(compatible)
        n_rejected   = len(rejected)
        logger.info(
            f"[MatchService] Stage 2 FILTER → "
            f"{n_compatible} compatible, {n_rejected} rejected"
        )

        # If everything got filtered (very strict moisture or contamination),
        # relax and use all discovered candidates as a fallback.
        if n_compatible == 0:
            logger.warning(
                "[MatchService] All candidates rejected. Falling back to "
                "best-effort scoring with all discovered candidates."
            )
            compatible = candidates
            rejected   = []

        # ── Stage 3: SCORE ─────────────────────────────────────────────────
        scored = score_all_candidates(
            candidates       = compatible,
            est_value_per_ton= est_value_per_ton,
            est_cost_per_ton = est_cost_per_ton,
            env_tier         = env_tier,
            quantity_kg      = quantity_kg,
            moisture_percent = moisture_percent,
            contaminants     = contaminants,
        )
        n_scored = len(scored)
        logger.info(f"[MatchService] Stage 3 SCORE → {n_scored} candidates scored")

        # ── Stage 4: RANK ──────────────────────────────────────────────────
        ranking_result = rank_and_explain(scored, top_k=top_k)
        logger.info(
            f"[MatchService] Stage 4 RANK → Top: "
            f"'{ranking_result['top_recommendation']['company_name'] if ranking_result['top_recommendation'] else 'N/A'}'"
        )

        # ── Build clean rejected summary ───────────────────────────────────
        rejected_summary = [
            {
                "company_name":    r.get("company_name"),
                "location":        r.get("location_district"),
                "rejection_reason":r.get("rejection_reason"),
            }
            for r in rejected
        ]

        base_result.update({
            "success": True,
            "pipeline_summary": {
                "candidates_discovered": n_discovered,
                "candidates_compatible": n_compatible,
                "candidates_rejected":   n_rejected,
                "candidates_scored":     n_scored,
            },
            "top_recommendation": ranking_result["top_recommendation"],
            "ranked_list":        ranking_result["ranked_list"],
            "rejected_list":      rejected_summary,
            "total_evaluated":    ranking_result["total_evaluated"],
        })

        logger.info("[MatchService] Pipeline complete. SUCCESS.")
        return base_result

    except Exception as exc:
        logger.exception(f"[MatchService] FATAL ERROR: {exc}")
        base_result["error"] = f"Internal matching engine error: {str(exc)}"
        return base_result
