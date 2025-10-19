# Observability & Monitoring

- **Error Tracking:** Sentry (`SENTRY_DSN`), OpenTelemetry tracing
- **Logging:** Rotating file logs in `./logs/app.log`, middleware for request/response logging
- **Health Checks:** `/health` endpoint in all microservices, docker-compose healthcheck
- **Testing:** Pytest suite for payments, notifications, backups, analytics
- **Commands:**
  - `make test` – run all tests
  - `make lint` – run linter and code style check
  - `make deploy` – build and deploy all services via Docker Compose
  - `make backup` – trigger DB backup via Celery

## How to monitor

- Watch Sentry dashboard for errors.
- Check logs in `./logs/app.log`.
- Use Docker health checks for service uptime.
- Query `/health` endpoints for status.