from celery import Celery
from elasticsearch import AsyncElasticsearch
from app.models.product import Product
import os

celery_app = Celery(
    "tasks",
    broker=os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0"),
    backend=os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/1"),
)

ES_HOST = os.getenv("ELASTICSEARCH_HOST", "localhost")
ES_PORT = int(os.getenv("ELASTICSEARCH_PORT", 9200))
PRODUCT_INDEX = "products"

es = AsyncElasticsearch(hosts=[{"host": ES_HOST, "port": ES_PORT}])

@celery_app.task
async def index_product(product_id, product_data):
    await es.index(index=PRODUCT_INDEX, id=product_id, document=product_data)

@celery_app.task
async def delete_product(product_id):
    await es.delete(index=PRODUCT_INDEX, id=product_id)

@celery_app.task
async def update_product(product_id, product_data):
    await es.update(index=PRODUCT_INDEX, id=product_id, doc=product_data)