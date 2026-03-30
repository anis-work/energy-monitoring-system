import os
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./energy_db.db")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class EnergyReading(Base):
    __tablename__ = "energy_readings"
    
    id = Column(Integer, primary_key=True, index=True)
    meter_name = Column(String, index=True)
    energy_kwh = Column(Float)
    timestamp = Column(DateTime(timezone=True), index=True)
    is_anomaly = Column(Integer, default=0) # 0 for normal, 1 for anomaly

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
