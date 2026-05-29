from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.fabric import FabricInspection
from app.schemas.fabric import FabricCreate, FabricResponse
from typing import List

router = APIRouter()

@router.post("/", response_model=FabricResponse)
def create(data: FabricCreate, db: Session = Depends(get_db)):
    item = FabricInspection(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.get("/", response_model=List[FabricResponse])
def get_all(db: Session = Depends(get_db)):
    return db.query(FabricInspection).all()