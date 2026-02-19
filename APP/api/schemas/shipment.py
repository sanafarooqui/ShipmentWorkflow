from datetime import datetime
from database.models import ShipmentStatus
from pydantic import BaseModel, Field

class BaseShipment(BaseModel):
    content: str = Field(max_length=100 ,description="Origin location of the shipment")
    destination: str | None = Field(default=None, description="Destination location of the shipment")
    weight_kg: float = Field(lt = 25, description="Weight of the shipment in kilograms")


class ShipmentCreate(BaseShipment):
    pass

class ShipmentUpdate(BaseModel):
    status: ShipmentStatus = Field(default="Pending", description="Current status of the shipment") 
    estimated_delivery: datetime | None = Field(default=None, description="Estimated delivery date of the shipment")

class ShipmentRead(BaseShipment):
    shipment_id: int = Field(description="Unique identifier for the shipment")
    status: ShipmentStatus = Field(default="Pending", description="Current status of the shipment")
    estimated_delivery: datetime | None = Field(default=None, description="Estimated delivery date of the shipment")