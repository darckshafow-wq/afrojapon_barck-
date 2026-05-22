import sys
import os

# Add the root backend folder to python path so we can import 'app'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# Import all models to register them with SQLAlchemy mapper registry
from app.models.user import User
from app.models.article import Article
from app.models.comment import Comment
from app.models.like import Like
from app.models.otp import OTP
from app.models.place import Place
from app.models.partner import Partner

from app.core.database import SessionLocal
from app.core.security import hash_password

def create_admin():
    db = SessionLocal()
    try:
        email = "admin@afrojapon.com"
        user = db.query(User).filter(User.email == email).first()
        if user:
            print(f"L'utilisateur {email} existe déjà.")
            # Promote if necessary
            if not user.role or "admin" not in user.role.lower():
                user.role = "admin"
                user.is_active = True
                db.commit()
                print("L'utilisateur existant a été promu au rang d'Admin !")
            else:
                print("L'utilisateur est déjà Admin.")
            return

        # Create new admin user
        hashed_pwd = hash_password("admin123")
        admin_user = User(
            name="Super Admin",
            email=email,
            hashed_password=hashed_pwd,
            role="admin",
            origin="Japon",
            is_active=True
        )
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
        print(f"Super Admin créé avec succès ! Email: {email}, Mot de passe: admin123")
    except Exception as e:
        print(f"Erreur lors de la création de l'admin: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_admin()
