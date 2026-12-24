"""Roles de los operadores del sistema (PEP, directivos y administradores).

Cada rol se corresponde con un grupo de Django del mismo nombre; los permisos
se asignan a esos grupos.
"""

from django.db import models


class RolOperador(models.TextChoices):
    ADMIN_TI = "admin_ti", "Admin TI"
    PEP = "pep", "PEP"
    DIRECTIVO = "directivo", "Directivo"


NOMBRES_DE_ROLES = tuple(RolOperador.values)
