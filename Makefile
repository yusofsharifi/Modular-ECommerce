.PHONY: test lint deploy backup

test:
	pytest backend/tests
	pytest analytics_service/tests

lint:
	flake8 backend/app
	black --check backend/app

deploy:
	docker compose up -d --build

backup:
	python -m celery -A app.tasks.backup backup_postgres