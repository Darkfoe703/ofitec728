# Atajos para el desarrollo de Ofitec 728.
# Las dependencias se manejan directo con uv (`uv add`, `uv sync`, `uv remove`).
# Todo lo demás corre vía `uv run`: no hace falta activar el .venv a mano.

.DEFAULT_GOAL := help
.PHONY: help check format run shell migrations migrate test clean

help: ## Mostrar esta ayuda
	@echo "Comandos disponibles:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-12s\033[0m %s\n", $$1, $$2}'

check: ## Correr linter, formato, tipos y chequeo de Django
	uv run ruff check .
	uv run ruff format --check .
	uv run mypy .
	uv run python manage.py check

format: ## Arreglar y formatear el código con Ruff
	uv run ruff check --fix .
	uv run ruff format .

run: ## Levantar el servidor de desarrollo
	uv run python manage.py runserver

shell: ## Abrir la consola interactiva de Django
	uv run python manage.py shell

migrations: ## Generar migraciones nuevas (ej.: make migrations app=inventario)
	uv run python manage.py makemigrations $(app)

migrate: ## Aplicar las migraciones pendientes (ej.: make migrate app=inventario)
	uv run python manage.py migrate $(app)

test: ## Correr los tests (ej.: make test app=inventario)
	uv run python manage.py test $(app)

clean: ## Borrar caches de Python y herramientas (no toca .venv ni .env)
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	find . -type f \( -name '*.py[co]' -o -name '.coverage' \) -delete
	rm -rf .ruff_cache .mypy_cache .pytest_cache
