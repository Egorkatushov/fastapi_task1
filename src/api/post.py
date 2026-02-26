from fastapi import APIRouter, status
from typing import List, Optional

from src.schemas.post import PostResponse, PostCreate, PostUpdate

router = APIRouter()


@router.post('/posts/', response_model=PostResponse, status_code=status.HTTP_201_CREATED)
async def create_post(post: PostCreate):
    pass


@router.get('/posts/', response_model=List[PostResponse], status_code=status.HTTP_200_OK)
async def get_all_posts(category_id: Optional[int] = None, location_id: Optional[int] = None, author_id: Optional[int] = None):
    pass


@router.get('/posts/{post_id}', response_model=PostResponse, status_code=status.HTTP_200_OK)
async def get_post(post_id: int):
    pass


@router.put('/posts/{post_id}', response_model=PostResponse, status_code=status.HTTP_200_OK)
async def update_post(post_id: int, post_update: PostUpdate):
    pass


@router.delete('/posts/{post_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(post_id: int):
    pass