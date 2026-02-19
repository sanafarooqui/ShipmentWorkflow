from datetime import datetime, timedelta
import jwt
from api.schemas import seller
from config import jwt_settings

def generateAccessToken(data: dict,
                        expires_delta: timedelta | None = timedelta(days=1)) -> str:
    token = jwt.encode(
            payload = {
                **data,
                "exp":datetime.now() + expires_delta,
                     },
                algorithm=jwt_settings.JWT_ALGORITHM,
                key=jwt_settings.JWT_SECRET_KEY)
    
    return token

def decodeAccessToken(token: str) -> dict:
    try:
        payload = jwt.decode(
            token,
            key=jwt_settings.JWT_SECRET_KEY,
            algorithms=[jwt_settings.JWT_ALGORITHM]
        )
        return payload
    except jwt.ExpiredSignatureError:
        raise Exception("Token has expired")
    except jwt.InvalidTokenError:
        raise Exception("Invalid token")
