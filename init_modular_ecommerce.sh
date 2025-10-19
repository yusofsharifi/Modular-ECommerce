#!/bin/bash
# سازنده ساختار اولیه پروژه فروشگاه مدولار

set -e

mkdir -p backend/app/{api/v1/{auth,users,products,orders,payments,blog,admin},core,db,models,schemas,services,tasks}
mkdir -p backend/alembic
mkdir -p backend/tests
touch backend/app/main.py backend/app/core/config.py backend/app/db/session.py backend/app/models/__init__.py backend/requirements.txt backend/Dockerfile

mkdir -p frontend/src/{components,pages,hooks,services,store,utils}
touch frontend/src/main.tsx frontend/vite.config.ts frontend/package.json frontend/Dockerfile

mkdir -p docker
touch docker/docker-compose.yml docker/nginx.conf docker/.env.example

touch README.md

echo "✔️ ساختار پروژه modular-ecommerce با موفقیت ایجاد شد."