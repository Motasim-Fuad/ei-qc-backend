from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.database import Base

class EndlineQC(Base):
    __tablename__ = "endline_qc"

    id = Column(Integer, primary_key=True, index=True)
    line = Column(String)
    style = Column(String)
    color = Column(String)
    size = Column(String)
    status = Column(String)        # OK / DEFECT
    defect_type = Column(String, nullable=True)
    defect_group = Column(String, nullable=True)
    check_point = Column(String, nullable=True)
    inspector = Column(String)
    created_at = Column(DateTime, server_default=func.now())