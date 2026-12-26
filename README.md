# Ofitec 728

Sistema interno de gestión operativa de la Oficina Técnica / Sala Técnica de la Escuela 728: inventario, préstamos, mantenimiento y reportes.

Antes de tocar código, datos o infraestructura, leé [`AGENT.md`](AGENT.md). El plan y las decisiones están en [`PLAN.md`](PLAN.md) e [`INDAGACIONES.md`](INDAGACIONES.md).

## Idioma del desarrollo

> Siempre es recomendable hacer el desarrollo íntegramente en inglés. Sin embargo, para facilitar el mantenimiento en un entorno educativo, este proyecto se hará en español.
>
> — Marco Antonio Romero, 2026-12-20

## Instalar uv

Las dependencias se manejan con [uv](https://docs.astral.sh/uv/) (`pyproject.toml` + `uv.lock`). `uv` es un binario independiente, no una dependencia de la app: se instala aparte, sin `sudo` y sin tocar el `.venv`.

```bash
# Opción 1: con pipx (si ya lo tenés instalado; en Debian: sudo apt install pipx)
pipx install uv

# Opción 2: instalador oficial de Astral (deja el binario en ~/.local/bin)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Verificar que quedó disponible en el PATH
uv --version
```

> En Debian 13 (trixie) `uv` no está empaquetado en los repos oficiales, por eso no se instala con `apt`.

## Agregar dependencias

Las dependencias se manejan **siempre con uv** (nunca con `pip install` a mano dentro del `.venv`):

```bash
uv add nombre-del-paquete        # dependencia de la app (va a [project].dependencies)
uv add --dev nombre-del-paquete  # solo desarrollo: tests, linters, etc. (va al grupo dev)
uv remove nombre-del-paquete     # sacar una dependencia
uv sync                          # aplicar el lock al .venv (después de un pull, por ejemplo)
```

`uv add` y `uv remove` ya actualizan `pyproject.toml`, `uv.lock` y `.venv/`. Se versionan `pyproject.toml` y `uv.lock`; `.venv/` no.

## Desarrollo local

```bash
cp .env.example .env    # si todavía no tenés tu .env; completá los valores
uv sync                 # crea/actualiza el .venv desde uv.lock
make migrate            # aplica migraciones (requiere PostgreSQL configurado en .env)
make run                # levanta el servidor de desarrollo
```

## Docker Compose (desarrollo local)

Alternativa a usar tu `.venv` y tu PostgreSQL local: levanta PostgreSQL 18 y Django en contenedores con las mismas variables del `.env`.

```bash
docker compose up --build -d     # construye la imagen y levanta db + web
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser  # opcional, para entrar al admin
docker compose exec web python manage.py test
```

- App: <http://127.0.0.1:8000> (escucha solo en local; el puerto se cambia con `WEB_PORT` en `.env`).
- El código se monta como volumen en `/app`, así que los cambios se ven sin rebuild. Si cambiás dependencias (`pyproject.toml`/`uv.lock`), corré `docker compose build web`.
- La base **no** publica el puerto 5432 al host (evita chocar con un PostgreSQL local). Para entrar con `psql`:
  ```bash
  docker compose exec db sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
  ```
- Los datos quedan en el volumen `ofitec728_postgres_data`. `docker compose down` baja todo y conserva los datos; `docker compose down -v` **borra la base del compose**.
- Logs: `docker compose logs -f web`.

## Atajos con Make

`make` o `make help` lista los targets disponibles:

| Comando | Qué hace |
|---|---|
| `make check` | Ruff (lint y formato), mypy y `manage.py check` |
| `make format` | Arregla y formatea el código con Ruff |
| `make run` | Levanta el servidor de desarrollo (`runserver`) |
| `make shell` | Abre la consola interactiva de Django (`shell`) |
| `make migrations` / `make migrate` | Genera migraciones nuevas o aplica las pendientes (aceptan `app=...`) |
| `make test` | Corre los tests (acepta `app=...`) |
| `make clean` | Borra caches de Python y herramientas (no toca `.venv` ni `.env`) |

## Calidad de código

Las herramientas de desarrollo están en el grupo `dev` de `pyproject.toml` y configuradas ahí mismo:

- **Ruff**: linter y formatter (reglas `E`, `W`, `F`, `I`, `B`, `UP` y `DJ` de Django; largo de línea 100).
- **mypy**: chequeo estático de tipos. Por ahora Django se analiza sin stubs; cuando haya modelos evaluamos sumar `django-stubs`.

Antes de dar una tarea por terminada, corré `make format` y `make check`.
