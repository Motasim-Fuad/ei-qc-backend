from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class FabricCreate(BaseModel):
    style: str
    fabric_name: str
    supplier: str
    color: str
    lot_no: str
    roll_no: str
    actual_length: float
    contract_length: float
    total_points: int = 0
    points_per_100yd: float = 0.0
    result: str
    inspector: str

class FabricResponse(FabricCreate):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True