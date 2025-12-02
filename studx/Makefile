SHELL := /bin/bash

.PHONY: up down seed test lint mobile

up:
	docker compose up -d --build

down:
	docker compose down -v

seed:
	cd backend && python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt && python ../data/sample_seeds.py

test:
	cd backend && python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt && pytest -q

lint:
	cd backend && python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt && ruff check app

mobile:
	cd mobile && npm install && npx expo start --tunnel
