from sqlmodel import SQLModel, Field
from enum import Enum
from datetime import datetime
from pydantic import EmailStr



class ShipmentStatus(str, Enum):
    PENDING = "Pending"
    IN_TRANSIT = "In Transit"
    DELIVERED = "Delivered"
    CANCELLED = "Cancelled"
    RETURNED = "Returned"

class Shipment(SQLModel, table=True):
    __tabelename__ = "shipment"

    shipment_id: int = Field(default=None, primary_key=True)
    content: str
    destination: str | None = Field(default=None, description="Destination location of the shipment")
    weight_kg: float = Field(lt = 25, description="Weight of the shipment in kilograms")
    status: ShipmentStatus
    estimated_delivery: datetime | None = Field(default=None, description="Estimated delivery date of the shipment")

class Seller(SQLModel, table=True):
    __tablename__ = "seller"

    seller_id: int = Field(default=None, primary_key=True)
    name: str
    email: EmailStr
    password_hash: str
   # phone_number: str | None = Field(default=None, description="Contact phone number of the seller")
   # address: str | None = Field(default=None, description="Physical address of the seller")