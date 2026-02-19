
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from api.schemas.seller import SellerCreate
from database.models import Seller
from passlib.context import CryptContext
from sqlalchemy import select
from fastapi import status
from datetime import datetime, timedelta
import jwt
from config import jwt_settings
from services.utils import generateAccessToken

# Use bcrypt_sha256 to avoid bcrypt's 72-byte password length limit
password_context = CryptContext(schemes=["bcrypt_sha256"], deprecated="auto")

class SellerService:
    def __init__(self,session : AsyncSession):
        self.session = session

    async def get_seller(self, id: int):
        # Implementation to get a seller by ID
        pass

    async def add(self, credentials:SellerCreate) -> Seller:
        # Implementation to add a new seller
        seller = Seller(
            **credentials.model_dump(exclude=["password"]),
            password_hash=password_context.hash(credentials.password)
        )
        
        self.session.add(seller)
        await self.session.commit()
        await self.session.refresh(seller)
        return seller
    
    async def token(self, email: str, password: str) -> str | None:
        # Implementation to authenticate a seller
        query = await self.session.execute(
            select(Seller).where(Seller.email == email)
        )
        seller = query.scalars().first()
        
        if seller is None or password_context.verify(password, seller.password_hash) is False:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                  detail="Seller not found")
        
        token = generateAccessToken({"data": {
            "name": seller.name, 
            "email": seller.email,
            }
            })
        
        return token
    
        