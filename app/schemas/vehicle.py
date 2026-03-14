from pydantic import BaseModel
from typing import Optional

class VehicleBase(BaseModel):
    vehicle_no: str
    vehicle_type: str
    company_id: int
    branch_id: int
    assigned_driver_id: Optional[int] = None


class VehicleCreate(VehicleBase):
    pass


class VehicleUpdate(BaseModel):
    vehicle_type: Optional[str] = None
    assigned_driver_id: Optional[int] = None
    is_active: Optional[bool] = None


class VehicleResponse(VehicleBase):
    id: int
    is_active: bool

    class Config:
        from_attributes = True