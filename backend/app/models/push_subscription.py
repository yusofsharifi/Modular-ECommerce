from sqlalchemy import Column, Integer, String, ForeignKey, JSON
from app.models.base import Base

class PushSubscription(Base):
    __tablename__ = "push_subscriptions"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
    endpoint = Column(String, nullable=False)
    keys = Column(JSON, nullable=False)  # {p256dh, auth}