dev:
	uv run uvicorn app.main:app --reload

lint:
	uv run ruff format .
	uv run ruff check . --fix