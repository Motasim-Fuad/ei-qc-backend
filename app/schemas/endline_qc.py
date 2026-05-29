from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class EndlineQCCreate(BaseModel):
    line: str
    style: str
    color: str
    size: str
    status: str
    defect_type: Optional[str] = None
    defect_group: Optional[str] = None
    check_point: Optional[str] = None
    inspector: str

class EndlineQCResponse(EndlineQCCreate):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True