from fastapi import APIRouter, Query
from elasticsearch import AsyncElasticsearch
import os

router = APIRouter(prefix="/search", tags=["Search"])

ES_HOST = os.getenv("ELASTICSEARCH_HOST", "localhost")
ES_PORT = int(os.getenv("ELASTICSEARCH_PORT", 9200))
PRODUCT_INDEX = "products"
es = AsyncElasticsearch(hosts=[{"host": ES_HOST, "port": ES_PORT}])

@router.get("")
async def search_products(
    q: str = Query(..., description="Search query"),
    price_min: float = Query(None, alias="price_min"),
    price_max: float = Query(None, alias="price_max"),
    brand: str = Query(None),
    category: str = Query(None),
    size: int = Query(10),
    from_: int = Query(0, alias="from"),
):
    must = [{"multi_match": {"query": q, "fields": ["title", "description", "brand"]}}]
    filter_clauses = []
    if price_min is not None or price_max is not None:
        price = {}
        if price_min is not None: price["gte"] = price_min
        if price_max is not None: price["lte"] = price_max
        filter_clauses.append({"range": {"price": price}})
    if brand:
        filter_clauses.append({"term": {"brand": brand}})
    if category:
        filter_clauses.append({"term": {"category": category}})
    es_query = {
        "query": {
            "bool": {
                "must": must,
                "filter": filter_clauses
            }
        },
        "size": size,
        "from": from_
    }
    res = await es.search(index=PRODUCT_INDEX, body=es_query)
    return res["hits"]["hits"]

@router.get("/suggest")
async def autosuggest(q: str = Query(..., description="Partial search term")):
    # Example ES suggest DSL
    es_query = {
        "suggest": {
            "product-suggest": {
                "prefix": q,
                "completion": {
                    "field": "title",
                    "fuzzy": {
                        "fuzziness": 2
                    }
                }
            }
        }
    }
    res = await es.search(index=PRODUCT_INDEX, body=es_query)
    return res.get("suggest", {}).get("product-suggest", [])