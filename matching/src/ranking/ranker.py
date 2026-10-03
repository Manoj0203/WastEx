"""
WASTEX - Ranking & Explainability Engine
Author: Aravint

Sorts scored candidates by overall_score (descending) and generates
rich, human-readable explanations for each ranked position.

The explanations are designed to be rendered directly in Sai's
frontend dashboard — answering the judge's question:
  "Why did WASTEX pick this factory over others?"
"""

import logging
from typing import Any

logger = logging.getLogger(__name__)


def rank_and_explain(
    scored_candidates: list[dict],
    top_k: int = 5,
) -> dict:
    """
    Ranks scored candidates and generates a full, explainable recommendation.

    Parameters
    ----------
    scored_candidates : list of scored dicts from scorer.py
    top_k             : how many top results to include in the response

    Returns
    -------
    {
        "top_recommendation": { ...full scored dict + explanation },
        "ranked_list":        [ ...top_k ranked scored dicts with explanations ],
        "total_evaluated":    int,
    }
    """
    if not scored_candidates:
        logger.warning("[Ranker] No scored candidates to rank.")
        return {
            "top_recommendation": None,
            "ranked_list": [],
            "total_evaluated": 0,
        }

    # Sort descending by overall_score
    ranked = sorted(
        scored_candidates,
        key=lambda x: x.get("overall_score", 0.0),
        reverse=True,
    )

    # Annotate each with rank and explanation
    explained = []
    for rank_pos, candidate in enumerate(ranked[:top_k], start=1):
        candidate["rank"] = rank_pos
        candidate["explanation"] = _generate_explanation(candidate, rank_pos, ranked)
        candidate["score_label"] = _score_label(candidate["overall_score"])
        explained.append(candidate)

    top = explained[0] if explained else None

    logger.info(
        f"[Ranker] Ranked {len(ranked)} candidates. "
        f"Top match: '{top['company_name'] if top else 'N/A'}' "
        f"with score {top['overall_score'] if top else 0:.1f}/100"
    )

    return {
        "top_recommendation": top,
        "ranked_list": explained,
        "total_evaluated": len(scored_candidates),
    }


# ── Explanation Generator ─────────────────────────────────────────────────────

def _generate_explanation(
    candidate: dict,
    rank_pos: int,
    all_ranked: list[dict],
) -> str:
    """
    Generates a clear, judge-friendly paragraph explaining why this
    candidate ranked where it did.
    """
    name     = candidate.get("company_name", "This buyer")
    industry = candidate.get("industry", "industry")
    dist     = candidate.get("distance_km", 0.0)
    state    = candidate.get("location_state", "")
    scores   = candidate.get("scores", {})
    overall  = candidate.get("overall_score", 0.0)
    profit   = candidate.get("net_profit_per_ton", 0.0)
    transport= candidate.get("transport_cost_per_ton", 0.0)
    capacity = (candidate.get("monthly_capacity_kg", 0) or 0) / 1000.0

    # ── Identify strongest and weakest dimensions ──────────────────────────
    score_names = {
        "profit":        f"Net Profit (₹{profit:.0f}/ton)",
        "transport":     f"Transport Efficiency",
        "compatibility": f"Technical Compatibility",
        "quantity":      f"Quantity Fit",
        "distance":      f"Geographic Proximity ({dist:.0f} km)",
        "environment":   f"Environmental Benefit",
    }
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    top_dimension   = score_names.get(sorted_scores[0][0], "")  if sorted_scores    else ""
    top_dim_val     = sorted_scores[0][1]                        if sorted_scores    else 0
    weak_dimension  = score_names.get(sorted_scores[-1][0], "") if len(sorted_scores) > 1 else ""
    weak_dim_val    = sorted_scores[-1][1]                      if len(sorted_scores) > 1 else 0

    # ── Comparison to next candidate ──────────────────────────────────────
    comparison_note = ""
    if rank_pos == 1 and len(all_ranked) > 1:
        runner_up = all_ranked[1]
        score_diff = overall - runner_up.get("overall_score", 0.0)
        comparison_note = (
            f" This recommendation leads the runner-up "
            f"({runner_up.get('company_name', 'second choice')}) "
            f"by {score_diff:.1f} overall score points."
        )
    elif rank_pos > 1:
        leader = all_ranked[0]
        score_diff = leader.get("overall_score", 0.0) - overall
        comparison_note = (
            f" It trails the top recommendation "
            f"({leader.get('company_name', 'top choice')}) "
            f"by {score_diff:.1f} points."
        )

    # ── Build the explanation ──────────────────────────────────────────────
    rank_word = {1: "top", 2: "second", 3: "third"}.get(rank_pos, f"#{rank_pos}")
    capacity_note = f" It can absorb up to {capacity:.0f} tons/month." if capacity > 0 else ""

    if rank_pos == 1:
        # Full explanation for #1
        capacity_note = f" It can absorb up to {capacity:.0f} tons/month." if capacity > 0 else ""
        explanation = (
            f"{name} is the top recommendation. "
            f"Its strongest dimension is {top_dimension}. "
            f"Net profit is ₹{profit:.0f}/ton after ₹{transport:.0f}/ton transport costs."
            f"{capacity_note}"
        )
    else:
        # Shorter explanation for 2nd and 3rd
        rank_str = "2nd" if rank_pos == 2 else "3rd" if rank_pos == 3 else f"{rank_pos}th"
        explanation = f"Ranked {rank_str} due to lower overall score compared to the top match. "
        if weak_dim_val < 50 and weak_dimension:
            explanation += f"The main limiting factor is {weak_dimension}."
        elif weak_dim_val >= 50:
             explanation += f"A good alternative, though slightly less optimal."

    return explanation


def _score_label(overall_score: float) -> str:
    """Returns a human-readable quality label for the overall score."""
    if overall_score >= 85:
        return "🌟 Excellent Match"
    elif overall_score >= 70:
        return "👍 Good Match"
    elif overall_score >= 55:
        return "⚖️ Fair Match"
    else:
        return "❌ Weak Match"
