from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.user import User
from app.models.article import Article
from app.models.comment import Comment
from app.models.like import Like
from app.models.otp import OTP
from app.core.security import hash_password

def create_test_user():
    db = SessionLocal()
    email = "test@afrojapon.com"
    password = "password123"
    
    # Check if user already exists
    user = db.query(User).filter(User.email == email).first()
    if user:
        print(f"User {email} already exists.")
        return
    
    new_user = User(
        name="Test User",
        email=email,
        hashed_password=hash_password(password),
        role="admin_jp",
        origin="Japon",
        is_active=True # Directly active
    )
    db.add(new_user)
    db.commit()
    print(f"Test user created successfully!")
    print(f"Email: {email}")
    print(f"Password: {password}")
    db.close()

if __name__ == "__main__":
    create_test_user()
