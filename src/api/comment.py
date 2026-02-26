from fastapi import APIRouter, status
from typing import List

from src.schemas.comment import CommentResponse, CommentCreate, CommentUpdate

router = APIRouter()


@router.post('/posts/{post_id}/comments/', response_model=CommentResponse, status_code=status.HTTP_201_CREATED)
async def create_comment(post_id: int, comment: CommentCreate):
    pass


@router.get('/posts/{post_id}/comments/', response_model=List[CommentResponse], status_code=status.HTTP_200_OK)
async def get_all_comments(post_id: int):
    pass


@router.get('/posts/{post_id}/comments/{comment_id}', response_model=CommentResponse, status_code=status.HTTP_200_OK)
async def get_comment(post_id: int, comment_id: int):
    pass


@router.put('/posts/{post_id}/comments/{comment_id}', response_model=CommentResponse, status_code=status.HTTP_200_OK)
async def update_comment(post_id: int, comment_id: int, comment_update: CommentUpdate):
    pass


@router.delete('/posts/{post_id}/comments/{comment_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_comment(post_id: int, comment_id: int):
    pass