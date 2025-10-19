# Visitor Analytics Microservice

## Endpoints
- POST `/analytics/event` : Log analytics event (page view, product_view, add_to_cart, purchase)
- GET `/analytics/summary` : Basic stats (views, sessions, avg duration)
- GET `/analytics/top-products` : Most viewed products
- GET `/analytics/traffic` : Referrer & device distribution

## Stack
- FastAPI
- PostgreSQL
- Celery for reporting
- Optionally Elasticsearch for advanced queries

## Usage
- Run with Docker Compose or standalone
- Connect from main frontend/backend to log events (e.g., on product view, add to cart, ...)

## Example event payload
```json
{
  "session_id": "abc123",
  "user_id": 1,
  "page": "/products/2",
  "action": "product_view",
  "product_id": 2,
  "device": "mobile",
  "referrer": "google.com",
  "duration": 17.3,
  "meta": { "color": "red" }
}
```