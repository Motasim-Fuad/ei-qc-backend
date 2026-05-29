from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.endline_qc import EndlineQC
from app.schemas.endline_qc import EndlineQCCreate, EndlineQCResponse
from typing import List

router = APIRouter()

@router.post("/", response_model=EndlineQCResponse)
def create_inspection(data: EndlineQCCreate, db: Session = Depends(get_db)):
    inspection = EndlineQC(**data.model_dump())
    db.add(inspection)
    db.commit()
    db.refresh(inspection)
    return inspection

@router.get("/", response_model=List[EndlineQCResponse])
def get_all(db: Session = Depends(get_db)):
    return db.query(EndlineQC).all()

@router.get("/summary")
def get_summary(db: Session = Depends(get_db)):
    total = db.query(EndlineQC).count()
    ok = db.query(EndlineQC).filter(EndlineQC.status == "OK").count()
    defect = db.query(EndlineQC).filter(EndlineQC.status == "DEFECT").count()
    rate = round((defect / total * 100), 2) if total > 0 else 0
    return {"total": total, "ok": ok, "defect": defect, "defect_rate": rate}