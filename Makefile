.PHONY: run migrate revision test down fmt

run:
	docker compose up --build

migrate:
	docker compose run --rm api alembic upgrade head

revision:
	docker compose run --rm api alembic revision --autogenerate -m "auto"

test:
	pytest -q

down:
	docker compose down -v
