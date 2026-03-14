from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.repositories.vehicle_repository import VehicleRepository
from app.models.company import Company
from app.models.branch import Branch


class VehicleService:

    @staticmethod
    def create_vehicle(db: Session, vehicle_data):
        # Validate company exists
        company = db.query(Company).filter(Company.id == vehicle_data["company_id"]).first()
        if not company:
            raise HTTPException(status_code=404, detail="Company not found")

        # Validate branch belongs to company
        branch = db.query(Branch).filter(
            Branch.id == vehicle_data["branch_id"],
            Branch.company_id == vehicle_data["company_id"]
        ).first()

        if not branch:
            raise HTTPException(status_code=400, detail="Branch does not belong to company")

        return VehicleRepository.create(db, vehicle_data)

    @staticmethod
    def get_vehicle(db: Session, vehicle_id: int):
        vehicle = VehicleRepository.get_by_id(db, vehicle_id)
        if not vehicle:
            raise HTTPException(status_code=404, detail="Vehicle not found")
        return vehicle

    @staticmethod
    def list_vehicles(db: Session):
        return VehicleRepository.get_all(db)

    @staticmethod
    def update_vehicle(db: Session, vehicle_id: int, update_data):
        vehicle = VehicleRepository.get_by_id(db, vehicle_id)
        if not vehicle:
            raise HTTPException(status_code=404, detail="Vehicle not found")

        return VehicleRepository.update(db, vehicle, update_data)

    @staticmethod
    def delete_vehicle(db: Session, vehicle_id: int):
        vehicle = VehicleRepository.get_by_id(db, vehicle_id)
        if not vehicle:
            raise HTTPException(status_code=404, detail="Vehicle not found")

        VehicleRepository.delete(db, vehicle)