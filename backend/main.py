from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
from database import Base, engine, get_db, EnergyReading
from pydantic import BaseModel
import datetime

# Create tables if they don't exist (In production, use Alembic)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Industrial Energy Monitoring API")

class EnergyReadingSchema(BaseModel):
    meter_name: str
    energy_kwh: float
    timestamp: datetime.datetime
    is_anomaly: int

    class Config:
        from_attributes = True

@app.get("/")
def read_root():
    return {"status": "Industrial Energy Monitoring System API is running."}

@app.get("/api/v1/metrics", response_model=List[EnergyReadingSchema])
def get_metrics(limit: int = 100, db: Session = Depends(get_db)):
    """Fetch the latest energy readings."""
    readings = db.query(EnergyReading).order_by(EnergyReading.timestamp.desc()).limit(limit).all()
    return readings

@app.get("/api/v1/summary")
def get_summary(db: Session = Depends(get_db)):
    """Get total energy consumption per meter."""
    summary = db.query(
        EnergyReading.meter_name,
        func.sum(EnergyReading.energy_kwh).label("total_kwh")
    ).group_by(EnergyReading.meter_name).all()
    
    return [{"meter_name": row[0], "total_kwh": row[1]} for row in summary]

@app.get("/api/v1/anomalies", response_model=List[EnergyReadingSchema])
def get_anomalies(limit: int = 50, db: Session = Depends(get_db)):
    """Fetch detected anomalies."""
    readings = db.query(EnergyReading).filter(EnergyReading.is_anomaly == 1).order_by(EnergyReading.timestamp.desc()).limit(limit).all()
    return readings
