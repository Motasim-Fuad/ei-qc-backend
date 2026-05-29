from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from sqlalchemy.sql import func
from app.database import Base

class FabricInspection(Base):
    __tablename__ = "fabric_inspections"
    id = Column(Integer, primary_key=True, index=True)
    style = Column(String)
    fabric_name = Column(String)
    supplier = Column(String)
    color = Column(String)
    lot_no = Column(String)
    roll_no = Column(String)
    actual_length = Column(Float)
    contract_length = Column(Float)
    total_points = Column(Integer, default=0)
    points_per_100yd = Column(Float, default=0.0)
    result = Column(String)
    inspector = Column(String)
    created_at = Column(DateTime, server_default=func.now())