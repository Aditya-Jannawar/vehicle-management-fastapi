from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base
from app.db.mixins import TimestampMixin

class Driver(Base, TimestampMixin):
    __tablename__ = "drivers"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    phone = Column(String(20))
    license_number = Column(String(100), unique=True)

    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    branch_id = Column(Integer, ForeignKey("branches.id"), nullable=False)

    company = relationship("Company", back_populates="drivers")
    branch = relationship("Branch", back_populates="drivers")
    vehicles = relationship("Vehicle", back_populates="driver")
    gps_logs = relationship("GPSLog", back_populates="driver")
