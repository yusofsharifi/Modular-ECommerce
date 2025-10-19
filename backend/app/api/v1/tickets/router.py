from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from app.db.session import get_db
from app.models.ticket import Ticket
from app.models.message import Message
from app.schemas.ticket import TicketCreate, TicketOut
from app.schemas.message import MessageCreate, MessageOut
from app.api.v1.auth.router import get_current_user, require_role
from datetime import datetime

router = APIRouter(prefix="/tickets", tags=["Tickets"])

@router.post("", response_model=TicketOut)
async def create_ticket(
    ticket: TicketCreate,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    t = Ticket(user_id=user.id, subject=ticket.subject, priority=ticket.priority)
    db.add(t)
    await db.commit()
    await db.refresh(t)
    return t

@router.get("", response_model=list[TicketOut])
async def list_user_tickets(
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    result = await db.execute(select(Ticket).where(Ticket.user_id == user.id))
    return result.scalars().all()

@router.get("/admin", response_model=list[TicketOut])
async def list_all_tickets(
    db: AsyncSession = Depends(get_db),
    admin=Depends(require_role("admin"))
):
    result = await db.execute(select(Ticket))
    return result.scalars().all()

@router.get("/{ticket_id}/messages", response_model=list[MessageOut])
async def get_ticket_history(
    ticket_id: int,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    result = await db.execute(select(Message).where(Message.ticket_id == ticket_id))
    return result.scalars().all()

@router.post("/{ticket_id}/close")
async def close_ticket(
    ticket_id: int,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    result = await db.execute(select(Ticket).where(Ticket.id == ticket_id))
    ticket = result.scalars().first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    ticket.status = "closed"
    db.add(ticket)
    await db.commit()
    return {"detail": "Closed"}

@router.post("/{ticket_id}/messages", response_model=MessageOut)
async def send_message(
    ticket_id: int,
    message: MessageCreate,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    # Validate ticket
    result = await db.execute(select(Ticket).where(Ticket.id == ticket_id))
    ticket = result.scalars().first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    m = Message(ticket_id=ticket_id, sender_id=user.id, text=message.text, attachments=message.attachments)
    db.add(m)
    await db.commit()
    await db.refresh(m)
    # Trigger notification (webpush, email, etc.)
    # [Call webpush/celery here]
    return m