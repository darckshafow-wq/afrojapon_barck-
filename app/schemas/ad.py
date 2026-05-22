from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class AdBase(BaseModel):
    title: str
    advertiser: str
    image_url: str
    target_url: Optional[str] = None
    region: Optional[str] = "Global"

class AdCreate(AdBase):
    pass

class AdOut(AdBase):
    id: int
    impressions: int
    clicks: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True
