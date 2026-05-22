from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.api import deps
from app.models.user import User
from app.schemas.user import UserOut
from pydantic import BaseModel

router = APIRouter()

class UserStatusUpdate(BaseModel):
    is_active: bool

@router.get("/", response_model=List[UserOut])
def list_users(db: Session = Depends(deps.get_db)):
    users = db.query(User).all()
    return users

@router.patch("/{user_id}", response_model=UserOut)
def update_user_status(user_id: int, status_update: UserStatusUpdate, db: Session = Depends(deps.get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.is_active = status_update.is_active
    db.commit()
    db.refresh(user)
    return user
