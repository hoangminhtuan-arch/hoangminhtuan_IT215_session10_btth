from fastapi import FastAPI, Depends, status, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from sqlalchemy.orm import Session

from database import get_db
import shipment_services

app = FastAPI()

class CreateShipment(BaseModel):
    tracking_number: str = Field(..., min_length=1)

class ShipmentResponse(BaseModel):
    id: int
    tracking_number: str
    status: str

    class Config:
        from_attributes = True

@app.post("/shipments", status_code=status.HTTP_201_CREATED, response_model=ShipmentResponse)
def create_shipment(payload: CreateShipment, db: Session = Depends(get_db)):
    existing_shipment = shipment_services.get_shipment_by_tracking_number(db, payload.tracking_number)
    if existing_shipment:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã vận đơn này đã được khởi tạo trước đó"
        )
    
    try:
        new_shipment = shipment_services.add_shipment(db, payload.tracking_number)
        return new_shipment
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@app.get("/shipments", status_code=status.HTTP_200_OK, response_model=List[ShipmentResponse])
def get_shipments(db: Session = Depends(get_db)):
    shipments = shipment_services.get_all_shipments(db)
    return shipments