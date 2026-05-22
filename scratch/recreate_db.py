from app.core.database import engine, Base
from app.models.user import User
from app.models.article import Article
from app.models.comment import Comment
from app.models.like import Like
from app.models.otp import OTP
from sqlalchemy import text

def recreate_db():
    print("Dropping all tables...")
    # Using raw SQL to drop because metadata might be out of sync
    with engine.connect() as conn:
        conn.execute(text("DROP TABLE IF EXISTS otps CASCADE;"))
        conn.execute(text("DROP TABLE IF EXISTS likes CASCADE;"))
        conn.execute(text("DROP TABLE IF EXISTS comments CASCADE;"))
        conn.execute(text("DROP TABLE IF EXISTS articles CASCADE;"))
        conn.execute(text("DROP TABLE IF EXISTS users CASCADE;"))
        conn.execute(text("DROP TABLE IF EXISTS partners CASCADE;"))
        conn.commit()
    
    print("Recreating all tables...")
    Base.metadata.create_all(bind=engine)
    print("Done!")

if __name__ == "__main__":
    recreate_db()
