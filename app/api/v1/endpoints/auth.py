from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.api import deps
from app.schemas.user import UserCreate, UserOut, Token
from app.schemas.auth import OTPVerify, OTPResend, LoginRequest
from app.services import auth_service
from app.core.security import create_access_token

router = APIRouter()

@router.post("/register", response_model=UserOut)
def register(user_in: UserCreate, db: Session = Depends(deps.get_db)):
    return auth_service.create_user(db, user_in)

@router.post("/login", response_model=Token)
def login(login_data: LoginRequest, db: Session = Depends(deps.get_db)):
    user = auth_service.authenticate_user(db, login_data.email, login_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou mot de passe incorrect",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Compte non vérifié. Veuillez vérifier votre code OTP."
        )
    
    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/verify-otp")
def verify_otp(data: OTPVerify, db: Session = Depends(deps.get_db)):
    auth_service.verify_otp(db, data.email, data.code)
    return {"message": "Compte vérifié avec succès"}

@router.post("/resend-otp")
def resend_otp(data: OTPResend, db: Session = Depends(deps.get_db)):
    auth_service.resend_otp(db, data.email)
    return {"message": "Un nouveau code OTP a été envoyé"}

@router.get("/me", response_model=UserOut)
def get_me(current_user: UserOut = Depends(deps.get_current_user)):
    return current_user
