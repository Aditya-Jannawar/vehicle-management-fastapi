from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.db.base import Base
from app.db.mixins import TimestampMixin

class GPSLog(Base, TimestampMixin):
    __tablename__ = "gps_logs"

    id = Column(Integer, primary_key=True, index=True)

    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)
    driver_id = Column(Integer, ForeignKey("drivers.id"), nullable=True)

    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    location_text = Column(String(255))

    speed = Column(Float, default=0)
    fuel = Column(Float)
    battery_percentage = Column(Float)

    status = Column(String(50))  # running, idle, stop, inactive
    odometer = Column(Float)

    recorded_at = Column(DateTime(timezone=True), nullable=False)

    vehicle = relationship("Vehicle", back_populates="gps_logs")
    driver = relationship("Driver", back_populates="gps_logs")
