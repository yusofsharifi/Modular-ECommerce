from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class TicketCreate(BaseModel):
    subject: str
    priority: str = "normal"

class TicketOut(BaseModel):
    id: int
    user_id: int
    subject: str
    status: str
    priority: str
    created_at: datetime
    class Config:
        orm_mode = True

class MessageOut(BaseModel):
    id: int
    ticket_id: int
    sender_id: int
    text: str
    timestamp: datetime
    attachments: Optional[str]
    class Config:
        orm_mode = True