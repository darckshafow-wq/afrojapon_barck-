from sqlalchemy import Column, Integer, String
from app.core.database import Base

class Partner(Base):
    __tablename__ = "partners"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    logo_url = Column(String(500), nullable=True)
    website = Column(String(255), nullable=True)
