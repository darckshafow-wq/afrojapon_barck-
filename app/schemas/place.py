from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class PlaceBase(BaseModel):
    name: str
    description: Optional[str] = None
    category: str
    latitude: float
    longitude: float
    address: Optional[str] = None
    image_url: Optional[str] = None

class PlaceCreate(PlaceBase):
    pass

class PlaceUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    address: Optional[str] = None
    image_url: Optional[str] = None

class PlaceOut(PlaceBase):
    id: int
    created_at: datetime
    distance: Optional[float] = None

    class Config:
        from_attributes = True
