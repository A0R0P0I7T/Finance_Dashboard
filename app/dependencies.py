from fastapi import Depends
from fastapi.security import HTTPBearer
from app.auth import decode_token

security = HTTPBearer()

def get_current_user(user = Depends(security)):
    token = user.credentials
    payload = decode_token(token)
    return payload 