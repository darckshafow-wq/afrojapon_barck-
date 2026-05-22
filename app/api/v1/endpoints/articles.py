from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.api import deps
from app.models.user import User
from app.schemas.article import ArticleCreate, ArticleOut, CommentCreate, CommentOut
from app.services import article_service

router = APIRouter()

@router.get("/", response_model=List[ArticleOut])
def list_articles(skip: int = 0, limit: int = 10, db: Session = Depends(deps.get_db)):
    return article_service.get_articles(db, skip=skip, limit=limit)

@router.get("/{id}", response_model=ArticleOut)
def get_article(id: int, db: Session = Depends(deps.get_db)):
    article = article_service.get_article(db, article_id=id)
    if not article:
        raise HTTPException(status_code=404, detail="Article non trouvé")
    return article

@router.post("/", response_model=ArticleOut)
def create_article(
    article_in: ArticleCreate,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user)
):
    return article_service.create_article(db, article_in, author_id=current_user.id)

@router.post("/{id}/comments", response_model=CommentOut)
def add_comment(
    id: int,
    comment_in: CommentCreate,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user)
):
    comment_in.article_id = id
    return article_service.create_comment(db, comment_in, user_id=current_user.id)

@router.post("/{id}/like")
def like_article(
    id: int,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user)
):
    is_liked = article_service.toggle_like(db, article_id=id, user_id=current_user.id)
    return {"liked": is_liked}
