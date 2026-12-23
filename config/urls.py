"""
URLs de Ofitec 728.

`urlpatterns` mapea rutas a vistas. Más info:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
"""

from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("admin/", admin.site.urls),
]
