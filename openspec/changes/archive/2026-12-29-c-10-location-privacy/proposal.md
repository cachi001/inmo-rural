# Ubicación y privacidad (C-10)

## Why

Hoy una propiedad se publica solo con el nombre de su zona. Hace falta guardar dónde está de verdad, para el equipo, y mostrar al visitante una ubicación aproximada, sin que el punto privado salga nunca (RN10, RN12 y RN47). C-11, C-15 y C-16 dependen de esto.

## What Changes

- Base: migración `0011` con las tablas `ubicacion` y `permiso_precision`, con seguridad por fila. El contorno queda como columna vacía hasta C-15.
- API: E03_01 (consultar) y E03_02 (guardar la ubicación y la entrada), según `Definitiva/anexos/openapi.json`.
- Público: la ficha (E04_02) y la vista previa (E02_11) suman `ubicacion`, solo con la precisión y el punto público.
- Comando interno para registrar y dar de baja el permiso de ubicación exacta (OP-P).
- Web: pantalla «Ubicación» con mapa y carga manual, y la ubicación en «Revisión».

Fuera: el mapa en la ficha pública (C-16), el contorno y la fracción (C-15, E03_03), ocultar por riesgo (C-13, E02_13), publicar ubicaciones exactas e indicar cómo llegar (después de C-13), y buscar direcciones.

## Decisiones aprobadas (m3, 2026-12-28)

1. La exacta se puede respaldar y guardar, pero no enviar ni aprobar hasta C-13.
2. El permiso del propietario se registra con un comando interno, sin pantalla ni ruta.
3. La zona pública se elige a mano y se rechaza a menos de 1 km del punto privado o de la entrada.
4. Sin ubicación cargada se puede publicar igual, con el nombre de la zona.
5. Al editar algo publicado se copia la ubicación aproximada, sin la confirmación de la entrada ni los permisos. El relevo de un borrador empieza sin ubicación.

6. La decisión 5 vale también al corregir una propiedad devuelta: si no, la corrección perdería la ubicación.

## Criterios de aceptación

Con PostgreSQL real y dos agencias, salvo A10 a A12.

| ID | Criterio |
|---|---|
| A01 | Guardar una ubicación aproximada da 200 `Ubicacion`, sube la versión de la oferta y E03_01 devuelve lo mismo, con `no-store`. |
| A02 | La ficha pública y la vista previa de una oferta con ubicación traen solo `precision` y `punto`. |
| A03 | Sin punto público, la ficha se publica sin `ubicacion`. |
| A04 | El vendedor y el colaborador proponen punto, zona y entrada (200); confirmar la entrada les da 403. |
| A05 | La zona a menos de 1 km del punto privado o de la entrada da 422 y no guarda. |
| A06 | Guardar una ubicación distinta en un borrador borra el permiso de difusión `autorizada`; guardar la misma, no. |
| A07 | La exacta sin permiso vigente para esa entrada da 422; con permiso vigente, 200. |
| A08 | Una revisión con ubicación exacta no se envía ni se aprueba (422). |
| A09 | Editar una publicada o corregir una devuelta conserva la ubicación aproximada, con la entrada sin confirmar. El relevo empieza sin ubicación. |
| A10 | En el navegador se marcan los tres puntos en el mapa y se guardan. |
| A11 | Si el mapa no carga, se escriben las coordenadas a mano y se guardan. |
| A12 | «Revisión» muestra qué va a ver el visitante. |

## Criterios negativos

| ID | Lo que no tiene que pasar |
|---|---|
| N01 | El punto privado o la entrada aparecen en E04_02, E04_04 a E04_06, E02_11, una página pública, un error, un registro o una traza. |
| N02 | Otra agencia lee o cambia la ubicación (404). |
| N03 | Se cambia la ubicación de una revisión enviada, aprobada o cerrada. |
| N04 | Se mueve una entrada ya respaldada por un permiso (422). |
| N05 | Dos personas se pisan la ubicación: la segunda recibe 409. |
| N06 | Mover el punto privado o la zona mueve la entrada. |
| N07 | La función de la ficha pública puede leer las columnas privadas de la base. |

## Capabilities

### New Capabilities
- `ubicacion-privada`: guardar el punto privado, la zona pública y la entrada de una revisión, y mostrar al público solo la zona.
- `permiso-de-precision`: respaldar, dar de baja y comprobar el permiso del propietario para una ubicación exacta.

### Modified Capabilities
- Ninguna. La edición del borrador suma comportamiento, descrito en `ubicacion-privada`.

## Impact

- **Zona:** `apps/api/inmorural_api/ubicacion/`, `apps/web/ubicacion/`, `apps/api/inmorural_api/revision/`, `apps/web/revision/`.
- **Fuera de la zona:** la migración y `usuarios.py` (instala PostGIS) en `db/`; `ofertas/comandos.py` y `ofertas/rutas.py` (copia al abrir otra revisión); `infra/README.md`; en la web, las rutas de `app/`, la barra de secciones (`cartera/Pasos.tsx`, que sale de `cartera/Editor.tsx`), `comun/csp.ts` y `proxy.ts`; y las pruebas que fijan la última migración.
- **Dependencia nueva:** `maplibre-gl` 6.23.1, ya prevista en el stack.
- **Servicio externo:** mapa base del IGN (Argenmap). Falta su respuesta escrita sobre uso comercial antes de producción.
- **Gobierno:** CRÍTICO.
