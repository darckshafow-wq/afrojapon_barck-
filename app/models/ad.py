from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from app.core.database import Base

class Ad(Base):
    __tablename__ = "ads"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    advertiser = Column(String, nullable=False, index=True)
    image_url = Column(String, nullable=False)
    target_url = Column(String, nullable=True)
    region = Column(String, nullable=False, default="Global")
    impressions = Column(Integer, default=0)
    clicks = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
