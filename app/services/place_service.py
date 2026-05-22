from sqlalchemy.orm import Session
from app.models.place import Place
from app.schemas.place import PlaceCreate

def get_places(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Place).offset(skip).limit(limit).all()

def get_places_by_category(db: Session, category: str):
    return db.query(Place).filter(Place.category == category).all()

def create_place(db: Session, place_in: PlaceCreate):
    # Depending on pydantic version, model_dump() is used in v2, dict() in v1.
    # We'll use dict() which is compatible with older versions or model_dump() if using Pydantic v2.
    # Since other services use .dict(), we will use .dict() to match.
    db_place = Place(**place_in.dict())
    db.add(db_place)
    db.commit()
    db.refresh(db_place)
    return db_place

import math

def haversine_distance(lat1, lon1, lat2, lon2):
    R = 6371.0 # Earth radius in kilometers
    dLat = math.radians(lat2 - lat1)
    dLon = math.radians(lon2 - lon1)
    a = math.sin(dLat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dLon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def get_nearby_places(db: Session, lat: float, lng: float, radius_km: float = 10.0):
    places = db.query(Place).all()
    nearby = []
    for p in places:
        dist = haversine_distance(lat, lng, p.latitude, p.longitude)
        if dist <= radius_km:
            p.distance = dist
            nearby.append(p)
    nearby.sort(key=lambda x: getattr(x, 'distance', 0))
    return nearby
