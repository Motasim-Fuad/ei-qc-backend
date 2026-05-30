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


@router.get("/summary")
def get_summary(db: Session = Depends(get_db)):
    total = db.query(CuttingInspection).count()
    passed = db.query(CuttingInspection).filter(CuttingInspection.result == "PASS").count()
    failed = db.query(CuttingInspection).filter(CuttingInspection.result == "FAIL").count()
    rate = round((failed / total * 100), 2) if total > 0 else 0
    return {"total": total, "passed": passed, "failed": failed, "fail_rate": rate}