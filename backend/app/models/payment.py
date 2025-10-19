from sqlalchemy import Column, Integer, Float, ForeignKey, String, JSON, DateTime
from sqlalchemy.sql import func
from app.models.base import Base

class Payment(Base):
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    provider = Column(String)
    status = Column(String)
    amount = Column(Float)
    metadata = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())