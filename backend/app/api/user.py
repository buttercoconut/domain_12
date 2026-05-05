"""User API."""
from fastapi import APIRouter, HTTPException
from typing import List
from ..services.user_service import UserService
from ..models.user import UserCreate, UserOut

router = APIRouter()

@router.post("/", response_model=UserOut)
async def create_user(user: UserCreate):
    return UserService.create(user)

@router.get("/", response_model=List[UserOut])
async def list_users():
    return UserService.list_all()

@router.get("/{user_id}", response_model=UserOut)
async def get_user(user_id: int):
    user = UserService.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.delete("/{user_id}")
async def delete_user(user_id: int):
    success = UserService.delete(user_id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    return {"detail": "Deleted"}
