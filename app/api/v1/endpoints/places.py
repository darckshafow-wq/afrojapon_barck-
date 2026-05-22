from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.api import deps
from app.schemas.place import PlaceCreate, PlaceOut
from app.services import place_service

router = APIRouter()

@router.get("/", response_model=List[PlaceOut])
def list_places(skip: int = 0, limit: int = 100, db: Session = Depends(deps.get_db)):
    return place_service.get_places(db, skip=skip, limit=limit)

@router.get("/nearby", response_model=List[PlaceOut])
def get_nearby_places(lat: float, lng: float, radius: float = 10.0, db: Session = Depends(deps.get_db)):
    return place_service.get_nearby_places(db, lat=lat, lng=lng, radius_km=radius)

@router.get("/category/{category}", response_model=List[PlaceOut])
def get_places_by_category(category: str, db: Session = Depends(deps.get_db)):
    return place_service.get_places_by_category(db, category=category)

@router.post("/", response_model=PlaceOut)
def create_place(place_in: PlaceCreate, db: Session = Depends(deps.get_db)):
    return place_service.create_place(db, place_in)
