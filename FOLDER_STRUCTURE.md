# Folder & File Structure

/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── v1/
│   │   │       ├── auth/
│   │   │       ├── users/
│   │   │       ├── products/
│   │   │       ├── orders/
│   │   │       ├── payments/
│   │   │       ├── blog/
│   │   │       ├── admin/
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── security.py
│   │   │   ├── logger.py
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── tasks/           # Celery tasks
│   │   ├── db/
│   │   │   ├── base.py
│   │   │   ├── session.py
│   │   ├── main.py
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── alembic/
│   ├── tests/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── hooks/
│   │   ├── services/
│   │   ├── store/
│   │   ├── utils/
│   │   ├── main.tsx
│   ├── vite.config.ts
│   ├── package.json
│   ├── Dockerfile
├── docker/
│   ├── docker-compose.yml
│   ├── nginx.conf
│   ├── .env.example
├── README.md