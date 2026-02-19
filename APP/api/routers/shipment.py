from fastapi import APIRouter
from fastapi import HTTPException, status
from typing import Any
from datetime import datetime, timedelta

from sqlalchemy import update

from sqlalchemy import update
from api.dependencies import ShipmentDep
from database import session
from database.session import SessionDep
from database.models import Shipment, ShipmentStatus
from api.schemas.shipment import ShipmentRead
from api.schemas.shipment import ShipmentCreate, ShipmentRead, ShipmentUpdate
from services.shipment import ShipmentService 

router = APIRouter(prefix="/shipment",tags=["Shipment"])

@router.get("/" , response_model = ShipmentRead)
async def getShipment(id:int, service : ShipmentDep) -> Any:

    #shipment = db.get_shipment_by_id(id)
    shipment = await service.get(id)
    if shipment is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Shipment not found")

    return shipment

@router.post("/", status_code=status.HTTP_201_CREATED)
async def createShipment(shipment: ShipmentCreate , service:ShipmentDep) -> dict[str, int]:
    # Simulate saving the shipment to a database
    # new_id = db.insert_shipment(shipment)
    new_shipment = await service.add(shipment)
   
    return {"shipment_id": new_shipment.shipment_id}


@router.patch("/" , response_model=ShipmentRead)
async def updateShipmentStatus(id:int, update_shipment: ShipmentUpdate , service:ShipmentDep) -> Any:
    # Simulate updating the shipment status in a database  
    update = update_shipment.model_dump(exclude_none=True)
        
    if not update:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, 
                                detail="No fields provided for update")
    
    shipment = await service.update(id, update)
   
    return shipment

@router.delete("/")
async def deleteShipment(id:int, service:ShipmentDep) -> dict[str,Any]:
    # Simulate deleting the shipment from a database  
    result = await service.delete(id)
    return result
