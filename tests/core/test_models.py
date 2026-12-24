"""Pruebas de los modelos, roles y admin del núcleo."""

from django.contrib import admin
from django.contrib.auth.models import Group
from django.db import IntegrityError, transaction
from django.db.models import ProtectedError
from django.test import TestCase

from apps.core.models import Espacio
from apps.core.roles import NOMBRES_DE_ROLES
from apps.core.utils import normalizar_texto


class TestNormalizacionDeTexto(TestCase):
    def test_saca_tildes_mayusculas_y_espacios_de_mas(self):
        self.assertEqual(normalizar_texto("  José   María  "), "jose maria")

    def test_la_enie_queda_como_n(self):
        self.assertEqual(normalizar_texto("Muñoz"), "munoz")


class TestEspacio(TestCase):
    def test_el_slug_es_unico(self):
        Espacio.objects.create(nombre="Sala 2", slug="sala-2", tipo=Espacio.Tipo.SALA)

        with self.assertRaises(IntegrityError), transaction.atomic():
            Espacio.objects.create(nombre="Otra Sala 2", slug="sala-2", tipo=Espacio.Tipo.SALA)

    def test_acepta_padre_e_hijos(self):
        edificio = Espacio.objects.create(
            nombre="Edificio", slug="edificio", tipo=Espacio.Tipo.EDIFICIO
        )
        sala = Espacio.objects.create(
            nombre="Sala 2",
            slug="sala-2",
            tipo=Espacio.Tipo.SALA,
            padre=edificio,
        )

        self.assertEqual(list(edificio.hijos.all()), [sala])
        self.assertEqual(sala.padre, edificio)

    def test_no_puede_ser_su_propio_padre(self):
        sala = Espacio.objects.create(nombre="Sala 2", slug="sala-2", tipo=Espacio.Tipo.SALA)
        sala.padre = sala

        with self.assertRaises(IntegrityError), transaction.atomic():
            sala.save()

    def test_no_deja_borrar_un_espacio_con_hijos(self):
        edificio = Espacio.objects.create(
            nombre="Edificio", slug="edificio", tipo=Espacio.Tipo.EDIFICIO
        )
        Espacio.objects.create(
            nombre="Sala 2", slug="sala-2", tipo=Espacio.Tipo.SALA, padre=edificio
        )

        with self.assertRaises(ProtectedError):
            edificio.delete()


class TestRolesOperador(TestCase):
    def test_los_grupos_de_roles_se_crean_con_las_migraciones(self):
        creados = set(
            Group.objects.filter(name__in=NOMBRES_DE_ROLES).values_list("name", flat=True)
        )

        self.assertEqual(creados, {"admin_ti", "pep", "directivo"})
        self.assertEqual(NOMBRES_DE_ROLES, ("admin_ti", "pep", "directivo"))

    def test_admin_registra_los_modelos_del_nucleo(self):
        self.assertTrue(admin.site.is_registered(Espacio))
