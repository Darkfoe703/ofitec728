"""
Configuración WSGI de Ofitec 728.

Expone el callable WSGI `application` a nivel de módulo. Más info:
https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.prod")

application = get_wsgi_application()
