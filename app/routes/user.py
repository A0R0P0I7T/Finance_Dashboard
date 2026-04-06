from fastapi import APIRouter
from app.schemas import User
from app.database import users_db
from app.auth import create_token

router = APIRouter()


@router.post("/user")
def create_user(user: User):
    users_db.append(user.dict())
    return {
        "message": "User created",
        "user": user
    }

@router.post("/login")
def login(user:User):
    token = create_token({
        "name" : user.name,
        "role" : user.role
    })
    return {"access token" : token}