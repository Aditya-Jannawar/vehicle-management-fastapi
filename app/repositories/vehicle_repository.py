from sqlalchemy.orm import Session
from app.models.vehicle import Vehicle

class VehicleRepository:

    @staticmethod
    def create(db: Session, vehicle_data):
        vehicle = Vehicle(**vehicle_data)
        db.add(vehicle)
        db.commit()
        db.refresh(vehicle)
        return vehicle

    @staticmethod
    def get_by_id(db: Session, vehicle_id: int):
        return db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()

    @staticmethod
    def get_all(db: Session):
        return db.query(Vehicle).all()

    @staticmethod
    def update(db: Session, vehicle, update_data):
        for key, value in update_data.items():
            setattr(vehicle, key, value)
        db.commit()
        db.refresh(vehicle)
        return vehicle

    @staticmethod
    def delete(db: Session, vehicle):
        db.delete(vehicle)
        db.commit()
    
    # @staticmethod
    # def get_vehicle_by_number(db: Session, vehicle_no: str):
    #     result = db.execute(
    #         text("SELECT * FROM vehicles WHERE vehicle_no = :v_no"),
    #         {"v_no": vehicle_no}
    #     )
    #     return result.fetchone()