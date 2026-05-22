from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.place import Place

def seed_places():
    db = SessionLocal()
    
    places_data = [
        {
            "name": "Restaurant Matsuri",
            "description": "Authentique sushi bar et spécialités japonaises.",
            "category": "Restaurant",
            "latitude": 48.8566,
            "longitude": 2.3522,
            "address": "123 Rue de Paris, France",
            "image_url": "https://images.unsplash.com/photo-1553621042-f6e147245754?q=80&w=800"
        },
        {
            "name": "Musée d'Art Africain",
            "description": "Découvrez l'histoire et la culture de l'Afrique subsaharienne.",
            "category": "Culture",
            "latitude": 48.8606,
            "longitude": 2.3376,
            "address": "45 Avenue des Arts, France",
            "image_url": "https://images.unsplash.com/photo-1505664194779-8beaceb93744?q=80&w=800"
        },
        {
            "name": "Boutique Afro-Tokyo",
            "description": "Fusion de la mode urbaine japonaise et des motifs traditionnels africains.",
            "category": "Boutique",
            "latitude": 48.8706,
            "longitude": 2.3300,
            "address": "78 Boulevard de la Mode, France",
            "image_url": "https://images.unsplash.com/photo-1441984904996-e0b6ba687e04?q=80&w=800"
        }
    ]
    
    for data in places_data:
        existing = db.query(Place).filter(Place.name == data["name"]).first()
        if not existing:
            place = Place(**data)
            db.add(place)
            
    db.commit()
    print("Places seeded successfully!")
    db.close()

if __name__ == "__main__":
    seed_places()
