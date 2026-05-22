from pydantic import BaseModel, EmailStr

class OTPVerify(BaseModel):
    email: EmailStr
    code: str

class OTPResend(BaseModel):
    email: EmailStr

class LoginRequest(BaseModel):
    email: EmailStr
    password: str
