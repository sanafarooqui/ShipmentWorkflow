from services.seller import SellerService
from services.shipment import ShipmentService
from fastapi import APIRouter, Depends, HTTPException, status
from typing import Any, Annotated
from database.session import get_session
from sqlalchemy.ext.asyncio import AsyncSession

SessionDep = Annotated[AsyncSession, Depends(get_session)]

def get_shipment_service(session: SessionDep) -> ShipmentService:
    return ShipmentService(session)

ShipmentDep = Annotated[ShipmentService, Depends(get_shipment_service)]


def get_seller_service(session: SessionDep) -> SellerService:
    return SellerService(session)

SellerDep = Annotated[SellerService, Depends(get_seller_service)]