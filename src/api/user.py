from fastapi import APIRouter, status
from typing import List

from src.schemas.user import UserResponse, UserCreate, UserUpdate

router = APIRouter()


@router.post('/users/', response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate):
    pass


@router.get('/users/', response_model=List[UserResponse], status_code=status.HTTP_200_OK)
async def get_all_users():
    pass


@router.get('/users/{user_id}', response_model=UserResponse, status_code=status.HTTP_200_OK)
async def get_user(user_id: int):
    pass


@router.put('/users/{user_id}', response_model=UserResponse, status_code=status.HTTP_200_OK)
async def update_user(user_id: int, user_update: UserUpdate):
    pass


@router.delete('/users/{user_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int):
    pass