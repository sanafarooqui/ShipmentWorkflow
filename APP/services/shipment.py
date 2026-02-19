from datetime import datetime, timedelta
from http.client import HTTPException
from api.schemas import shipment
from api.schemas.shipment import ShipmentCreate, ShipmentUpdate
from database import session
from database.models import Shipment, ShipmentStatus
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import status


class ShipmentService:

    def __init__(self,session : AsyncSession):
        self.session = session

    async def get(self, id: int) -> Shipment | None:
        return await self.session.get(Shipment, id)
        
    async def add(self, shipment_create: ShipmentCreate) -> Shipment:
        new_shipment = Shipment(**shipment_create.model_dump(),
                            status = ShipmentStatus.PENDING,
                            estimated_delivery = datetime.now() + timedelta(days=7)
                            )
        self.session.add(new_shipment)
        await self.session.commit()
        await self.session.refresh(new_shipment)
   
        return new_shipment
    
    async def update(self, id: int, shipment_update: dict) -> Shipment | None:

        shipment = await self.session.get(Shipment, id)
    
        if shipment is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Shipment not found")
    
        shipment.sqlmodel_update(shipment_update)
        self.session.add(shipment)
        await self.session.commit()
        await self.session.refresh(shipment)
        return shipment

    
    async def delete(self, id: int) -> bool:
         shipment = await self.session.get(Shipment, id)
         if shipment is None:
             raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Shipment not found")
         await self.session.delete(shipment)
         await self.session.commit()
         return {"detail": "Shipment deleted successfully"}