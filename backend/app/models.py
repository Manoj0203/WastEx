from sqlalchemy import Column, Integer, Float, String, DateTime
from sqlalchemy.sql import func
from .database import Base
from pgvector.sqlalchemy import Vector

class KnowledgeSeed(Base):
    __tablename__ = "knowledge_seed"
    waste_input = Column(String, primary_key=True)
    recovered_resource = Column(String, primary_key=True)
    required_process = Column(String, primary_key=True)
    reject_criteria = Column(String)
    min_qty = Column(Integer)
    unit = Column(String)
    transport_type = Column(String)
    est_cost_per_ton = Column(Float)
    est_value_per_ton = Column(Float)
    env_tier = Column(String)
    embedding = Column(Vector(384))

class SellerInput(Base):
    __tablename__ = "seller_input"
    id = Column(Integer, primary_key=True)
    user_name = Column(String)
    waste_type = Column(String)
    quantity = Column(Float)
    unit = Column(String)
    moisture = Column(Float)
    contaminants = Column(String)
    state = Column(String)
    district = Column(String)
    created_at = Column(DateTime, server_default=func.now())

class BuyerInput(Base):
    __tablename__ = "buyer_input"
    id = Column(Integer, primary_key=True)
    company_name = Column(String)
    industry = Column(String)
    target_waste_type = Column(String)
    monthly_capacity = Column(Float)
    max_distance_km = Column(Float)
    buying_price_per_ton = Column(Float)
    strict_reject_criteria = Column(String)
    location_state = Column(String)
    location_district = Column(String)
    sustainability_rating = Column(Float)
    created_at = Column(DateTime, server_default=func.now())