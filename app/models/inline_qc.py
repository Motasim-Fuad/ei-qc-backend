from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base

class InlineQC(Base):
    __tablename__ = "inline_qc"
    id = Column(Integer, primary_key=True, index=True)
    line = Column(String)
    style = Column(String)
    operator_id = Column(String)
    operation = Column(String)
    check_number = Column(Integer)
    created_at = Column(DateTime, server_default=func.now())
    defects = relationship("InlineDefect", back_populates="inspection")

class InlineDefect(Base):
    __tablename__ = "inline_defects"
    id = Column(Integer, primary_key=True, index=True)
    inspection_id = Column(Integer, ForeignKey("inline_qc.id"))
    defect_type = Column(String)
    count = Column(Integer, default=1)
    photo_url = Column(String, nullable=True)
    inspection = relationship("InlineQC", back_populates="defects")