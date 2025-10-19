import os
import gzip
import shutil
from celery import Celery
from datetime import datetime
from app.db.session import AsyncSessionLocal
from app.models.backup import BackupLog

celery_app = Celery(
    "tasks",
    broker=os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0"),
    backend=os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/1"),
)

BACKUP_DIR = os.getenv("BACKUP_DIR", "/backups")
PG_USER = os.getenv("POSTGRES_USER", "postgres")
PG_PASS = os.getenv("POSTGRES_PASSWORD", "postgres")
PG_DB = os.getenv("POSTGRES_DB", "ecommerce")
PG_HOST = os.getenv("POSTGRES_HOST", "localhost")

def send_notification(subject, body):
    # Mock: add email/push logic here
    print(f"[NOTIFY] {subject}: {body}")

@celery_app.task
def backup_postgres():
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    raw_file = f"{BACKUP_DIR}/backup_{timestamp}.sql"
    gz_file = f"{raw_file}.gz"
    os.makedirs(BACKUP_DIR, exist_ok=True)
    dump_cmd = f"PGPASSWORD={PG_PASS} pg_dump -h {PG_HOST} -U {PG_USER} {PG_DB} > {raw_file}"
    status = "pending"
    try:
        os.system(dump_cmd)
        with open(raw_file, 'rb') as f_in, gzip.open(gz_file, 'wb') as f_out:
            shutil.copyfileobj(f_in, f_out)
        size = os.path.getsize(gz_file)
        status = "success"
    except Exception as e:
        size = 0
        status = "failed"
        send_notification("DB Backup Failed", str(e))
    # Log to DB
    async def log():
        async with AsyncSessionLocal() as db:
            log_entry = BackupLog(
                filename=gz_file,
                status=status,
                size=size,
                completed_at=datetime.utcnow()
            )
            db.add(log_entry)
            await db.commit()
    import asyncio; asyncio.run(log())
    send_notification("DB Backup Completed", f"File: {gz_file}, Status: {status}")
    try:
        os.remove(raw_file)
    except Exception:
        pass

@celery_app.task
def restore_postgres(backup_id):
    async def restore():
        async with AsyncSessionLocal() as db:
            from sqlalchemy import select, update
            result = await db.execute(select(BackupLog).where(BackupLog.id == backup_id))
            log = result.scalars().first()
            if not log or log.status != "success":
                send_notification("DB Restore Failed", "Backup not found or invalid status.")
                return
            # Safety check: do not overwrite if DB is not empty!
            check_cmd = f'psql -h {PG_HOST} -U {PG_USER} -d {PG_DB} -c "\\dt" | grep -qE "[a-z]"'
            if os.system(check_cmd) == 0:
                send_notification("DB Restore Aborted", "Database not empty. Manual intervention required.")
                return
            # Restore
            try:
                gz_file = log.filename
                raw_file = gz_file.replace('.gz', '')
                with gzip.open(gz_file, 'rb') as f_in, open(raw_file, 'wb') as f_out:
                    shutil.copyfileobj(f_in, f_out)
                restore_cmd = f'PGPASSWORD={PG_PASS} psql -h {PG_HOST} -U {PG_USER} -d {PG_DB} < {raw_file}'
                os.system(restore_cmd)
                await db.execute(update(BackupLog).where(BackupLog.id == backup_id).values(restore=True, status="restored"))
                await db.commit()
                send_notification("DB Restore Completed", f"Backup {gz_file} restored.")
                os.remove(raw_file)
            except Exception as e:
                send_notification("DB Restore Failed", str(e))
    import asyncio; asyncio.run(restore())