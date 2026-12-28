# Proposal

## Why

Hoy no hay tablas, y la API y el trabajador entran a PostgreSQL con el superusuario. Si se construye sobre eso, un filtro olvidado en una consulta mostraría datos de otra agencia. C-02 crea las tablas base con el aislamiento dentro de la base, antes de que otras fichas dependan de ellas. Cubre B12, B02, B83, B84 y el control S04.

## What Changes

- Primera migración de Alembic con nueve tablas: `agencia`, `persona`, `invitacion`, `membresia`, `inmueble`, `oferta`, `revision`, `comando` y `actividad`.
- Seguridad por fila activada y forzada en las nueve.
- Usuarios de base separados para migraciones, API, trabajador y plataforma, sin privilegios para saltear el aislamiento.
- **BREAKING** (solo entornos locales): la API y el trabajador dejan de usar el superusuario y de tener acceso a su clave.
- Una forma única de abrir una transacción con agencia y persona, para todas las fichas.
- Datos sintéticos de dos agencias, fuera de las imágenes que se despliegan.
- Cupos separados de lectura y escritura, y un presupuesto de conexiones documentado y medido.
- Migraciones repetibles, recuperables tras una interrupción y compatibles con la versión anterior.

**Fuera de alcance:** las otras 11 tablas, que llegan con su ficha; operaciones de la API e ingreso con Clerk (C-04); cola de trabajos (C-05); respaldos (C-21); PgBouncer y datos reales.

## Capabilities

### New Capabilities

- `aislamiento-agencias`: qué filas ve y modifica cada usuario de la base, y con qué claves entra cada servicio.
- `modelo-base`: tablas, claves e invariantes que la base hace cumplir.
- `migraciones-base`: aplicar, repetir, recuperar y convivir con la versión anterior.
- `datos-sinteticos`: ejemplos de dos agencias, separados de lo que se publica.
- `capacidad-base`: límites de conexiones y reserva para escrituras.

### Modified Capabilities

Ninguna en `openspec/specs/`: las de C-01 todavía no se archivaron. La reversión de `entrega-verificable` se mantiene y se vuelve a comprobar con tablas reales.

## Impact

- **Código:** `apps/api/inmorural_api/db/`, zona de la ficha. Fuera de ella: `packages/comun/` (transacción con agencia) e `infra/` (usuarios, claves y paso de migración).
- **Dependencias:** Alembic 1.20.1, ya aprobada. No hace falta otra: ninguna de las nueve tablas tiene geometría.
- **API:** el contrato no cambia.
- **Equipo:** frena a C-03, C-04, C-05 y C-21.
- **Rama:** parte de C-01 en `929062d`, todavía sin unir. Si C-01 cambia, hay que traer el cambio antes de unir C-02.
- **Pendiente:** D02 y las decisiones 3 a 5 de `design.md`, a cargo del responsable técnico.
