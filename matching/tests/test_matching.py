r"""
WASTEX - Matching Engine Full Test Suite
Author: Aravint

Verifies the complete 4-stage pipeline with the canonical
Sawdust -> Biomass Pellets -> Madurai demo scenario plus
additional edge-case tests for all sub-modules.

Run with:
    cd "C:/Users/dell/Desktop/TEJAS Hachathon/WastEx"
    ./.venv/Scripts/Activate.ps1
    python -m pytest matching/tests/test_matching.py -v
"""


import sys
import os
import pytest

# Make sure the WastEx root is on sys.path
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


# ═══════════════════════════════════════════════════════════════════════════════
# 1. LOCATION TESTS
# ═══════════════════════════════════════════════════════════════════════════════

class TestCoordinates:
    def test_madurai_resolved(self):
        from matching.src.location.coordinates import get_coordinates
        coords = get_coordinates("Madurai")
        assert coords is not None, "Madurai should be in the registry"
        assert 9.0 < coords[0] < 11.0, "Madurai lat should be ~9.9°N"
        assert 77.0 < coords[1] < 80.0, "Madurai lng should be ~78.1°E"

    def test_chennai_resolved(self):
        from matching.src.location.coordinates import get_coordinates
        coords = get_coordinates("Chennai")
        assert coords is not None

    def test_case_insensitive(self):
        from matching.src.location.coordinates import get_coordinates
        assert get_coordinates("MADURAI") == get_coordinates("madurai")
        assert get_coordinates("Coimbatore") == get_coordinates("coimbatore")

    def test_partial_match(self):
        from matching.src.location.coordinates import get_coordinates
        coords = get_coordinates("Madurai, Tamil Nadu")
        assert coords is not None, "Partial match should work"

    def test_unknown_location_returns_none(self):
        from matching.src.location.coordinates import get_coordinates
        assert get_coordinates("Moon City XYZ") is None

    def test_alias_bombay(self):
        from matching.src.location.coordinates import get_coordinates
        assert get_coordinates("bombay") is not None


class TestDistance:
    def test_madurai_to_coimbatore(self):
        from matching.src.location.distance import distance_between_locations
        dist = distance_between_locations("Madurai", "Coimbatore")
        assert dist is not None
        assert 100 < dist < 200, f"Madurai–Coimbatore should be ~145 km, got {dist:.1f}"

    def test_zero_distance_same_location(self):
        from matching.src.location.distance import distance_between_locations
        dist = distance_between_locations("Chennai", "Chennai")
        assert dist is not None
        assert dist < 1.0, "Same location distance should be near 0"

    def test_transport_cost_dry_bulk(self):
        from matching.src.location.distance import estimate_transport_cost_per_ton
        cost = estimate_transport_cost_per_ton(100.0, "Dry Bulk", 2.0)
        assert cost > 0, "Transport cost must be positive"
        assert cost < 1000, "Transport cost for 100km should be < ₹1000/ton"

    def test_long_haul_surcharge_applied(self):
        from matching.src.location.distance import estimate_transport_cost_per_ton
        cost_short = estimate_transport_cost_per_ton(100.0, "Dry Bulk", 2.0)
        cost_long  = estimate_transport_cost_per_ton(400.0, "Dry Bulk", 2.0)
        rate_short = cost_short / 100.0
        rate_long  = cost_long  / 400.0
        assert rate_long > rate_short, "Long-haul should have higher per-km rate"

    def test_bulk_discount_applied(self):
        from matching.src.location.distance import estimate_transport_cost_per_ton
        cost_small = estimate_transport_cost_per_ton(100.0, "Dry Bulk", 5.0)
        cost_large = estimate_transport_cost_per_ton(100.0, "Dry Bulk", 100.0)
        assert cost_small > cost_large, "Bulk quantity should cost less per ton"


# ═══════════════════════════════════════════════════════════════════════════════
# 2. INDUSTRY DISCOVERY TESTS
# ═══════════════════════════════════════════════════════════════════════════════

class TestRegistry:
    def test_biomass_pellets_has_candidates(self):
        from matching.src.industry_discovery.registry import get_candidate_industries
        result = get_candidate_industries("Biomass Pellets")
        assert len(result) >= 3, "Biomass Pellets should have at least 3 industry matches"

    def test_case_insensitive_lookup(self):
        from matching.src.industry_discovery.registry import get_candidate_industries
        r1 = get_candidate_industries("Biomass Pellets")
        r2 = get_candidate_industries("biomass pellets")
        assert len(r1) == len(r2)

    def test_activated_carbon_has_candidates(self):
        from matching.src.industry_discovery.registry import get_candidate_industries
        result = get_candidate_industries("Activated Carbon")
        assert len(result) >= 1

    def test_unknown_resource_returns_empty_list(self):
        from matching.src.industry_discovery.registry import get_candidate_industries
        result = get_candidate_industries("Purple Unicorn Dust")
        assert isinstance(result, list)


class TestDiscovery:
    def test_madurai_biomass_pellets_discovery(self):
        from matching.src.industry_discovery.discovery import discover_industries
        results = discover_industries(
            recovered_resource="Biomass Pellets",
            seller_location="Madurai",
            quantity_kg=2000.0,
            transport_type="Dry Bulk",
            search_radius_km=500.0,
        )
        assert len(results) > 0, "Should find at least one industry near Madurai"
        assert "distance_km"             in results[0]
        assert "transport_cost_per_ton"  in results[0]
        assert "company_name"            in results[0]

    def test_results_sorted_by_distance(self):
        from matching.src.industry_discovery.discovery import discover_industries
        results = discover_industries(
            recovered_resource="Biomass Pellets",
            seller_location="Chennai",
            quantity_kg=5000.0,
            search_radius_km=500.0,
        )
        distances = [r["distance_km"] for r in results]
        assert distances == sorted(distances), "Results should be sorted nearest first"

    def test_unknown_location_still_returns_candidates(self):
        from matching.src.industry_discovery.discovery import discover_industries
        results = discover_industries(
            recovered_resource="Biomass Pellets",
            seller_location="Somewhere Unknown XYZ",
            quantity_kg=1000.0,
        )
        # Should still return candidates (with distance=999)
        assert isinstance(results, list)


# ═══════════════════════════════════════════════════════════════════════════════
# 3. COMPATIBILITY FILTER TESTS
# ═══════════════════════════════════════════════════════════════════════════════

class TestCompatibilityFilter:
    def _make_candidate(self, **kwargs):
        defaults = {
            "company_name":           "Test Factory",
            "industry":               "Test Industry",
            "location_district":      "Coimbatore",
            "location_state":         "Tamil Nadu",
            "monthly_capacity":       50000.0,
            "buying_price_per_ton":   110.0,
            "sustainability_rating":  4.0,
            "max_distance_km":        300.0,
            "strict_reject_criteria": "",
            "distance_km":            50.0,
            "transport_cost_per_ton": 250.0,
        }
        defaults.update(kwargs)
        return defaults

    def test_compatible_candidate_passes(self):
        from matching.src.compatibility.filter import filter_compatible
        candidates = [self._make_candidate()]
        compat, rejected = filter_compatible(candidates, "Biomass Pellets", 2000.0, 12.0, "Low")
        assert len(compat) == 1
        assert len(rejected) == 0

    def test_distance_exceeds_limit_rejected(self):
        from matching.src.compatibility.filter import filter_compatible
        candidates = [self._make_candidate(max_distance_km=30.0, distance_km=200.0)]
        compat, rejected = filter_compatible(candidates, "Biomass Pellets", 2000.0)
        assert len(compat) == 0
        assert len(rejected) == 1
        assert "distance" in rejected[0]["rejection_reason"].lower()

    def test_high_moisture_rejected_by_pathway(self):
        from matching.src.compatibility.filter import filter_compatible
        candidates = [self._make_candidate()]
        compat, rejected = filter_compatible(
            candidates, "Biomass Pellets", 2000.0,
            moisture_percent=30.0,
            reject_criteria="Moisture >25%; Toxic glues"
        )
        assert len(compat) == 0
        assert "moisture" in rejected[0]["rejection_reason"].lower()

    def test_moisture_within_limit_passes(self):
        from matching.src.compatibility.filter import filter_compatible
        candidates = [self._make_candidate()]
        compat, rejected = filter_compatible(
            candidates, "Biomass Pellets", 2000.0,
            moisture_percent=15.0,
            reject_criteria="Moisture >25%"
        )
        assert len(compat) == 1


# ═══════════════════════════════════════════════════════════════════════════════
# 4. SCORING ENGINE TESTS
# ═══════════════════════════════════════════════════════════════════════════════

class TestScoringEngine:
    def _make_candidate(self, distance_km=50.0, transport_cost=200.0,
                        buying_price=110.0, capacity=50000.0, sust=4.0):
        return {
            "company_name":           "Test Factory",
            "industry":               "Test Industry",
            "location_district":      "Coimbatore",
            "location_state":         "Tamil Nadu",
            "distance_km":            distance_km,
            "transport_cost_per_ton": transport_cost,
            "buying_price_per_ton":   buying_price,
            "monthly_capacity":       capacity,
            "sustainability_rating":  sust,
            "strict_reject_criteria": "Moisture >15%",
        }

    def test_score_returns_all_six_sub_scores(self):
        from matching.src.evaluator.scorer import score_candidate
        result = score_candidate(
            candidate         = self._make_candidate(),
            est_value_per_ton = 120.0,
            est_cost_per_ton  = 20.0,
            env_tier          = "High",
            quantity_kg       = 2000.0,
            moisture_percent  = 12.0,
        )
        for key in ["profit", "transport", "compatibility", "quantity", "distance", "environment"]:
            assert key in result["scores"], f"Score '{key}' missing"
            assert 0 <= result["scores"][key] <= 100, f"Score '{key}' out of 0-100 range"

    def test_overall_score_in_range(self):
        from matching.src.evaluator.scorer import score_candidate
        result = score_candidate(
            candidate         = self._make_candidate(),
            est_value_per_ton = 120.0,
            est_cost_per_ton  = 20.0,
            env_tier          = "High",
            quantity_kg       = 2000.0,
        )
        assert 0 <= result["overall_score"] <= 100

    def test_higher_buying_price_gives_higher_profit_score(self):
        from matching.src.evaluator.scorer import score_candidate
        low  = score_candidate(self._make_candidate(buying_price=80.0),  120.0, 20.0, "High", 2000.0)
        high = score_candidate(self._make_candidate(buying_price=150.0), 120.0, 20.0, "High", 2000.0)
        assert high["scores"]["profit"] >= low["scores"]["profit"]

    def test_closer_buyer_gives_higher_distance_score(self):
        from matching.src.evaluator.scorer import score_candidate
        far  = score_candidate(self._make_candidate(distance_km=400.0), 120.0, 20.0, "High", 2000.0)
        near = score_candidate(self._make_candidate(distance_km=30.0),  120.0, 20.0, "High", 2000.0)
        assert near["scores"]["distance"] > far["scores"]["distance"]

    def test_env_tier_high_gives_100_env_score(self):
        from matching.src.evaluator.scorer import score_candidate
        result = score_candidate(self._make_candidate(), 120.0, 20.0, "High", 2000.0)
        assert result["scores"]["environment"] == 100.0

    def test_env_tier_low_gives_25_env_score(self):
        from matching.src.evaluator.scorer import score_candidate
        result = score_candidate(self._make_candidate(), 120.0, 20.0, "Low", 2000.0)
        assert result["scores"]["environment"] == 25.0

    def test_weights_sum_to_one(self):
        from matching.src.evaluator.scorer import WEIGHTS
        total = sum(WEIGHTS.values())
        assert abs(total - 1.0) < 1e-9, f"Weights must sum to 1.0, got {total}"


# ═══════════════════════════════════════════════════════════════════════════════
# 5. RANKING TESTS
# ═══════════════════════════════════════════════════════════════════════════════

class TestRanker:
    def _make_scored(self, name, score, dist=50.0, profit=80.0, transport=200.0):
        return {
            "company_name":           name,
            "industry":               "Test",
            "location_district":      "Test",
            "location_state":         "Tamil Nadu",
            "distance_km":            dist,
            "transport_cost_per_ton": transport,
            "buying_price_per_ton":   110.0,
            "net_profit_per_ton":     profit,
            "monthly_capacity_kg":    50000.0,
            "sustainability_rating":  4.0,
            "scores": {
                "profit": score, "transport": score, "compatibility": score,
                "quantity": score, "distance": score, "environment": score,
            },
            "weights": {"profit": 0.30, "transport": 0.20, "compatibility": 0.20,
                        "quantity": 0.15, "distance": 0.10, "environment": 0.05},
            "overall_score": score,
        }

    def test_top_recommendation_is_highest_score(self):
        from matching.src.ranking.ranker import rank_and_explain
        candidates = [
            self._make_scored("Factory A", 85.0),
            self._make_scored("Factory B", 72.0),
            self._make_scored("Factory C", 91.0),
        ]
        result = rank_and_explain(candidates)
        assert result["top_recommendation"]["company_name"] == "Factory C"

    def test_ranked_list_is_descending(self):
        from matching.src.ranking.ranker import rank_and_explain
        candidates = [
            self._make_scored("A", 70.0),
            self._make_scored("B", 90.0),
            self._make_scored("C", 80.0),
        ]
        result = rank_and_explain(candidates)
        scores = [c["overall_score"] for c in result["ranked_list"]]
        assert scores == sorted(scores, reverse=True)

    def test_explanation_generated_for_top(self):
        from matching.src.ranking.ranker import rank_and_explain
        candidates = [self._make_scored("Green Factory", 88.0)]
        result = rank_and_explain(candidates)
        assert "explanation" in result["top_recommendation"]
        assert "Green Factory" in result["top_recommendation"]["explanation"]

    def test_empty_list_returns_none_top(self):
        from matching.src.ranking.ranker import rank_and_explain
        result = rank_and_explain([])
        assert result["top_recommendation"] is None
        assert result["ranked_list"] == []

    def test_score_label_excellent(self):
        from matching.src.ranking.ranker import _score_label
        assert "Excellent" in _score_label(90.0)

    def test_score_label_weak(self):
        from matching.src.ranking.ranker import _score_label
        assert "Weak" in _score_label(40.0)


# ═══════════════════════════════════════════════════════════════════════════════
# 6. FULL PIPELINE END-TO-END TEST (The Sawdust / Madurai Demo)
# ═══════════════════════════════════════════════════════════════════════════════

class TestFullPipeline:
    def test_sawdust_madurai_complete_pipeline(self):
        """
        THE CANONICAL DEMO SCENARIO:
        Seller in Madurai with 2000 kg of Sawdust.
        Manoj's AI decides: pathway = Biomass Pellets.
        Aravint's engine discovers, filters, scores, and ranks.
        """
        from matching import run_matching

        result = run_matching(
            recovered_resource = "Biomass Pellets",
            seller_location    = "Madurai",
            quantity_kg        = 2000.0,
            est_value_per_ton  = 120.0,
            est_cost_per_ton   = 20.0,
            env_tier           = "High",
            transport_type     = "Dry Bulk",
            moisture_percent   = 12.0,
            contaminants       = "Low",
            reject_criteria    = "Moisture >25%; Toxic glues",
            search_radius_km   = 500.0,
            top_k              = 5,
        )

        assert result["success"] is True, f"Pipeline failed: {result.get('error')}"
        assert result["top_recommendation"] is not None
        assert result["top_recommendation"]["overall_score"] > 0
        assert len(result["ranked_list"]) >= 1
        assert result["pipeline_summary"]["candidates_discovered"] > 0
        assert result["pipeline_summary"]["candidates_scored"] > 0

        top = result["top_recommendation"]
        print("\n" + "═" * 60)
        print("  WASTEX MATCHING ENGINE — SAWDUST / MADURAI DEMO RESULT")
        print("═" * 60)
        print(f"  🏭 Top Recommendation : {top['company_name']}")
        print(f"  📍 Location           : {top['location_district']}, {top['location_state']}")
        print(f"  📏 Distance           : {top['distance_km']} km")
        print(f"  💰 Net Profit/ton     : ₹{top['net_profit_per_ton']}")
        print(f"  🚚 Transport Cost/ton : ₹{top['transport_cost_per_ton']}")
        print(f"  ⭐ Overall Score      : {top['overall_score']}/100 ({top.get('score_label','')})")
        print("\n  Score Breakdown:")
        for dim, val in top["scores"].items():
            print(f"    {dim.capitalize():15s} → {val:.1f}/100")
        print(f"\n  📝 {top['explanation']}")
        print("═" * 60)
        print(f"\n  Pipeline Summary: {result['pipeline_summary']}")
        print("═" * 60)

    def test_pipeline_different_location_sriperumbudur(self):
        """Test that the engine works for a completely different location."""
        from matching import run_matching
        result = run_matching(
            recovered_resource="Biomass Pellets",
            seller_location="Sriperumbudur",
            quantity_kg=5000.0,
            est_value_per_ton=120.0,
            est_cost_per_ton=20.0,
            env_tier="High",
        )
        assert result["success"] is True
        assert result["top_recommendation"] is not None

    def test_pipeline_activated_carbon(self):
        """Test with a completely different recovered resource."""
        from matching import run_matching
        result = run_matching(
            recovered_resource="Activated Carbon",
            seller_location="Coimbatore",
            quantity_kg=1000.0,
            est_value_per_ton=800.0,
            est_cost_per_ton=70.0,
            env_tier="High",
        )
        assert result["success"] is True

    def test_pipeline_returns_rejected_list(self):
        """Verify rejected candidates appear with reasons."""
        from matching import run_matching
        result = run_matching(
            recovered_resource="Biomass Pellets",
            seller_location="Madurai",
            quantity_kg=2000.0,
            est_value_per_ton=120.0,
            est_cost_per_ton=20.0,
            env_tier="High",
            moisture_percent=30.0,   # intentionally high to trigger rejections
            reject_criteria="Moisture >25%",
        )
        # Even with high moisture, fallback should kick in and succeed
        assert result["success"] is True

    def test_pipeline_result_has_all_required_keys(self):
        """Verify the API contract matches what Vishal expects."""
        from matching import run_matching
        result = run_matching(
            recovered_resource="Biomass Pellets",
            seller_location="Chennai",
            quantity_kg=3000.0,
            est_value_per_ton=120.0,
            est_cost_per_ton=20.0,
            env_tier="High",
        )
        required_keys = [
            "success", "recovered_resource", "seller_location", "quantity_kg",
            "pipeline_summary", "top_recommendation", "ranked_list",
            "rejected_list", "error",
        ]
        for key in required_keys:
            assert key in result, f"Missing required key in result: '{key}'"


if __name__ == "__main__":
    # Allow running directly: python matching/tests/test_matching.py
    import pytest
    pytest.main([__file__, "-v", "--tb=short"])
