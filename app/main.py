from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routes import endline_qc, fabric, cutting, inline_qc

import app.models.fabric
import app.models.cutting
import app.models.inline_qc

Base.metadata.create_all(bind=engine)

app = FastAPI(title="EI QC System API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(endline_qc.router, prefix="/api/endline", tags=["EndLine QC"])
app.include_router(fabric.router, prefix="/api/fabric", tags=["Fabric"])
app.include_router(cutting.router, prefix="/api/cutting", tags=["Cutting"])
app.include_router(inline_qc.router, prefix="/api/inline", tags=["InLine QC"])

@app.get("/")
def root():
    return {"message": "EI QC System Running!"}