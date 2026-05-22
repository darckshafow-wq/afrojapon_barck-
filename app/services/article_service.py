from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.article import Article
from app.models.comment import Comment
from app.models.like import Like
from app.schemas.article import ArticleCreate, CommentCreate

def get_articles(db: Session, skip: int = 0, limit: int = 10):
    articles = db.query(Article).offset(skip).limit(limit).all()
    # For each article, we can attach the like count
    for article in articles:
        article.likes_count = db.query(func.count(Like.id)).filter(Like.article_id == article.id).scalar()
    return articles

def get_article(db: Session, article_id: int):
    article = db.query(Article).filter(Article.id == article_id).first()
    if article:
        article.likes_count = db.query(func.count(Like.id)).filter(Like.article_id == article.id).scalar()
    return article

def create_article(db: Session, article_in: ArticleCreate, author_id: int):
    db_article = Article(**article_in.dict(), author_id=author_id)
    db.add(db_article)
    db.commit()
    db.refresh(db_article)
    db_article.likes_count = 0
    return db_article

def create_comment(db: Session, comment_in: CommentCreate, user_id: int):
    db_comment = Comment(**comment_in.dict(), user_id=user_id)
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment

def toggle_like(db: Session, article_id: int, user_id: int):
    existing_like = db.query(Like).filter(
        Like.article_id == article_id,
        Like.user_id == user_id
    ).first()
    
    if existing_like:
        db.delete(existing_like)
        db.commit()
        return False # Unliked
    else:
        new_like = Like(article_id=article_id, user_id=user_id)
        db.add(new_like)
        db.commit()
        return True # Liked
