run:
	docker compose up

test:
	docker compose run api pytest

makemigration:
	docker compose run api python manage.py makemigrations

migrate:
	docker compose run api python manage.py migrate