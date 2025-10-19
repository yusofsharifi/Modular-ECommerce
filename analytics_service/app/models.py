from sqlalchemy import Column, Integer, String, DateTime, Float, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()

class VisitorEvent(Base):
    __tablename__ = "visitor_events"
    id = Column(Integer, primary_key=True)
    session_id = Column(String, index=True)
    user_id = Column(Integer, index=True, nullable=True)
    page = Column(String)
    action = Column(String)  # product_view, add_to_cart, purchase, etc.
    product_id = Column(Integer, nullable=True)
    device = Column(String)
    referrer = Column(String)
    duration = Column(Float)  # seconds
    timestamp = Column(DateTime, server_default=func.now())
    meta = Column(JSON, nullable=True)