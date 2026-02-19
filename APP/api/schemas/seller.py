
from pydantic import BaseModel

from typing import Optional
from pydantic.networks import EmailStr

class SellerBase(BaseModel):
    name: str
    email: EmailStr
 

class SellerRead(SellerBase):
    seller_id: int

   # phone: Optional[str] = None
   # address: Optional[str] = None

class SellerCreate(SellerBase):
    password: str  
