# Fotos publicadas: pantalla, orden, portada y descarga revalidada (C-11b)

## Why

C-11a guarda cada foto en privado, prepara una copia sin metadatos y deja que el encargado la autorice o la revoque, pero ninguna foto llega todavía a una ficha. C-11b cierra el ciclo: la inmobiliaria elige qué fotos lleva cada revisión y en qué orden, la vista previa y la ficha pública las muestran con la portada primero, y una revocación o una baja las cortan en el momento, también en los enlaces que ya circulaban. Frena a C-21 y C-24a.

## What Changes

- Base: migración `0018` con la tabla `foto_revision` (`Definitiva/05-Datos.md`), con seguridad por fila activada y forzada, disparadores que solo asocian una foto autorizada de la misma oferta a un borrador y que congelan las fotos de una revisión enviada salvo para sacar una revocada, y tres funciones acotadas para la lectura pública (`imagenes_publicas`, `imagen_publica`, `portadas_publicas`).
- API:
  - E02_08 acepta `fotos` (hasta 30, autorizadas, de la misma oferta y agencia; se pueden reusar las de otra revisión de la oferta). Sin la lista se conservan, y una revisión nueva copia las de la anterior.
  - E02_09, E02_11 y E04_02 devuelven las fotos en orden, con la portada primero.
  - E04_03 sirve la copia depurada revalidando, en cada pedido, publicación, disponibilidad, revisión publicada y permiso de la foto, con `no-store` y sin redirigir.
  - E07_05: revocar saca la foto de todas las revisiones, corre las posiciones y caduca lo preparado, en la misma operación.
  - E02_12: relevar un borrador conserva sus fotos, y aprobar exige el orden consecutivo.
- Web: pantalla de fotos en `apps/web/fotos/` (subir, estados, elegir, ordenar, portada, autorizar y revocar), dos rutas del panel que pasan la foto a la API con el token del servidor, y la ficha pública con galería.
- Entrada: 11 MB solo en la carga de fotos de la pantalla del panel.

Al integrar con C-13, C-15, C-16, C-17 y C-18b entraron además la portada en el catálogo y las comprobaciones con fotos de la oculta, la retirada, la protegida y la exacta vencida. Fuera: fotos en el mapa.

## Criterios de aceptación

Pruebas: `apps/api/pruebas/db/test_publicar_fotos.py` y `apps/web/pruebas/fotos.test.tsx` (commit `75fd751`), con PostgreSQL real, dos agencias y un doble en memoria del almacén. Ocultar, retirar o reservar se simulan en la base, como en C-09.

| ID | Criterio |
|---|---|
| C01 | El borrador asocia las fotos en el orden pedido, y la revisión las devuelve igual. |
| C02 | Reordenar o quitar cambia la portada sin duplicar asociaciones; la lista vacía las saca todas. |
| C03 | Una foto de la revisión aprobada se reusa en el borrador nuevo sin tocar la aprobada. |
| C04 | La vista previa trae las imágenes en orden. |
| C05 | La ficha pública lista las copias en orden y E04_03 entrega cada copia depurada, con su tipo. |
| C06 | Revocar saca la foto de todas las revisiones y de la ficha, y el enlace viejo deja de servir imagen. |
| C07 | Revocar caduca la respuesta preparada: no se puede copiar. |
| C08 | Ocultar, retirar o reservar corta la descarga de todas las fotos. |
| C09 | La pantalla deja subir JPEG o PNG, muestra el estado de cada foto, respeta el orden con la portada primero, la encargada autoriza las listas y revoca pendientes, listas o autorizadas, y mover y hacer portada no pierden ni repiten fotos. |
| C10 | La ficha pública muestra las fotos en orden con la portada primero, con texto alternativo; sin fotos sigue mostrando el texto. |

## Criterios negativos

| ID | Lo que no tiene que pasar |
|---|---|
| N01 | Más de 30 fotos en una revisión: 422 y quedan las 30 anteriores. |
| N02 | Asociar una foto pendiente, lista o revocada: 422 sin cambios. |
| N03 | Asociar una foto de otra oferta o de otra agencia: 404 o 422 sin cambios, y la ficha no sale bajo el nombre de otra agencia. |
| N04 | Una revisión enviada o aprobada cambia sus fotos. |
| N05 | La imagen pública sale de algo que no sea la revisión publicada de esa agencia y referencia. |
| N06 | Sin perfil de encargada hay botones de autorizar o revocar. |
| N07 | Un texto autorizado sin fotos no se publica, o la foto de la revisión anterior se sigue sirviendo. |
| N08 | La imagen pública admite caché compartida o redirige. |

## Cierres de la base

| ID | Qué entra |
|---|---|
| K01 | La deuda para el integrador, listada en `knowledge-base/entrega/C-11b.md`. |
| K02 | La decisión de servir las imágenes por la API con revalidación, y no con URLs firmadas del almacén, con su porqué, en `design.md`. |
| K03 | La pantalla de fotos en `knowledge-base/12_pantallas_y_navegacion.md`. |

## Capabilities

### New Capabilities
- `fotos-publicadas`: elegir y ordenar las fotos de una revisión, mostrarlas en la vista previa y la ficha, servirlas revalidadas y cortarlas al revocar o dar de baja.

### Modified Capabilities
- `ficha-publica`: la ficha suma las fotos en orden; el mapa sigue fuera.

## Impact

- **Zona:** `apps/api/inmorural_api/fotos/`, `apps/api/inmorural_api/publico/`, `apps/api/inmorural_api/revision/`, `apps/web/fotos/`, `apps/web/publico/`, `apps/web/cartera/`.
- **Fuera de la zona:** la migración en `apps/api/inmorural_api/db/`, el borrador en `ofertas/` (`rutas.py`, `consultas.py`, `modelos.py`), las rutas del panel en `apps/web/app/`, el ícono del enlace en `disponibilidad/Operar.tsx`, la entrada (`infra/entrada/inmorural.conf.template`) y las pruebas que fijaban la migración anterior (detalle en `knowledge-base/entrega/C-11b.md`).
- **Dependencias nuevas:** ninguna.
- **Gobierno:** CRITICO. Nivel Rein L: fotos privadas que pasan a ser públicas y cortes que tienen que valer también para enlaces anteriores.
