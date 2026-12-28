# Diseño

## Context

Las tablas `inmueble`, `oferta`, `revision`, `comando` y `actividad` existen desde C-02, con seguridad por fila. `exigir(<operación>)` de C-04 da el perfil y la membresía; la matriz ya incluye E02 y ET_01 para los tres perfiles. El contrato ya declara las nueve operaciones.

## Goals / Non-Goals

**Goals:** las nueve operaciones, cartera y editor de datos.
**Non-Goals:** ubicación, fotos, revisión, publicación, descarte, lotes de un loteo en la web.

## Decisions

### 1. Módulo `ofertas` con SQL explícito
Como `auth`: rutas, modelos Pydantic (`extra='forbid'`) y consultas `text()`, filtrando por agencia además de la seguridad por fila. Sin ORM nuevo.

### 2. Concurrencia sobre `Oferta.version`
E02_08 actualiza la oferta con `WHERE version = :esperada`. Si no afecta filas, 409 con `version_actual`. El borrador vigente se reescribe; si no hay, se crea con el número siguiente. Con una revisión en revisión, 409.

### 3. Comandos
En una transacción: fila en `comando` (clave única por agencia y persona, `firma` = huella de operación, ruta, versión esperada y cuerpo), efecto y `actividad`. Misma clave y firma: se devuelve el recurso sin repetir. Misma clave y otra firma: 409. En E02_08, si la oferta ya avanzó respecto de `version_resultado`, la repetición responde 409 con `version_actual`, para no presentar otro contenido como el que se guardó; ET_01 sigue dando el recibo.

### 4. Cambio de contrato (PR propio contra `develop`)
- `Edicion`: `uso_actual`, `acceso`, `agua`, `mejoras`, texto opcional de 1 a 200.
- `Oferta.resumen` (solo lectura; sin revisión trae solo el tipo): `tipo`, `estado` de la revisión, `titulo`, `zona`, `ofrecida_m2`, `cubierta_m2`, `precio`.
- Se registra como M19 en la base de conocimiento y se regenera el cliente.

Alternativa descartada: pedir cada revisión por separado (una consulta por fila y sin tipo).

### 5. Búsqueda en la cartera
El contrato filtra por referencia, no por nombre ni tipo. La web trae todas las páginas y filtra en el navegador; alcanza para el volumen del piloto.

### 6. Web
Componentes de servidor y acciones de servidor en `apps/web/cartera/`; el token no llega a la API desde el navegador. El alta son tres pedidos (inmueble, oferta, borrador), cada uno con su clave: si uno falla, reintentar retoma sin duplicar.

### 7. Cómo se leen los campos de la maqueta
| Maqueta | Dato |
|---|---|
| Nombre, Paraje, Descripción pública | `titulo`, `zona`, `descripcion` |
| Referencia | `referencia` (y `codigo` del inmueble), guardada en minúsculas y mostrada en mayúsculas |
| Superficie (ha) | `ofrecida_m2` = ha × 10.000 |
| Precio por ha (USD) | `precio` con modo, moneda y base elegibles |
| Fotos en la lista | recuadro vacío hasta C-11 |

El loteo no abre oferta, así que el formulario no lo ofrece.

**Casas** (M10 revisado, Emiliano 2026-12-28): se cargan con superficie cubierta y, aparte y opcional, la del terreno; ninguna reemplaza a la otra. La web solo ofrece precio total o «a consultar». La API sigue `Definitiva`: un borrador de casa con base `ha` se conserva, y C-08 impide enviarlo o publicarlo. Departamento y local siguen solo en registro privado.

### 8. Decisiones D01 y D04
Ratificadas por Emiliano el 2026-12-28 con las opciones recomendadas. En C-06 pesan: D01-02 (se confirma la lectura del importe), D04-01, D04-02 y D04-04. Las exigencias para enviar a revisión las aplica C-08; acá el borrador admite faltantes.

## Risks / Trade-offs
- **[Contrato ampliado]** → campos opcionales: nada de lo publicado deja de ser válido.
- **[Filtro en el navegador]** → si la cartera crece, hará falta filtrar en la API (C-17 lo trata para el catálogo).
- **[Marco del panel compartido con C-14]** → se hace chico y en `comun/`.

## UI Mockups
- Design system revision: 3
- Decision: yes (2026-12-28)
- Mockups: `mockups/` (parten de `openspec/changes/archive/2026-12-27-c-04-auth-clerk-authz/mockups/`)
- Preview: rendered (2026-12-28, `mockups/previews/`)
- Visual verify: differences (2026-12-28), intencionales; revisión 3 aplicada; ver `knowledge-base/entrega/C-06.md`
- Approval: approved (2026-12-28, by user), revisión 3: celular, sin pasos ni tarjetas y desplegables

## Open Questions
- Ninguna.
