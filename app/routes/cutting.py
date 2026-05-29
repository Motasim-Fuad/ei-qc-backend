from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.cutting import CuttingInspection
from app.schemas.cutting import CuttingCreate, CuttingResponse
from typing import List

router = APIRouter()

@router.post("/", response_model=CuttingResponse)
def create(data: CuttingCreate, db: Session = Depends(get_db)):
    item = CuttingInspection(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.get("/", response_model=List[CuttingResponse])
def get_all(db: Session = Depends(get_db)):
    return db.query(CuttingInspection).all()