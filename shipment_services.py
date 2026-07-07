from sqlalchemy.orm import Session
from models import ShipmentModel

def get_shipment_by_tracking_number(db: Session, tracking_number: str):
    return db.query(ShipmentModel).filter(ShipmentModel.tracking_number == tracking_number).first()

def get_all_shipments(db: Session):
    return db.query(ShipmentModel).all()

def add_shipment(db: Session, tracking_number: str):
    new_shipment = ShipmentModel(
        tracking_number=tracking_number
    )
    db.add(new_shipment)
    db.commit()
    db.refresh(new_shipment)
    return new_shipment