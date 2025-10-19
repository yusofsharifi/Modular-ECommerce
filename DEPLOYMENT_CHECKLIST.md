# Deployment Checklist & Runbook

## 1. Environment & Secrets
- Review `.env` for all critical variables (DB, Redis, JWT, email, ElasticSearch).
- Store secrets securely (use Vault, environment variables, or GitHub Actions secrets).

## 2. Build & Push Docker Images
- Build images locally:
  ```sh
  docker compose -f docker/docker-compose.yml build
  ```
- Tag and push to registry (Docker Hub, GitHub Container Registry, etc.):
  ```sh
  docker tag backend yourrepo/backend:latest
  docker push yourrepo/backend:latest
  # Repeat for frontend, celery_worker, etc.
  ```

## 3. Nginx Config Example (Reverse Proxy + SSL)
- Place below as `nginx.conf` and mount in Nginx container.
- Run Certbot for SSL certificates and auto-renewal.

```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location /.well-known/acme-challenge/ {
        root /var/www/certbot;
    }

    location / {
        return 301 https://$host$request_uri;
    }
}

server {
    listen 443 ssl;
    server_name yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;
    include /etc/letsencrypt/options-ssl-nginx.conf;
    ssl_dhparam /etc/letsencrypt/ssl-dhparams.pem;

    location /api/ {
        proxy_pass http://backend:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location / {
        proxy_pass http://frontend:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## 4. SSL Certificate Setup
- Install Certbot and generate certificates:
  ```sh
  sudo certbot certonly --webroot -w /var/www/certbot -d yourdomain.com
  ```
- Set up auto-renewal (Certbot systemd timer or cron).

## 5. Deploy to Server
- Option 1: **systemd + docker-compose**
  - Create a systemd service for docker-compose:
    ```
    [Unit]
    Description=Modular E-commerce Compose
    After=network.target

    [Service]
    Restart=always
    WorkingDirectory=/opt/modular-ecommerce
    ExecStart=/usr/local/bin/docker compose up
    ExecStop=/usr/local/bin/docker compose down

    [Install]
    WantedBy=multi-user.target
    ```
- Option 2: **Kubernetes (basic manifest)**
  - Create `Deployment`, `Service`, and `Ingress` for frontend, backend, celery, postgres, redis, elasticsearch, nginx.

## 6. Monitoring & Health Checks
- Ensure `/health` endpoint for backend is exposed.
- Use monitoring tools: Grafana, Prometheus, ELK stack, or uptime robot.
- Configure alerting for downtime and error rates.

## 7. Database Backups
- Schedule daily backups via Celery or systemd cron:
  - Example Celery beat config (see tasks.py):
    ```
    celery_app.conf.beat_schedule = {
      "daily-db-backup": { ... }
    }
    ```
- Store backups off-server (S3, minio, etc.).

## 8. Scaling Considerations
- Use Docker Swarm or Kubernetes for horizontal scaling.
- Use managed PostgreSQL service if possible.
- Set up Redis clustering for large scale.
- Separate celery workers for heavy tasks.

## 9. Security
- Use strong passwords and rotate secrets.
- Restrict CORS to allowed domains.
- Serve refresh tokens as HTTP-only, Secure cookies.
- Enable HTTPS and HSTS.
- Enable DB backups and encrypt sensitive data at rest.

## 10. Final Pre-launch Checks
- Test all endpoints and flows (auth, order, payment, admin).
- Validate OpenAPI docs at `/docs`.
- Run load test and security scan.
- Ensure logs are rotated and collected centrally.
