from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class MessageCreate(BaseModel):
    ticket_id: int
    text: str
    attachments: Optional[str] = None

class MessageOut(BaseModel):
    id: int
    ticket_id: int
    sender_id: int
    text: str
    timestamp: datetime
    attachments: Optional[str]
    class Config:
        orm_mode = True