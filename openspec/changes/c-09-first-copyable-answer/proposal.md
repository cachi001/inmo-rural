# Primera respuesta copiable (C-09)

## Why

Con C-08 una oferta queda aprobada y publicada, pero nadie puede usarla todavía para responder una consulta. C-09 cierra el recorrido mínimo (M1): el encargado o el vendedor preparan un texto con el enlace de la ficha, lo revisan y lo copian; antes de copiar se vuelve a comprobar que la oferta siga vigente. Sirve para mostrar el recorrido y empezar a medir (M2). De esto dependen C-11, C-16 y C-19.

## What Changes

- Base: migración `0010` con la tabla `preparacion` (`Definitiva/05-Datos.md`), con seguridad por fila, y una función acotada para la lectura pública por agencia y referencia.
- API: E04_02 (ficha pública por referencia), E04_04 (preparar), E04_05 (recuperar la propia) y E04_06 (copiar o cancelar), según `Definitiva/anexos/openapi.json`.
- Web: ficha pública mínima en `/<agencia>/<referencia>` (sin fotos ni mapa) y pantalla «Responder consultas» según las maquetas de C-04.

Fuera: compartir desde el teléfono (M4), fotos (C-11), ubicación (C-10), QR y catálogo (C-16), la conciliación por ET_01 de las preparaciones y los criterios completos de B37 y B38 (C-19), destinatario, saludo y canal.

## Criterios de aceptación

Pruebas: `apps/api/pruebas/db/test_respuesta.py`, con PostgreSQL real y dos agencias.

| ID | Criterio |
|---|---|
| C01 | Preparar una oferta publicada y disponible con su `version_comercial` da 201 `PreparacionCreada`: estado `preparada`, versión 1, texto con título, referencia y enlace, `url` igual a la de la ficha, vence en 30 minutos y `no-store`. |
| C02 | El autor recupera su preparación (E04_05) con el mismo texto y la misma `url`. |
| C03 | Copiar con la versión de la preparación da 200 `habilitada`, versión 2, texto idéntico y `enlace` igual a `url`. |
| C04 | Cancelar da 200 `cancelada` sin texto ni enlace; después no se puede copiar. |
| C05 | Si la oferta cambia entre preparar y copiar (se aprueba otra revisión), E04_05 da `caducada` sin contenido y copiar da 409 sin contenido, también repitiendo la misma clave. |
| C06 | Preparar con una `version_oferta` desfasada da 409. |
| C07 | La misma clave con la misma intención devuelve el mismo 201 sin crear otra preparación; con otra intención da 409. |
| C08 | Una preparación vencida se lee como `caducada` sin escribir en la base, y copiarla da 409. |
| C09 | La ficha pública (E04_02) de una oferta publicada da 200 `Ficha` válida, `disponible`, con contacto y `url`, sin credenciales y con `no-store`. |
| C10 | Borrador, oculta, agencia o referencia inexistente dan 404; retirada da 410 sin contenido; reservada da 200 `Antecedente` sin datos comerciales. |
| C11 | En el navegador, «Responder consultas» muestra el texto de la oferta elegida y «Copiar respuesta» lo copia; si la oferta cambió, avisa y no copia. |
| C12 | En el navegador, `/<agencia>/<referencia>` muestra la ficha mínima de una publicada y «no encontrada» para una oculta. |

## Criterios negativos

| ID | Lo que no tiene que pasar |
|---|---|
| N01 | Otra agencia prepara, lee o copia una preparación ajena, o ve la ficha bajo su nombre (404). |
| N02 | Otra persona de la misma agencia lee o usa una preparación que no es suya (404). |
| N03 | El colaborador prepara (403). |
| N04 | Se acepta destinatario, canal, saludo u otro campo no declarado (400, sin crear ni cambiar nada). |
| N05 | Una preparación ya habilitada sigue entregando el texto después de un cambio de la oferta. |
| N06 | Se prepara una oferta reservada o en borrador (422). |
| N07 | Se copia una oferta que se ocultó después de preparar (409 sin contenido). |
| N08 | Aparecen texto, enlace, referencia o datos personales en registros o trazas (revisión del código y de los registros en la demo). |

## Cierres de la base

| ID | Qué entra |
|---|---|
| K01 | `knowledge-base/entrega/C-09.md`: decisiones (30 minutos, caducidad calculada al leer, texto sin saludo), cómo se verificó y consumo de tokens. |
| K02 | Para C-12, C-13 y C-19: las operaciones que suben `version_comercial` ya invalidan las preparaciones, porque la caducidad se calcula al leer. Si alguna invalidación no cambia ese contador (suspensión, canal, imagen), tiene que marcar la preparación. |
| K03 | `CHANGES.md`: la zona real queda en `apps/api/inmorural_api/publico/` y `respuesta/`, como hizo C-08. |

## Capabilities

### New Capabilities
- `ficha-publica`: leer la ficha mínima de una oferta publicada por agencia y referencia.
- `respuesta-copiable`: preparar, recuperar, copiar o cancelar una respuesta con vigencia comprobada.

### Modified Capabilities
- Ninguna.

## Impact

- **Zona:** `apps/api/inmorural_api/publico/`, `apps/api/inmorural_api/respuesta/`, `apps/web/publico/`, `apps/web/respuesta/`.
- **Fuera de la zona:** la migración en `apps/api/inmorural_api/db/`, las rutas de `apps/web/app/`, el menú del panel y la ficha en `CHANGES.md`.
- **Dependencias nuevas:** ninguna prevista.
- **Gobierno:** ALTO. Nivel Rein L: abre la primera lectura pública y está en juego RN47.
