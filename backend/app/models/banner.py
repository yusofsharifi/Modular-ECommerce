from sqlalchemy import Column, Integer, String, Boolean, DateTime
from app.models.base import Base

class Banner(Base):
    __tablename__ = "banners"
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    image_url = Column(String, nullable=False)
    link = Column(String, nullable=True)
    position = Column(Integer, nullable=False, index=True)  # For ordering
    is_active = Column(Boolean, default=True)
    start_date = Column(DateTime, nullable=True)
    end_date = Column(DateTime, nullable=True)