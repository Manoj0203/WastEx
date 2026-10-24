from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .database import get_db, engine
from . import models

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))
from ai.ai_reasoning import generate_reasoning
from matching.src.services.match_service import run_matching

try:
    from ai.ai_search import semantic_search_seller_waste
except ImportError:
    semantic_search_seller_waste = None

@app.post("/seller")
def add_seller(user_name: str, waste_type: str, quantity: float, unit: str, moisture: float, contaminants: str, state: str, district: str, db: Session = Depends(get_db)):
    item = models.SellerInput(user_name=user_name.strip().lower(), waste_type=waste_type, quantity=quantity, unit=unit, moisture=moisture, contaminants=contaminants, state=state, district=district)
    db.add(item)
    db.commit()
    if semantic_search_seller_waste is not None:
        matches = semantic_search_seller_waste(waste_type, db)
    else:
        matches = []
    
    pathways = []
    for match in matches:
        pathways.append({
            "waste_input":        match.waste_input,
            "recovered_resource": match.recovered_resource,
            "required_process":   match.required_process,
            "est_value_per_ton":  match.est_value_per_ton,
            "est_cost_per_ton":   match.est_cost_per_ton,
            "env_tier":           match.env_tier,
            "reject_criteria":    match.reject_criteria,
            "transport_type":     match.transport_type,
        })
        
    seller_data = {
        "waste_type":   waste_type,
        "quantity":     quantity,
        "unit":         unit,
        "moisture":     moisture,
        "contaminants": contaminants,
        "state":        state,
        "district":     district
    }
    
    reasoning = generate_reasoning(seller_data, pathways)
        
    # ── Aravint's Dynamic Matching Engine ─────────────────────────────────
    quantity_kg = quantity if unit.lower() in ("kg", "kgs") else quantity * 1000.0
    
    matching_result = {"success": False, "top_recommendation": None, "ranked_list": []}
    if pathways:
        # Try EVERY pathway and pick the one with the BEST overall match score.
        # This ensures a nearby buyer with good profit beats a high-value but very distant buyer.
        best_score   = -1
        best_result  = None
        best_pathway = None
    
        for pathway in pathways:
            try:
                result = run_matching(
                    recovered_resource = pathway.get("recovered_resource", waste_type),
                    seller_location    = district or state,
                    quantity_kg        = quantity_kg,
                    est_value_per_ton  = float(pathway.get("est_value_per_ton") or 100.0),
                    est_cost_per_ton   = float(pathway.get("est_cost_per_ton")  or 20.0),
                    env_tier           = pathway.get("env_tier", "Medium"),
                    transport_type     = pathway.get("transport_type", "Dry Bulk"),
                    moisture_percent   = float(moisture or 0.0),
                    contaminants       = contaminants or "",
                    reject_criteria    = pathway.get("reject_criteria", ""),
                    search_radius_km   = 2000.0,
                    top_k              = 5,
                    db_session         = db,
                )
                top   = result.get("top_recommendation")
                score = top["overall_score"] if top else 0
                print(f"[MATCHING] Pathway '{pathway.get('recovered_resource')}' score={score}")
                if result.get("success") and score > best_score:
                    best_score   = score
                    best_result  = result
                    best_pathway = pathway.get("recovered_resource")
            except Exception as exc:
                import traceback
                print(f"[MATCHING ERROR] '{pathway.get('recovered_resource')}': {exc}")
                traceback.print_exc()
    
        if best_result:
            matching_result = best_result
            print(f"\n[MATCHING] Best pathway: '{best_pathway}' | Score: {best_score}")
        else:
            matching_result = {"success": False, "error": "No pathway produced a valid match.", "top_recommendation": None, "ranked_list": []}
    
    
    return {
        "status":            "saved",
        "possible_pathways": pathways,
        "reasoning":         reasoning,
        "matching":          matching_result,
    }

@app.get("/seller")
def get_seller_submissions(user_name: str, db: Session = Depends(get_db)):
    items = (
        db.query(models.SellerInput)
        .filter(models.SellerInput.user_name == user_name.strip().lower())
        .order_by(models.SellerInput.created_at.desc())
        .all()
    )
    return [
        {
            "id": item.id,
            "waste_type": item.waste_type,
            "quantity": item.quantity,
            "unit": item.unit,
            "moisture": item.moisture,
            "contaminants": item.contaminants,
            "state": item.state,
            "district": item.district,
            "created_at": item.created_at.isoformat(),
        }
        for item in items
    ]

@app.post("/buyer")
def add_buyer(
    company_name: str, industry: str, target_waste_type: str,
    monthly_capacity: float, max_distance_km: float, buying_price_per_ton: float,
    strict_reject_criteria: str, location_state: str, location_district: str,
    sustainability_rating: float, db: Session = Depends(get_db)
):
    item = models.BuyerInput(
        company_name=company_name, industry=industry, target_waste_type=target_waste_type,
        monthly_capacity=monthly_capacity, max_distance_km=max_distance_km,
        buying_price_per_ton=buying_price_per_ton, strict_reject_criteria=strict_reject_criteria,
        location_state=location_state, location_district=location_district,
        sustainability_rating=sustainability_rating
    )
    db.add(item)
    db.commit()
    return {"status": "saved"}