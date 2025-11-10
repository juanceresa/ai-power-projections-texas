# Convenience commands
.PHONY: up down logs api fmt lint test

up:
	docker compose up -d

down:
	docker compose down

logs:
	docker compose logs -f

api:
	uvicorn src.app.main:app --reload --host 0.0.0.0 --port 8000

fmt:
	black src || true
	ruff check --fix src || true

lint:
	ruff check src

test:
	pytest -q
