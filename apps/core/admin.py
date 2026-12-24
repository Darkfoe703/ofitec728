"""Configuración del admin para el núcleo."""

from django.contrib import admin

from .models import Espacio


@admin.register(Espacio)
class EspacioAdmin(admin.ModelAdmin):
    list_display = ("nombre", "tipo", "padre", "activo", "actualizado_en")
    list_filter = ("tipo", "activo")
    search_fields = ("nombre", "slug", "descripcion")
    prepopulated_fields = {"slug": ("nombre",)}
    list_select_related = ("padre",)
    readonly_fields = ("creado_en", "actualizado_en")
