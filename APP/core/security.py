from fastapi.security import OAuth2PasswordBearer
from config import jwt_settings 

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/token")
