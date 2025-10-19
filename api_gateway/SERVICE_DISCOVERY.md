# Service Discovery & API Gateway

## Service Discovery
- Each microservice registers its internal URL in Docker Compose via environment variables.
- API Gateway uses env vars (e.g., `AUTH_SERVICE_URL`) to route requests.
- If scaling horizontally, use DNS-based service discovery (e.g., Consul, Docker Swarm overlay network, or Kubernetes Service).

## API Gateway Usage
- All external traffic goes through API Gateway (`api-gateway:8080`).
- Gateway proxies requests to `/auth`, `/products`, `/analytics`, `/cms` services.
- Internal authentication via `X-Internal-Token` (API key or JWT recommended).

## Inter-service Communication
- For async events, use Redis Pub/Sub or RabbitMQ (see `pubsub.py`).
- Example: publish user signup event to `user-events` channel, analytics service subscribes.

## Docker Compose
- Update all service definitions with `INTERNAL_API_KEY` and their respective URLs.
- `depends_on` ensures gateway waits for all services to be ready.

## Example Request Flow
- Client → API Gateway (`/products/list`) → Gateway routes to Products service (`http://products:8000/list`)
- Gateway adds `X-Internal-Token` for service-to-service authentication.

## Security
- Restrict internal endpoints (e.g. `/internal/`) to only allow trusted tokens.
- Rotate API keys/JWT secrets regularly.