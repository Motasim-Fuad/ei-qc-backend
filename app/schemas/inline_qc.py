from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

class InlineDefectCreate(BaseModel):
    defect_type: str
    count: int = 1
    photo_url: Optional[str] = None

class InlineQCCreate(BaseModel):
    line: str
    style: str
    operator_id: str
    operation: str
    check_number: int
    defects: List[InlineDefectCreate] = []

class InlineQCResponse(BaseModel):
    id: int
    line: str
    style: str
    operator_id: str
    operation: str
    check_number: int
    created_at: datetime
    class Config:
        from_attributes = True