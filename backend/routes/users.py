from fastapi import APIRouter
from pydantic import BaseModel
router = APIRouter()

@router.get("/profile/{user_id}")
def get_profile(user_id: int):
    return {"user_id": user_id, "message": "Profile endpoint - connect to DB"}

@router.post("/create")
def create_user(data: dict):
    return {"message": "User created", "data": data}