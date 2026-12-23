"""Configuración de producción, atrás de un proxy inverso con TLS."""

from .base import *

# En producción DEBUG queda apagado siempre, aunque lo pidan por variable de entorno.
DEBUG = False

# Si la clave es de ejemplo o está vacía, mejor que ni arranque.
if (
    not SECRET_KEY
    or SECRET_KEY.startswith("django-insecure-")
    or SECRET_KEY == "cambiar-por-clave-secreta"
):
    raise RuntimeError("DJANGO_SECRET_KEY tiene que ser una clave real y secreta en producción.")
if not ALLOWED_HOSTS:
    raise RuntimeError("DJANGO_ALLOWED_HOSTS tiene que estar definido en producción.")

# TLS termina en el proxy (Caddy/nginx), así que le creemos a su cabecera.
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

# Cookies solo por HTTPS y redirección a HTTPS; las dos cosas salen del `.env`.
SESSION_COOKIE_SECURE = env.bool("DJANGO_SECURE_COOKIES", default=True)
CSRF_COOKIE_SECURE = env.bool("DJANGO_SECURE_COOKIES", default=True)
SECURE_SSL_REDIRECT = env.bool("DJANGO_APP_FORCE_TLS", default=True)
