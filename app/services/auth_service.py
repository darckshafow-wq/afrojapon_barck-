import random
import string
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User
from app.models.otp import OTP
from app.core.security import hash_password, verify_password, create_access_token
from app.schemas.user import UserCreate

def generate_otp_code(length=6):
    return ''.join(random.choices(string.digits, k=length))

def create_user(db: Session, user_in: UserCreate):
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == user_in.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Un utilisateur avec cet email existe déjà."
        )
    
    hashed_pwd = hash_password(user_in.password)
    db_user = User(
        name=user_in.name,
        email=user_in.email,
        hashed_password=hashed_pwd,
        role=user_in.role,
        origin=user_in.origin,
        is_active=False # Must verify OTP
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    # Generate OTP
    otp_code = generate_otp_code()
    expires_at = datetime.utcnow() + timedelta(minutes=10)
    db_otp = OTP(user_id=db_user.id, code=otp_code, expires_at=expires_at)
    db.add(db_otp)
    db.commit()
    
    # In a real app, send OTP via email here
    print(f"DEBUG: OTP for {db_user.email} is {otp_code}")
    
    return db_user

def authenticate_user(db: Session, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()
    if not user or not verify_password(password, user.hashed_password):
        return None
    return user

def verify_otp(db: Session, email: str, code: str):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    
    otp = db.query(OTP).filter(
        OTP.user_id == user.id,
        OTP.code == code,
        OTP.is_used == False
    ).order_by(OTP.created_at.desc()).first()
    
    if not otp or not otp.is_valid():
        raise HTTPException(status_code=400, detail="Code OTP invalide ou expiré")
    
    otp.is_used = True
    user.is_active = True
    db.commit()
    return True

def resend_otp(db: Session, email: str):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    
    # Generate new OTP
    otp_code = generate_otp_code()
    expires_at = datetime.utcnow() + timedelta(minutes=10)
    db_otp = OTP(user_id=user.id, code=otp_code, expires_at=expires_at)
    db.add(db_otp)
    db.commit()
    
    print(f"DEBUG: New OTP for {user.email} is {otp_code}")
    return True
