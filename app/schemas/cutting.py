from pydantic import BaseModel
from datetime import datetime

class CuttingCreate(BaseModel):
    style: str
    cutting_table: str
    order_number: str
    fabric: str
    color: str
    spread_width: float
    spread_length: float
    ply: int
    color_shade: bool = False
    pile_direction: bool = False
    result: str
    inspector: str

class CuttingResponse(CuttingCreate):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True