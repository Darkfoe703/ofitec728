"""Settings de Ofitec 728, separados por entorno.

- `config.settings.base`: lo común, leído desde `.env` o del entorno.
- `config.settings.dev`: desarrollo local (lo usa `manage.py`).
- `config.settings.prod`: producción atrás de un proxy con TLS (lo usan WSGI/ASGI).
"""
