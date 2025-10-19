import os
from celery import Celery
from datetime import datetime
import time

# Celery config
celery_app = Celery(
    "tasks",
    broker=os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0"),
    backend=os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/1"),
)

@celery_app.task
def send_sms_otp(user_id: int, phone: str, otp: str):
    # Mocked SMS sending
    print(f"[SMS] Sent OTP {otp} to user {user_id} phone {phone}")

@celery_app.task
def send_order_email(order_id: int):
    # Mocked order confirmation email
    print(f"[EMAIL] Sent order confirmation email for order {order_id}")

@celery_app.task
def index_product_to_es(product_id: int, product_data: dict):
    from elasticsearch import Elasticsearch
    es_host = os.getenv("ELASTICSEARCH_HOST", "localhost")
    es_port = int(os.getenv("ELASTICSEARCH_PORT", 9200))
    es = Elasticsearch(hosts=[{"host": es_host, "port": es_port}])
    es.index(index="products", id=product_id, document=product_data)
    print(f"[ES] Indexed product {product_id}")

@celery_app.task
def backup_database():
    # Example: pg_dump to file and (optionally) upload to storage
    db_user = os.getenv("POSTGRES_USER", "postgres")
    db_pass = os.getenv("POSTGRES_PASSWORD", "postgres")
    db_name = os.getenv("POSTGRES_DB", "ecommerce")
    db_host = os.getenv("POSTGRES_HOST", "localhost")
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    backup_file = f"/tmp/db_backup_{timestamp}.sql"
    dump_cmd = f"PGPASSWORD={db_pass} pg_dump -h {db_host} -U {db_user} {db_name} > {backup_file}"
    os.system(dump_cmd)
    print(f"[BACKUP] Database backup created: {backup_file}")
    # Optionally: upload to S3/minio/etc.
    # This part is mocked
    time.sleep(2)
    print(f"[BACKUP] Backup uploaded to storage (mocked)")

# Optional: scheduled backup every day at 2:00 AM
from celery.schedules import crontab

celery_app.conf.beat_schedule = {
    "daily-db-backup": {
        "task": "app.tasks.tasks.backup_database",
        "schedule": crontab(hour=2, minute=0),
    },
}