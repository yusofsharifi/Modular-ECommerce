# Architecture Overview

## Services

- **frontend**: React + Vite + TypeScript  
- **backend**: FastAPI (Python 3.11+), modular
- **postgres**: PostgreSQL 15+ (main database)
- **redis**: Caching & Celery broker
- **elasticsearch**: Full-text product search & autosuggest
- **celery_worker**: Background jobs (OTP, email, ES sync, backup)
- **nginx**: Reverse proxy, SSL termination

## Data Flows

- **User → Frontend → Backend API:** Secure JWT auth, product search, cart, orders.
- **Backend → PostgreSQL:** CRUD, relations, business logic.
- **Backend → Redis:** Caching, rate limit, queueing (Celery).
- **Backend → ElasticSearch:** Index/search products.
- **Celery → Backend/Email/SMS/ElasticSearch:** Async tasks.
- **Nginx → Frontend/Backend:** Routing, HTTPS, static, API proxy.

## Extensibility

- Modular domains for backend (`users`, `products`, `orders`, etc.)
- Pluggable microservices (add more workers or search engines)