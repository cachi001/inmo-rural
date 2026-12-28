# Design

## Context

C-01 dejó una base con un único usuario, `inmorural`, que es superusuario. PostgreSQL nunca aplica la seguridad por fila a un superusuario. Además, la API y el trabajador montan el volumen que guarda su clave. El modelo aprobado está en `Definitiva/anexos/modelo.dbml`. Los motivos están en [proposal.md](proposal.md).

## Goals / Non-Goals

**Goals:**

- Que un filtro olvidado devuelva cero filas ajenas.
- Que las fichas siguientes tengan una sola forma de trabajar con una agencia.

**Non-Goals:**

- Reemplazar los permisos de la API: la base separa agencias, no decide qué puede hacer R, O o S.
- Proteger de código malicioso dentro de la API: quien ejecuta SQL libre con su usuario puede fijar otra agencia.

## Recorrido

```mermaid
sequenceDiagram
  participant S as API
  participant B as PostgreSQL
  S->>B: abre transacción
  S->>B: fija persona
  S->>B: lee sus vínculos activos
  S->>B: fija agencia A
  S->>B: consulta ofertas, sin filtro
  B-->>S: solo filas de A
  S->>B: confirma
  Note over S,B: persona y agencia quedan vacías
```

## Decisions

### 1. Usuarios de la base

| Usuario | Entra | Puede |
|---|---|---|
| `inmorural` | Solo el paso de preparación | Crear usuarios. No lo usa ningún servicio |
| `inmorural_migraciones` | Paso de migración | Es dueño de las tablas y cambia el esquema |
| `inmorural_api` | API | Leer y escribir con agencia fijada; en `actividad`, solo leer y agregar |
| `inmorural_trabajador` | Trabajador | Conectarse. C-05 le da permisos sobre `trabajo` |
| `inmorural_plataforma` | Nadie todavía | Alta y estado de agencias. Se habilita con la ficha que implemente esas operaciones |
| `inmorural_funciones` | Nadie, no puede iniciar sesión | Dueño de las funciones que cruzan agencias |

Ninguno, salvo `inmorural`, es superusuario ni tiene `BYPASSRLS`. Se descartó un solo usuario limitado: un error en el trabajador tendría los permisos de la API.

### 2. Agencia y persona dentro de la transacción

`packages/comun` ofrece una única función para abrir una transacción con persona y agencia. Usa `set_config(..., true)`, que se borra al terminar. Después de usarse, el valor puede quedar como texto vacío y no como nulo; una función de la base trata los dos casos como «sin agencia».

Se descartó fijarla en la conexión: al reutilizarla, el pedido siguiente heredaría la agencia (PR34).

### 3. Lecturas antes de elegir agencia · aprobada el 2026-12-27

- **Mis vínculos (E01_01):** una segunda política permite leer los propios, **solo si no hay agencia fijada**. Sin esa condición, las políticas se suman y una consulta en A mostraría también vínculos de B.
- **Agencia por `slug` (E04):** una función devuelve solo el identificador de una agencia activa.

### 4. Plataforma y trabajador · aprobada el 2026-12-27

- **Plataforma:** usuario propio, con permisos por columna. Lee `id`, `estado` y `version`; en el alta también escribe la agencia, la persona, el primer vínculo y el comando. La alternativa, una marca sobre el usuario de la API, es más simple pero deja esas operaciones a un error de distancia.
- **Trabajador:** en C-05, una función reclamará una tarea y devolverá su identificador y su agencia. Luego fija esa agencia como cualquier servicio.

### 5. Persona · aprobada el 2026-12-27

No tiene agencia. Cada persona ve su registro; con una agencia fijada, se ven quienes tienen o tuvieron vínculo con ella, para mostrar autores.

### 6. Una clave por servicio

Cada usuario tiene su clave en un volumen propio, que se monta solo donde se usa. La del superusuario queda en `base` y en el paso de preparación. Se conserva el mecanismo de C-01: claves al azar, creadas la primera vez.

### 7. Orden de arranque

`preparacion` crea las claves, `base` arranca, `usuarios` crea o actualiza los usuarios y `migraciones` aplica Alembic. API y trabajador esperan a que este último termine bien. `usuarios` se puede repetir, y así también sirve para un volumen creado con C-01: los guiones de inicio de la imagen de PostgreSQL solo corren con la base vacía.

### 8. Migraciones

- Cada migración corre en una transacción: un corte la deshace entera.
- Un bloqueo de aviso impide dos ejecuciones a la vez, y un plazo evita esperar sin fin.
- Los cambios se agregan primero y se quitan en una entrega posterior. Así funciona la versión anterior de los servicios.
- Volver atrás es volver a la imagen anterior, no deshacer el esquema. `downgrade` existe solo para bases de ensayo.
- `oferta` y `revision` se señalan entre sí: la relación hacia la revisión pública se agrega después de crear las dos.

### 9. Qué controla la base y qué la aplicación

La base controla claves, relaciones, unicidad y valores permitidos. Quedan para la ficha de cada módulo las reglas que dependen de varias filas o del momento: último responsable activo, mínimos por tipo de inmueble, loteos sin ciclos y transiciones de estado.

### 10. Datos sintéticos

Viven en `apps/api/datos_sinteticos/`, fuera del paquete `inmorural_api`, y se cargan con un paso manual del entorno. Los identificadores son fijos, así repetir la carga no duplica. Entra con el usuario de migraciones y fija la agencia en cada bloque.

### 11. Conexiones

La API usa dos grupos de conexiones, lectura y escritura, con espera y cola limitadas. Cada usuario tiene además un máximo en la base. Los valores se fijan en la implementación con la prueba de saturación, y el presupuesto se documenta como:

`(lectura + escritura) × réplicas en el cambio de versión + trabajador + migración + administración ≤ máximo de la base`

PgBouncer se evalúa después, solo si la medición lo pide (B98).

### 12. Persona por su identidad · aprobada el 2026-12-27

`persona_por_identidad(emisor, sujeto)` devuelve solo el identificador. La usa la API para saber quién inició sesión y plataforma para reutilizar a una persona ya registrada en un alta. Se descartó dar lectura de la tabla: permitiría recorrer a todas las personas. Quien ejecute SQL libre con esos usuarios puede comprobar si una identidad conocida está registrada.

## UI Mockups

Decision: no (no UI), 2026-12-26. Las rutas de muestra usan el 404 que ya existe.

## Risks / Trade-offs

- [C-01 sigue sin unirse] → La rama parte de `929062d`. Si C-01 cambia, se integra antes de seguir.
- [El responsable técnico corrige las decisiones 3 a 5] → Cada una es una política aislada; se confirman antes de escribirlas.
- [La seguridad por fila puede hacer lentas las consultas] → Las claves empiezan por agencia; se mide en C-18.
- [Una tabla futura sin protección] → Un control recorre la base y falla si encuentra una.
- [Un error de unicidad en `slug` revela que existe] → Solo lo ve plataforma, y el `slug` es público.
- [Nadie rota las claves todavía] → Repetir el paso `usuarios` aplica una clave nueva; el procedimiento completo es de operación.

## Migration Plan

1. Actualizar el entorno: se crean las claves nuevas, los usuarios y las tablas. El volumen de datos se conserva.
2. Comprobar que la API responde con su usuario limitado.
3. Para volver a C-01, usar sus imágenes y su Compose: las tablas nuevas no lo afectan y su clave sigue en el mismo volumen.

## Open Questions

Las decisiones 3 a 5 y 12 se aprobaron el 2026-12-27 y están en la migración `0002`. Plataforma quedó sin inicio de sesión hasta la ficha que implemente sus operaciones.

1. ¿Se validan las opciones de D02?
