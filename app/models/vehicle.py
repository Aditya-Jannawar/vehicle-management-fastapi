from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base
from app.db.mixins import TimestampMixin

class Vehicle(Base, TimestampMixin):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)
    vehicle_no = Column(String(50), unique=True, index=True, nullable=False)
    vehicle_type = Column(String(100), nullable=False)
    is_active = Column(Boolean, default=True)

    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    branch_id = Column(Integer, ForeignKey("branches.id"), nullable=False)
    assigned_driver_id = Column(Integer, ForeignKey("drivers.id"), nullable=True)

    company = relationship("Company", back_populates="vehicles")
    branch = relationship("Branch", back_populates="vehicles")
    driver = relationship("Driver", back_populates="vehicles")
    gps_logs = relationship("GPSLog", back_populates="vehicle")
