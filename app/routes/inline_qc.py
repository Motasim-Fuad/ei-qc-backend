from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.inline_qc import InlineQC, InlineDefect
from app.schemas.inline_qc import InlineQCCreate, InlineQCResponse
from typing import List

router = APIRouter()

@router.post("/", response_model=InlineQCResponse)
def create(data: InlineQCCreate, db: Session = Depends(get_db)):
    defects = data.defects
    item = InlineQC(**data.model_dump(exclude={"defects"}))
    db.add(item)
    db.commit()
    db.refresh(item)
    for d in defects:
        defect = InlineDefect(**d.model_dump(), inspection_id=item.id)
        db.add(defect)
    db.commit()
    return item

@router.get("/", response_model=List[InlineQCResponse])
def get_all(db: Session = Depends(get_db)):
    return db.query(InlineQC).all()


@router.get("/summary")
def get_summary(db: Session = Depends(get_db)):
    total = db.query(InlineQC).count()
    total_defects = db.query(InlineDefect).count()
    avg_defects = round((total_defects / total), 2) if total > 0 else 0
    return {"total_checks": total, "total_defects": total_defects, "avg_defects_per_check": avg_defects}