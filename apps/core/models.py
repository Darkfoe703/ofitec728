"""Modelos del núcleo: espacios y datos de apoyo."""

from django.db import models


class ModeloConFechas(models.Model):
    """Modelo abstracto con marcas de alta y última modificación."""

    creado_en = models.DateTimeField("creado en", auto_now_add=True)
    actualizado_en = models.DateTimeField("actualizado en", auto_now=True)

    class Meta:
        abstract = True


class Espacio(ModeloConFechas):
    """Lugar físico o lógico donde viven los equipos (edificio, sala, carrito, etc.)."""

    class Tipo(models.TextChoices):
        EDIFICIO = "edificio", "Edificio"
        SALA = "sala", "Sala"
        CARRITO = "carrito", "Carrito"
        OFICINA = "oficina", "Oficina"
        RACK = "rack", "Rack"
        DEPOSITO = "deposito", "Depósito"
        OTRO = "otro", "Otro"

    nombre = models.CharField("nombre", max_length=150)
    slug = models.SlugField("slug", max_length=160, unique=True)
    tipo = models.CharField("tipo", max_length=20, choices=Tipo.choices, default=Tipo.OTRO)
    padre = models.ForeignKey(
        "self",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="hijos",
        verbose_name="padre",
    )
    descripcion = models.TextField("descripción", blank=True)
    wiki_pagina = models.CharField("página en la wiki", max_length=255, blank=True)
    wiki_url = models.URLField("URL en la wiki", max_length=500, blank=True)
    activo = models.BooleanField("activo", default=True)

    class Meta:
        verbose_name = "espacio"
        verbose_name_plural = "espacios"
        ordering = ["nombre", "id"]
        constraints = [
            models.CheckConstraint(
                condition=~models.Q(id=models.F("padre")),
                name="espacio_no_es_su_propio_padre",
            ),
        ]

    def __str__(self) -> str:
        return self.nombre
