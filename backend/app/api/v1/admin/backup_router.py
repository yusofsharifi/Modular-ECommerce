from fastapi import APIRouter, Depends, HTTPException
from app.api.v1.auth.router import require_role
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.session import get_db
from app.models.backup import BackupLog
from app.tasks.backup import backup_postgres, restore_postgres

router = APIRouter(prefix="/admin/backup", tags=["Admin Backup"])

@router.post("/trigger")
async def trigger_backup(admin=Depends(require_role("admin"))):
    backup_postgres.delay()
    return {"detail": "Backup triggered"}

@router.get("/list")
async def list_backups(db: AsyncSession = Depends(get_db), admin=Depends(require_role("admin"))):
    result = await db.execute(select(BackupLog).order_by(BackupLog.created_at.desc()))
    logs = result.scalars().all()
    return [
        {
            "id": log.id,
            "filename": log.filename,
            "status": log.status,
            "size": log.size,
            "created_at": log.created_at,
            "completed_at": log.completed_at,
            "restored": log.restore,
        }
        for log in logs
    ]

@router.post("/restore/{backup_id}")
async def restore_backup(backup_id: int, admin=Depends(require_role("admin"))):
    restore_postgres.delay(backup_id)
    return {"detail": "Restore triggered"}