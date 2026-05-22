from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.api import deps
from app.models.ad import Ad
from app.schemas.ad import AdCreate, AdOut
from pydantic import BaseModel

router = APIRouter()

class AdStatusUpdate(BaseModel):
    is_active: bool

@router.get("/", response_model=List[AdOut])
def list_ads(db: Session = Depends(deps.get_db)):
    ads = db.query(Ad).all()
    return ads

@router.post("/", response_model=AdOut)
def create_ad(ad_in: AdCreate, db: Session = Depends(deps.get_db)):
    db_ad = Ad(
        title=ad_in.title,
        advertiser=ad_in.advertiser,
        image_url=ad_in.image_url,
        target_url=ad_in.target_url,
        region=ad_in.region,
        impressions=0,
        clicks=0,
        is_active=True
    )
    db.add(db_ad)
    db.commit()
    db.refresh(db_ad)
    return db_ad

@router.patch("/{ad_id}", response_model=AdOut)
def update_ad_status(ad_id: int, status_update: AdStatusUpdate, db: Session = Depends(deps.get_db)):
    ad = db.query(Ad).filter(Ad.id == ad_id).first()
    if not ad:
        raise HTTPException(status_code=404, detail="Ad not found")
    ad.is_active = status_update.is_active
    db.commit()
    db.refresh(ad)
    return ad
