# `apps.core` — Núcleo

App con el catálogo estable y las utilidades compartidas por todo Ofitec 728:
espacios físicos/lógicos, roles de operador y helpers de texto. No tiene datos
de alta rotación (las personas que reciben préstamos viven en `apps.prestamos`).

## Modelos

### `ModeloConFechas`

Modelo abstracto con `creado_en` (`auto_now_add`) y `actualizado_en`
(`auto_now`). Lo heredan el resto de los modelos del proyecto que necesiten
trazabilidad básica de alta/modificación.

### `Espacio`

Lugar físico o lógico donde viven los equipos: edificio, sala, carrito,
oficina, rack, depósito u otro.

| Campo | Detalle |
|---|---|
| `nombre` | Nombre visible (máx. 150). |
| `slug` | Único (máx. 160); se autocompleta desde `nombre` en el admin. |
| `tipo` | `Espacio.Tipo`: `edificio`, `sala`, `carrito`, `oficina`, `rack`, `deposito`, `otro`. Default: `otro`. |
| `padre` | FK a sí mismo, opcional, `on_delete=PROTECT`, `related_name="hijos"`. |
| `descripcion` | Texto libre opcional. |
| `wiki_pagina` / `wiki_url` | Enlace a la página de la MediaWiki institucional. |
| `activo` | Booleano, default `True` (baja lógica). |
| `creado_en` / `actualizado_en` | Del `ModeloConFechas`. |

Reglas:

- El `slug` es único a nivel base.
- Un espacio no puede ser su propio padre (`CheckConstraint`
  `espacio_no_es_su_propio_padre`).
- No se puede borrar un espacio que tenga hijos (`PROTECT`).
- Orden por defecto: `nombre`, `id`.
- Pendiente: validar ciclos largos de jerarquía (A → B → A) en
  servicios/formularios cuando exista la UI.

## Roles de operador

Los roles viven como grupos de Django (`django.contrib.auth.Group`), no como
un modelo propio. Se crean con la migración de datos
`core.0002_grupos_de_roles`:

| Grupo | Constante en `RolOperador` |
|---|---|
| `admin_ti` | `RolOperador.ADMIN_TI` |
| `pep` | `RolOperador.PEP` |
| `directivo` | `RolOperador.DIRECTIVO` |

`NOMBRES_DE_ROLES` expone la tupla con los tres nombres. Los operadores son
`auth.User` y se habilitan agregándolos a uno o más grupos (y marcando
`is_staff` solo si deben entrar al admin). `User.is_active` cubre la baja.

## Utilidades (`apps/core/utils.py`)

- `normalizar_texto(texto)`: deja un texto listo para búsquedas, sin tildes
  (la eñe queda como `n`), en minúsculas y con espacios colapsados. Ejemplo:
  `"  José   María "` → `"jose maria"`.

## Admin

`Espacio` está registrado en el admin con búsqueda por `nombre`, `slug` y
`descripcion`, filtros por `tipo` y `activo`, `list_select_related` sobre
`padre`, `slug` autocompletado desde `nombre` y las marcas de fecha en solo
lectura.

## Pruebas

Las pruebas están en `tests/core/test_models.py` y cubren:

- normalización de texto (tildes, mayúsculas, espacios, eñe),
- unicidad de `slug`, jerarquía padre/hijos, autopadre y `PROTECT`,
- creación de los grupos de rol por migración y registro en el admin.

```bash
make test app=core
```

## Migraciones

| Migración | Qué hace |
|---|---|
| `0001_initial` | Crea `Espacio`. |
| `0002_grupos_de_roles` | Crea los grupos `admin_ti`, `pep` y `directivo`. |

## Relaciones con otras apps

- `inventario` va a referenciar `Espacio` desde `Objeto`/`Lote`.
- `apps.prestamos` consume `ModeloConFechas` y `normalizar_texto`.
- `reportes` y `wiki_integracion` van a leer `Espacio` para ubicaciones y
  enlaces a la wiki.
