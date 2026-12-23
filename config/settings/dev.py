"""Configuración para desarrollo local: DEBUG prendido por defecto."""

from . import base
from .base import *

DEBUG = env.bool("DJANGO_DEBUG", default=True)

# Si no definiste hosts en el `.env`, dejamos los de siempre para laburar en local.
ALLOWED_HOSTS = base.ALLOWED_HOSTS or ["localhost", "127.0.0.1", "[::1]"]

# En desarrollo los mails salen por consola y no tocan la red.
MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.console.EmailBackend",
    },
}
