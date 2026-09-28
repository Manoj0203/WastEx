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
from ai.ai_search import semantic_search_seller_waste
from ai.ai_reasoning import generate_reasoning

@app.post("/seller")
def add_seller(waste_type: str, quantity: float, unit: str, moisture: float, contaminants: str, state: str, district: str, db: Session = Depends(get_db)):
    item = models.SellerInput(waste_type=waste_type, quantity=quantity, unit=unit, moisture=moisture, contaminants=contaminants, state=state, district=district)
    db.add(item)
    db.commit()
    matches = semantic_search_seller_waste(waste_type, db)
    
    pathways = []
    for match in matches:
        pathways.append({
            "waste_input": match.waste_input,
            "recovered_resource": match.recovered_resource,
            "required_process": match.required_process,
            "est_value_per_ton": match.est_value_per_ton,
            "env_tier": match.env_tier
        })
        
    seller_data = {
        "waste_type": waste_type,
        "quantity": quantity,
        "unit": unit,
        "moisture": moisture,
        "contaminants": contaminants,
        "state": state,
        "district": district
    }
    
    reasoning = generate_reasoning(seller_data, pathways)
        
    return {"status": "saved", "possible_pathways": pathways, "reasoning": reasoning}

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