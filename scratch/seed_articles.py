from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.user import User
from app.models.article import Article
from app.models.comment import Comment
from app.models.like import Like
from app.models.otp import OTP

def seed_articles():
    db = SessionLocal()
    
    # Get the test user
    author = db.query(User).filter(User.email == "test@afrojapon.com").first()
    if not author:
        print("Author not found. Please create the test user first.")
        return
    
    articles_data = [
        {
            "title": "La cérémonie du thé au Japon",
            "content": "Le Matcha, ou cérémonie du thé japonaise, est un art ancestral qui prône la paix et l'harmonie. Elle se déroule selon un rituel précis où chaque geste compte...",
            "category": "Culture",
            "image_url": "https://images.unsplash.com/photo-1576092768241-dec231879fc3?q=80&w=800"
        },
        {
            "title": "La diversité culinaire au Cameroun",
            "content": "Le Ndolé, le Koki ou encore le Poulet DG... la gastronomie camerounaise est l'une des plus riches d'Afrique. Chaque région possède ses propres spécialités...",
            "category": "Cuisine",
            "image_url": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?q=80&w=800"
        },
        {
            "title": "Les samouraïs : Mythes et Réalités",
            "content": "Guerriers d'élite du Japon féodal, les samouraïs suivaient le code du Bushido. Mais qui étaient-ils vraiment au-delà des films de sabre ?",
            "category": "Histoire",
            "image_url": "https://images.unsplash.com/photo-1524413840807-0c3cb6fa808d?q=80&w=800"
        }
    ]
    
    for data in articles_data:
        # Check if exists
        existing = db.query(Article).filter(Article.title == data["title"]).first()
        if not existing:
            article = Article(
                title=data["title"],
                content=data["content"],
                category=data["category"],
                image_url=data["image_url"],
                author_id=author.id
            )
            db.add(article)
    
    db.commit()
    print("Seed articles created successfully!")
    db.close()

if __name__ == "__main__":
    seed_articles()
