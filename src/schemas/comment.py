from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class CommentBase(BaseModel):
    text: str
    post_id: int
    author_id: int


class CommentCreate(CommentBase):
    pass


class CommentUpdate(BaseModel):
    text: Optional[str] = None


class CommentResponse(CommentBase):
    id: int
    created_at: datetime = Field(default_factory=datetime.now)