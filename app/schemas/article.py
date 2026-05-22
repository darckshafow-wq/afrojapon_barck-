from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from app.schemas.user import UserOut

class CommentBase(BaseModel):
    content: str

class CommentCreate(CommentBase):
    article_id: int

class CommentOut(CommentBase):
    id: int
    user_id: int
    article_id: int
    created_at: datetime
    user: UserOut

    class Config:
        from_attributes = True

class LikeOut(BaseModel):
    user_id: int
    article_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class ArticleBase(BaseModel):
    title: str
    content: str
    image_url: Optional[str] = None
    category: Optional[str] = None

class ArticleCreate(ArticleBase):
    pass

class ArticleUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    image_url: Optional[str] = None
    category: Optional[str] = None

class ArticleOut(ArticleBase):
    id: int
    author_id: int
    created_at: datetime
    author: UserOut
    comments: List[CommentOut] = []
    likes_count: int = 0

    class Config:
        from_attributes = True