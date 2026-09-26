from sqlalchemy import Column, Integer, Float, String, DateTime
from sqlalchemy.sql import func
from .database import Base

class SellerInput(Base):
    __tablename__ = "seller_input"
    id = Column(Integer, primary_key=True)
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