from pwdlib import PasswordHash
from datetime import datetime,timezone,timedelta
from app.core.config import settings
import jwt
from jwt.exceptions import InvalidTokenError

password_hasher = PasswordHash.recommended()

def hash_password(password:str) -> str:
    return password_hasher.hash(password)

def verify_password(password:str,hashed_password:str)-> bool:
    return password_hasher.verify(password,hashed_password)

def create_access_token(user_id:str)->str:
    now = datetime.now(timezone.utc)
    payload = {
        "sub":str(user_id),
        "iat":now,
        "exp":now + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
        "type":"access"
    }
    return jwt.encode(payload,settings.SECRET_KEY,algorithm=settings.ALGORITHM)

def decode_access_token(token:str)->str:
    payload = jwt.decode(token,settings.SECRET_KEY, algorithms=[settings.ALGORITHM],options={"require":["sub","exp","iat","type"]})

    if payload["type"]!="access":
        raise InvalidTokenError("Invalid Token type")

    return payload["sub"]