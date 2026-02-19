
from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from api.schemas.seller import SellerCreate, SellerRead
from database.models import Seller
from api.dependencies import SellerDep as SellerServiceDep
from fastapi import HTTPException, status
from typing import Annotated, Any
from core.security import oauth2_scheme
from services.utils import decodeAccessToken
from services.utils import decodeAccessToken

router = APIRouter(prefix="/seller",tags=["Seller"])

@router.post("/signup", response_model=SellerRead)
async def register_seller(seller: SellerCreate,
                    service : SellerServiceDep):
    # Simulate saving the seller to a database
    seller = await service.add(seller)

    return seller

@router.post("/token")
async def login_seller(
    request_form: Annotated[OAuth2PasswordRequestForm,Depends()],
    service : SellerServiceDep,
    ):
    # Simulate seller login
    token = await service.token(request_form.username, request_form.password)
    if token is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    return {"access_token": token,"token_type": "jwt"}

@router.get("/dashboard")
async def get_dashboard(
    token : Annotated[str, Depends(oauth2_scheme)]
    ) -> Any:
    # Simulate fetching dashboard data for the seller
    return decodeAccessToken(token)
