# syntax=docker/dockerfile:1

# Copiamos solo el binario de uv desde su imagen oficial.
FROM ghcr.io/astral-sh/uv:0.14.0 AS uv

FROM python:3.13-slim-trixie

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_PYTHON_DOWNLOADS=never \
    PATH="/opt/venv/bin:$PATH"

COPY --from=uv /uv /uvx /bin/

WORKDIR /app

# Primero las dependencias: si no cambian pyproject/uv.lock, Docker reutiliza la capa.
COPY pyproject.toml uv.lock README.md ./
RUN uv sync --frozen --no-install-project

# El código va después; en desarrollo Compose monta el repo encima de /app.
COPY . .

EXPOSE 8000

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
