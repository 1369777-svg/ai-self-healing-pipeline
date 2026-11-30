.PHONY: up down logs restart test

up:
	docker compose up -d --build

down:
	docker compose down

logs:
	docker compose logs -f

restart:
	docker compose restart

test:
	curl -X POST http://localhost:8000/fault/memory-leak
