"""
Configuración ASGI de Ofitec 728.

Expone el callable ASGI `application` a nivel de módulo. Más info:
https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.prod")

application = get_asgi_application()
