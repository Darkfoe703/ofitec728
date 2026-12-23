#!/usr/bin/env python
"""Utilidad de línea de comandos de Django para tareas administrativas."""

import os
import sys


def main():
    """Corré las tareas administrativas de Django."""
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.dev")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "No se pudo importar Django. Fijate si está instalado y disponible "
            "en la variable de entorno PYTHONPATH, y si activaste el entorno virtual."
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
