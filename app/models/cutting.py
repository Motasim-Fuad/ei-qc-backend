from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from sqlalchemy.sql import func
from app.database import Base

class CuttingInspection(Base):
    __tablename__ = "cutting_inspections"
    id = Column(Integer, primary_key=True, index=True)
    style = Column(String)
    cutting_table = Column(String)
    order_number = Column(String)
    fabric = Column(String)
    color = Column(String)
    spread_width = Column(Float)
    spread_length = Column(Float)
    ply = Column(Integer)
    color_shade = Column(Boolean, default=False)
    pile_direction = Column(Boolean, default=False)
    result = Column(String)
    inspector = Column(String)
    created_at = Column(DateTime, server_default=func.now())