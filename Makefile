.PHONY: help install lint format test run-backend run-frontend clean

help:
	@echo "Lumen Developer Commands:"
	@echo "  make install       Install python backend and frontend dependencies"
	@echo "  make lint          Run ruff linter on backend code"
	@echo "  make format        Format code with ruff"
	@echo "  make test          Run pytest suite on backend"
	@echo "  make run-backend   Start FastAPI development server"
	@echo "  make run-frontend  Start Vite React frontend server"
	@echo "  make clean         Purge local ChromaDB vectors and temporary uploads"

install:
	pip install -e .
	cd frontend && npm install

lint:
	ruff check backend/ scripts/

format:
	ruff format backend/ scripts/

test:
	pytest backend/tests -v

run-backend:
	uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000

run-frontend:
	cd frontend && npm run dev

clean:
	python scripts/clean_cache.py --all
