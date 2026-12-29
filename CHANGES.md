# CHANGES — Secuencia de Implementación

> Índice canónico de todos los changes del proyecto **InmoRural**.
> Cada ficha agrupa trabajos del backlog de R14-S6 y **lleva varias sesiones**: quien la toma la puede dividir en pasos propios, pero nadie continúa sobre una tarea sin cerrar.
> **Leer este archivo antes de empezar un item.**

---

## Cómo usar este documento

1. Identificar el item a implementar y verificar que sus dependencias figuran completas en este roadmap.
2. Leer los docs de la knowledge-base indicados en "Leer antes".
3. Acordar el alcance y los criterios de aceptación: los de cada B están en [08 Plan y backlog](Definitiva/08-Plan-y-backlog.md).
4. Implementar, verificar los criterios acordados y registrar la evidencia.
5. Marcar el checkbox `[x]` en este archivo al completar la verificación técnica.

Reglas de este plan:

- Si el documento [Cambios sobre R14-S6](knowledge-base/11_cambios_sobre_r14s6.md) difiere de `Definitiva`, vale el de cambios.
- Las horas son las de R14-S6, **sin reestimar**: no incluyen M1, M4, M6, M8 ni M9. B75 y B76 (ZEN) quedan postergados.
- **Supuesto a confirmar:** se puede programar con datos sintéticos y opciones provisionales antes de que se firmen las decisiones D. Una ficha no se cierra con su decisión pendiente.
- Cada ficha con pantalla parte de las [maquetas de C-04](openspec/changes/archive/2026-12-27-c-04-auth-clerk-authz/mockups/index.html), que son las definitivas y mandan sobre los [estilos comunes](design-system/README.md). La maqueta de la ficha las detalla, no las rediseña.
- **El orden lo marca el valor**: cada entrega deja algo que se puede mostrar. El orden de las fichas es la prioridad sugerida y se puede cambiar.
- **Depende de** lista lo que tiene que estar terminado para empezar. Donde difiere de R14-S6, la tarea lo dice en «Respecto de S6».
- El objetivo es un software que funcione: al terminar las fichas se puede dar de alta una inmobiliaria real y trabajar con sus datos. Los datos inventados son para probar y mostrar.
- Antes de cargar datos de personas reales tienen que estar hechos los controles de seguridad y de datos personales de las fichas de cierre, incluido el segundo factor.
- Las decisiones D no bloquean la programación, pero la tarea no se cierra sin ellas.

Para que nadie se pise ni deje trabajo a medias:

- Una tarea empieza cuando las de **Depende de** están **terminadas y unidas**.
- La toma una persona y la cierra completa; no se pasa a medias a otra.
- Dentro de una tarea, web y API pueden avanzar a la vez con el contrato de [openapi.json](Definitiva/anexos/openapi.json).
- Cada tarea trabaja en su **Zona**. Si necesita tocar otra, avisa a quien la tiene antes de empezar.

Archivos que tocarían todos, y cómo se evita el choque:

| Archivo | Regla |
|---|---|
| Registro de rutas de la API y menú de la web | Cada módulo se registra solo desde su carpeta (se arma en C-01) |
| Contrato `openapi.json` | Cambia en un PR propio; el cliente se regenera, no se edita |
| Migraciones | Un archivo por cambio, rebasado sobre la última antes de unir |
| Dependencias y archivos de bloqueo | Se agregan en un PR propio |
| Estilos comunes (`design-system/`) | Solo cambian con aprobación del diseño |
| `CHANGES.md` | Cada persona toca solo su tarea |

## Revisión de PR en equipo

En modo equipo, al abrir un PR solicitá revisión al responsable de la siguiente
ficha elegible según el orden de este roadmap. Saltá fichas con cierre u omisión
confirmados. Si no hay ficha siguiente, su responsable no está confirmado,
es el autor o no está disponible, el equipo aprueba un revisor independiente
y registra su identidad en el PR.

El revisor comprueba el SHA actual y los checks requeridos. Si todo está
correcto, aprueba y fusiona el PR tras cumplir las revisiones y checks exigidos.
Si encuentra errores, solicita cambios y devuelve el PR abierto al autor.
El autor actualiza la misma rama y pide otra revisión del nuevo SHA.

---

## Etapas y pases a `main`

Cada etapa termina en algo que se puede probar. Ninguna ficha depende de otra de una etapa posterior.

| Etapa | Fichas | Qué se puede probar al cerrarla |
|---|---|---|
| 1. Base (terminada) | C-01 a C-05 | Ingresar y elegir inmobiliaria |
| 2. Primera respuesta | C-06, C-07, C-08, C-09, C-14 | Sumar usuarios, cargar una oferta, aprobarla y copiar la respuesta a una consulta |
| 3. Propiedad completa | C-10, C-11, C-12, C-13, C-15, C-20 | Ubicación, fotos, reservas, ventas, lotes y tareas que se recuperan |
| 4. Público | C-16, C-17, C-18, C-21 | Ficha pública con QR, catálogo con mapa y respaldos |
| 5. Cierre | C-19, C-22, C-23, C-24, C-25 | Canales, alertas, recuperación y versión final del piloto |

De `develop` a `main` se pasa al cerrar una etapa, por pull request, cuando:

1. Todas sus fichas están unidas a `develop` y sus cambios archivados.
2. Los controles de GitHub y `infra/pruebas/integral.sh` pasan.
3. La persona responsable del repositorio probó la aplicación.
4. Esa persona autoriza la unión.

Un arreglo urgente de algo que falla en `main` puede pasar antes, también por pull request y con su autorización.

---

## Pedido y todavía sin ficha

Se vio en las maquetas y ninguna ficha lo cubre. Falta decidir en qué etapa entra.

- Portada pública, «Nosotros», «Sumá tu inmobiliaria», menú y pie.
- Visor 3D del terreno: falta elegir el proveedor de imágenes y si el visitante ve la ubicación exacta.

---

## Árbol de dependencias

Cada ficha cuelga de su dependencia más profunda; `+` indica las demás.

```
C-01 monorepo-docker-ci
├── C-07 rn08-python
└── C-02 data-schema-rls
    └── C-03 observability-base
        ├── C-04 auth-clerk-authz  (+ C-02)
        │   ├── C-06 offer-draft
        │   │   └── C-08 review-and-approve  (+ C-05, C-07)
        │   │       ├── C-09 first-copyable-answer
        │   │       ├── C-10 location-privacy
        │   │       │   └── C-11 private-photos  (+ C-05, C-09)
        │   │       │       ├── C-13 hide-and-withdraw  (+ C-08, C-12)
        │   │       │       │   └── C-16 public-card-and-qr  (+ C-09, C-10, C-11, C-12, C-14)
        │   │       │       │       └── C-17 catalog-filters-and-map
        │   │       │       │           └── C-18 limits-and-performance
        │   │       │       │               └── C-19 response-complete  (+ C-09, C-12, C-13, C-17)
        │   │       │       │                   ├── C-22 failures-alerts-load  (+ C-03, C-18, C-20)
        │   │       │       │                   │   └── C-23 integral-recovery  (+ C-21)
        │   │       │       │                   │       └── C-25 regression-and-candidate  (+ C-11, C-14, C-15, C-24)
        │   │       │       │                   └── C-24 manual-channels-and-transition  (+ C-16, C-20, C-21)
        │   │       │       ├── C-15 land-and-lots  (+ C-10)
        │   │       │       └── C-20 task-recovery  (+ C-05)
        │   │       │           └── C-21 backup-and-restore  (+ C-02, C-11, C-12)
        │   │       └── C-12 reserve-and-close
        │   └── C-14 agencies-members-invitations
        └── C-05 job-queue  (+ C-02)
```

### Paralelismo por fase

```
GATE 0: ninguna
  → C-01 monorepo-docker-ci  [Agente A]

GATE 1: C-01 ✓
  → C-02 data-schema-rls  [Agente A]

GATE 2: C-02 ✓
  → C-03 observability-base  [Agente A]

GATE 3: C-03 ✓
  → C-04 auth-clerk-authz  [Agente A]
  → C-05 job-queue  [Agente B]

GATE 4: C-04, C-05 ✓
  → C-06 offer-draft  [Agente A]
  → C-14 agencies-members-invitations  [Agente B]
  → C-07 rn08-python  [Agente C]

GATE 5: C-06, C-07 ✓
  → C-08 review-and-approve  [Agente A]

GATE 6: C-08 ✓   ← FORK
  → C-09 first-copyable-answer  [Agente A]
  → C-10 location-privacy  [Agente B]
  → C-12 reserve-and-close  [Agente C]

GATE 7: C-09, C-10, C-12 ✓
  → C-11 private-photos  [Agente A]

GATE 8: C-11 ✓   ← FORK
  → C-13 hide-and-withdraw  [Agente A]
  → C-15 land-and-lots  [Agente B]
  → C-20 task-recovery  [Agente C]

GATE 9: C-13, C-15, C-20 ✓
  → C-16 public-card-and-qr  [Agente A]
  → C-21 backup-and-restore  [Agente B]

GATE 10: C-16, C-21 ✓
  → C-17 catalog-filters-and-map  [Agente A]

GATE 11: C-17 ✓
  → C-18 limits-and-performance  [Agente A]

GATE 12: C-18 ✓
  → C-19 response-complete  [Agente A]

GATE 13: C-19 ✓
  → C-22 failures-alerts-load  [Agente A]
  → C-24 manual-channels-and-transition  [Agente B]

GATE 14: C-22, C-24 ✓
  → C-23 integral-recovery  [Agente A]

GATE 15: C-23 ✓
  → C-25 regression-and-candidate  [Agente A]

```

### Qué se puede hacer a la vez

Cada fila arranca cuando están terminadas las tareas que necesita. Las tareas de una fila no comparten carpetas.

| Momento | Al mismo tiempo |
|---|---|
| 1 | C-01 monorepo-docker-ci |
| 2 | C-02 data-schema-rls |
| 3 | C-03 observability-base |
| 4 | C-04 auth-clerk-authz, C-05 job-queue |
| 5 | C-06 offer-draft, C-07 rn08-python, C-14 agencies-members-invitations |
| 6 | C-08 review-and-approve |
| 7 | C-09 first-copyable-answer, C-10 location-privacy, C-12 reserve-and-close |
| 8 | C-11 private-photos |
| 9 | C-13 hide-and-withdraw, C-15 land-and-lots, C-20 task-recovery |
| 10 | C-16 public-card-and-qr, C-21 backup-and-restore |
| 11 | C-17 catalog-filters-and-map |
| 12 | C-18 limits-and-performance |
| 13 | C-19 response-complete |
| 14 | C-22 failures-alerts-load, C-24 manual-channels-and-transition |
| 15 | C-23 integral-recovery |
| 16 | C-25 regression-and-candidate |

### Camino crítico (16 changes — mínimo irreducible)

```
C-01 → C-02 → C-03 → C-04 → C-06 → C-08 → C-09 → C-11 → C-13 → C-16 → C-17 → C-18 → C-19 → C-22 → C-23 → C-25
```

Hasta la primera respuesta copiable: `C-01 → C-02 → C-03 → C-04 → C-06 → C-08 → C-09`.

### Plan óptimo con 3 agentes

Orden sugerido según la prioridad; no refleja duraciones.

| Paso | Agente A | Agente B | Agente C |
|---|---|---|---|
| 1 | C-01 | — | — |
| 2 | C-02 | — | — |
| 3 | C-03 | — | — |
| 4 | C-04 | C-05 | — |
| 5 | C-06 | C-14 | C-07 |
| 6 | C-08 | — | — |
| 7 | C-09 | C-10 | C-12 |
| 8 | C-11 | — | — |
| 9 | C-13 | C-15 | C-20 |
| 10 | C-16 | C-21 | — |
| 11 | C-17 | — | — |
| 12 | C-18 | — | — |
| 13 | C-19 | — | — |
| 14 | C-22 | C-24 | — |
| 15 | C-23 | — | — |
| 16 | C-25 | — | — |

---

## FASE 0 — Base

### [C-01] `monorepo-docker-ci`
- **Estado**: `[x]` hecha
- **Resultado**: El proyecto arranca limpio y la integración corre en verde
- **Zona**: infra/, .github/, packages/
- **Scope**:
  - Registro automático de rutas y menú por módulo, para no tocar un archivo común
  - Monorepo `apps/web`, `apps/api`, `apps/worker` con Docker Compose y NGINX
  - API versionada en FastAPI; web Next.js sin acceso a la base; cliente generado desde OpenAPI
  - Integración continua con Ruff, tipos y pruebas
  - M8: secretos fuera del repositorio y de las imágenes (S06); HTTPS, HSTS, CORS y CSP (S03)
  - Tests: arranque limpio, contrato y reversión
  - Backlog S6: B10, B11 (53 h sin reestimar)
  - Respecto de S6: B09 aceptaba la contención de la aplicación anterior; al construir de nuevo (M5) no condiciona el arranque
- **Depende de**: ninguna
- **Entrega a otros**: Estructura de carpetas, Docker, pruebas y cliente generado desde OpenAPI. Frena a: C-02
- **Governance**: MEDIO
- **Leer antes**:
  - `knowledge-base/08_arquitectura_propuesta.md`
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/15_desarrollo_y_pruebas.md`
  - `knowledge-base/02_descripcion_general.md`

### [C-02] `data-schema-rls`
- **Estado**: `[x]` hecha
- **Resultado**: Dos agencias aisladas en la base
- **Zona**: apps/api/db/
- **Scope**:
  - Migración 001 con Alembic: agencias, miembros, inmuebles, ofertas, revisiones, comandos y actividad
  - M8: usuario de base limitado y seguridad por fila desde la primera migración (S04)
  - Datos sintéticos de dos agencias, aislados de datos reales
  - Tests: aislamiento entre agencias y misma referencia en A y B
  - Entrega reversible de la base y límites de conexiones
  - Backlog S6: B12, B02, B83, B84 (89 h sin reestimar)
- **Depende de**: C-01
- **Entrega a otros**: Tablas base, contexto de agencia y datos sintéticos. Frena a: C-03, C-04, C-05, C-21
- **Governance**: CRITICO
- **Leer antes**:
  - `knowledge-base/04_modelo_de_datos.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
  - `knowledge-base/05_reglas_de_negocio.md`

### [C-03] `observability-base`
- **Estado**: `[x]` hecha
- **Resultado**: Trazas y logs llegan sin datos personales
- **Zona**: apps/api/telemetria/, infra/telemetria/
- **Scope**:
  - M9: módulo común de telemetría; structlog y pino
  - Envío real de logs a Loki y trazas sin datos personales
  - Tests: exportador caído sin frenar operaciones
  - Backlog S6: B85 (27 h sin reestimar)
- **Depende de**: C-02
- **Entrega a otros**: Módulo común de telemetría. Frena a: C-04, C-05, C-22
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/08_arquitectura_propuesta.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`

### [C-04] `auth-clerk-authz`
- **Estado**: `[x]` hecha
- **Resultado**: Cada petición privada se autoriza por agencia
- **Zona**: apps/api/auth/, apps/web/auth/
- **Scope**:
  - Ingreso con Clerk y segundo factor para P y R (S01)
  - Autorización por agencia y por acción en la API; la baja local deniega la siguiente petición
  - Alta mínima por semilla de dos agencias y sus perfiles
  - Tests: matriz de permisos y aislamiento continuo
  - Acordar roles y casos de referencia
  - Operaciones de la API: E01_01
  - Backlog S6: B15, B16, B17, B13 (79 h sin reestimar)
  - Respecto de S6: B15 pide agencias creadas (B14): se cumple con la semilla de dos agencias
- **Entregado (2026-12-27)**, detalle en [el traspaso](knowledge-base/entrega/C-04.md):
  - Pantallas propias de ingreso, recuperación de contraseña, elección de inmobiliaria y «sin acceso»
  - Sesión validada en la API, permisos por agencia y operación y `GET /api/v1/me`
  - Claves de Clerk en volúmenes de Docker y comando para vincular un usuario de prueba
  - M13 y M16: perfiles encargado, vendedor y colaborador (asistente)
  - M14: la cuenta de administración se crea sola al arrancar
- **Quedó afuera o abierto**:
  - Segundo factor: preparado y apagado por decisión; se activa antes de cargar datos de personas reales
  - `/panel/<inmobiliaria>` solo muestra el nombre hasta que lleguen sus pantallas (C-06)
  - Sin probar el ingreso real por `https://inmorural.localhost:8443`
- **Depende de**: C-02, C-03
- **Entrega a otros**: Usuario, agencia y permiso disponibles para cualquier endpoint. Frena a: C-06, C-14
- **Governance**: CRITICO
- **Leer antes**:
  - `knowledge-base/03_actores_y_roles.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
  - `knowledge-base/05_reglas_de_negocio.md`

### [C-05] `job-queue`
- **Estado**: `[x]` hecha
- **Resultado**: Un trabajo se toma una sola vez
- **Zona**: apps/api/trabajos/, apps/worker/cola/
- **Scope**:
  - Cola en PostgreSQL con reclamo atómico; trabajador Python
  - Tests: doble reclamo, reintento y corte
  - Backlog S6: B87 (30 h sin reestimar)
- **Depende de**: C-02, C-03
- **Entrega a otros**: Cola y trabajador para cualquier tarea en segundo plano. Frena a: C-08, C-11, C-20
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/04_modelo_de_datos.md`
  - `knowledge-base/08_arquitectura_propuesta.md`
  - `knowledge-base/13_infraestructura_y_operacion.md`


## FASE 1 — Entrega 1 — Cargar, aprobar y copiar

### [C-06] `offer-draft`
- **Estado**: `[x]` terminada
- **Responsable**: m1
- **Resultado**: Se carga un borrador y se edita sin pisar cambios
- **Zona**: apps/api/ofertas/, apps/web/cartera/
- **Scope**:
  - `POST inmuebles` y `POST ofertas`; borrador editable con versión (409 ante edición simultánea)
  - Precios y medidas normalizados; total y por hectárea separados; importes argentinos sin ambigüedad
  - Pantallas: cartera y editor de borrador según el diseño aprobado
  - Tests: PR de precio, medidas y concurrencia
  - Claves de comando para no repetir efectos y conciliar un resultado incierto
  - Búsqueda y lectura de inmuebles y ofertas internas
  - Operaciones de la API: ET_01, E02_01, E02_02, E02_03, E02_04, E02_05, E02_06, E02_08, E02_09
  - Backlog S6: B18, B20, B21, B03, B05 (111 h sin reestimar)
  - Pendiente: D01
  - D04 aprobada el 2026-12-28 (M17 y M18)
  - La cartera reemplaza la pantalla provisoria de `/panel/<inmobiliaria>`
  - Se difunden campos, lotes y casas (M10, revisado el 2026-12-28)
  - Casas: superficie cubierta, y terreno aparte y opcional; precio total o «a consultar», nunca por hectárea
- **Depende de**: C-04
- **Entrega a otros**: Modelo de oferta y revisión con su versión. Frena a: C-08
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/06_funcionalidades.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/04_modelo_de_datos.md`
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`

### [C-07] `rn08-python`
- **Estado**: `[x]` hecha
- **Responsable**: m3
- **Resultado**: Los 18 casos dan lo mismo que ZEN
- **Zona**: apps/api/reglas/
- **Scope**:
  - M6: función RN08 en Python con el mismo contrato; faltantes por tipo
  - Error o respuesta incoherente: 503 solo en la acción dependiente
  - ZEN (B75 y B76) queda fuera del piloto
  - Tests: los 18 casos y falla forzada
  - Backlog S6: B77, B78 (38 h sin reestimar)
  - D04-01, el mínimo de casa de D04-02 y D04-03: aprobadas el 2026-12-28 (M17)
  - Respecto de S6: B77 pide la fracción (B24): la función la recibe como dato de entrada; C-15 la conecta
- **Depende de**: C-01
- **Cambio del 2026-12-28**: ya no depende de C-06; la función recibe las medidas como dato de entrada y C-08 la conecta
- **Entrega a otros**: Función que devuelve decisión y faltantes. Frena a: C-08
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/11_cambios_sobre_r14s6.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/09_decisiones_y_supuestos.md`

### [C-08] `review-and-approve`
- **Estado**: `[x]` hecha
- **Responsable**: m4
- **Resultado**: R aprueba una revisión y queda publicada
- **Zona**: apps/api/revision/, apps/web/revision/
- **Scope**:
  - Vista previa con faltantes; envío a revisión; aprueba solo R
  - Editar no cambia lo publicado; permiso de difusión confirmado
  - Pantallas: por aprobar y revisión
  - Tests: versión invalidada por cambio posterior
  - Operaciones de la API: E02_10, E02_11, E02_12, E02_14
  - Backlog S6: B28, B29 (56 h sin reestimar)
  - D05 aprobada el 2026-12-28 (M20)
  - D04 aprobada el 2026-12-28 (M17 y M18)
  - Respecto de S6: De B28, la ubicación, la fracción y las fotos en la vista previa pasan a C-10, C-15 y C-11
  - Respecto de S6: B29 pide las referencias decididas (B01): se construye con datos sintéticos; las reales las define el equipo después
- **Depende de**: C-05, C-06, C-07
- **Entrega a otros**: Revisión vigente y publicada que se puede consultar. Frena a: C-09, C-10, C-12, C-13
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/03_actores_y_roles.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`

### [C-09] `first-copyable-answer`
- **Estado**: `[ ]` pendiente
- **Responsable**: m5
- **Resultado**: Se copia una respuesta vigente con su enlace
- **Zona**: apps/api/inmorural_api/publico/, apps/api/inmorural_api/respuesta/, apps/web/publico/, apps/web/respuesta/
- **Scope**:
  - Respuesta mínima con E04_02, E04_04 y E04_06: ficha por referencia, texto y enlace
  - Revalidar vigencia antes de copiar; sin destinatario ni canal
  - Sirve para mostrar el recorrido y empezar a medir (M2)
  - Es una respuesta mínima completa; los criterios de B37 y B38 se verifican en C-19
  - Tests: oferta cambiada entre preparar y copiar
  - Operaciones de la API: E04_02, E04_04, E04_05, E04_06
  - Backlog S6: sin ítem propio; horas sin estimar
  - Pendiente: M4 no incluido; solo datos sintéticos
- **Depende de**: C-08
- **Entrega a otros**: Ficha mínima por referencia y preparación de respuesta. Frena a: C-11, C-16, C-19
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/11_cambios_sobre_r14s6.md`
  - `knowledge-base/06_funcionalidades.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`


## FASE 2 — Entrega 2 — Ubicación, fotos y bajas seguras

### [C-10] `location-privacy`
- **Estado**: `[ ]` construida y verificada; falta unir el PR 31
- **Responsable**: m3
- **Resultado**: El punto privado no sale en ninguna respuesta pública
- **Zona**: apps/api/inmorural_api/ubicacion/, apps/web/ubicacion/, apps/api/inmorural_api/revision/, apps/web/revision/. También tocó db/, ofertas/, cartera/ y la política de contenido de la web; ver [entrega](knowledge-base/entrega/C-10.md)
- **Scope**:
  - Punto privado, zona pública, entrada y contorno independientes (PostGIS 4326)
  - Pantalla de ubicación
  - Tests: el punto privado no sale en ninguna respuesta pública
  - Sumar la ubicación a la vista previa de revisión
  - Operaciones de la API: E03_01, E03_02
  - Backlog S6: B22, B23, B08 (63 h sin reestimar)
  - D04 aprobada el 2026-12-28 (M17 y M18)
- **Depende de**: C-08
- **Entrega a otros**: Zona, entrada y contorno públicos. Frena a: C-11, C-15, C-16
- **Governance**: CRITICO
- **Leer antes**:
  - `knowledge-base/04_modelo_de_datos.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`

### [C-11] `private-photos`
- **Estado**: `[ ]` pendiente
- **Responsable**: m5
- **Resultado**: Las fotos autorizadas se ven y las revocadas no
- **Zona**: apps/api/fotos/, apps/worker/fotos/, apps/web/fotos/, apps/web/publico/, apps/api/revision/, apps/web/revision/
- **Scope**:
  - Almacén privado compatible con S3; originales nunca servidos
  - Derivados en segundo plano, portada, autorización y revocación
  - Pantalla de fotos
  - Tests: revocación corta la descarga
  - Sumar las fotos a la vista previa de revisión
  - Operaciones de la API: E07_01, E07_02, E07_03, E07_04, E07_05, E04_03
  - Backlog S6: B86, B88, B26, B27 (106 h sin reestimar)
  - Pendiente: proveedor de almacenamiento
  - D04 aprobada el 2026-12-28 (M17 y M18)
- **Depende de**: C-05, C-09, C-10
- **Entrega a otros**: Fotos derivadas y su permiso. Frena a: C-13, C-15, C-16, C-20, C-21, C-25
- **Governance**: CRITICO
- **Leer antes**:
  - `knowledge-base/04_modelo_de_datos.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`

### [C-12] `reserve-and-close`
- **Estado**: `[ ]` construida y verificada; falta unir el PR 29
- **Responsable**: m7
- **Resultado**: Una oferta reservada o cerrada deja de ofrecerse
- **Zona**: apps/api/disponibilidad/, apps/web/disponibilidad/
- **Scope**:
  - Reservar, liberar con motivo, cerrar y reofertar con referencia nueva
  - Cierre compatible con la operación; importes privados
  - Tests: una sola reserva activa; oferta cerrada no se ofrece
  - Operaciones de la API: E05_01, E05_02, E05_03, E05_04, E05_05, E05_06, E05_07, E05_08
  - Backlog S6: B30, B31, B04 (76 h sin reestimar)
  - D05 aprobada el 2026-12-28 (M20)
- **Depende de**: C-08
- **Entrega a otros**: Estado de disponibilidad. Frena a: C-13, C-16, C-19, C-21
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/04_modelo_de_datos.md`

### [C-13] `hide-and-withdraw`
- **Estado**: `[ ]` pendiente
- **Responsable**: m7
- **Resultado**: Lo oculto o retirado no se ve
- **Zona**: apps/api/visibilidad/, apps/web/visibilidad/
- **Scope**:
  - Ocultar, mostrar, proteger y retirar sin depender de RN08
  - Barrera de difusión; una oferta cerrada no se vuelve a ofrecer
  - Tests: retirada 410, oculta 404, fotos retiradas
  - Operaciones de la API: E02_13
  - Backlog S6: B32, B06, B07 (45 h sin reestimar)
  - Pendiente: D05
  - Respecto de S6: B06 pide las referencias decididas (B01): se construye con datos sintéticos; las reales las define el equipo después
- **Depende de**: C-08, C-11, C-12
- **Entrega a otros**: Estado de visibilidad y barrera de difusión. Frena a: C-16, C-19
- **Governance**: CRITICO
- **Leer antes**:
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
  - `knowledge-base/07_flujos_principales.md`


## FASE 3 — Entrega 3 — Agencias, equipo y lotes

### [C-14] `agencies-members-invitations`
- **Estado**: `[x]` terminada
- **Responsable**: m2
- **Resultado**: Una persona dada de alta entra con su perfil
- **Zona**: apps/api/agencias/, apps/web/agencias/
- **Scope**:
  - Alta asistida y suspensión de agencia; identidad de la agencia
  - Solicitud de alta, equipo y contraseña temporal (M11 y M12)
  - Pantallas: solicitud, inmobiliarias, datos de la inmobiliaria, equipo y primer ingreso
  - Tests: último encargado, suspensión y contraseña temporal
  - Operaciones de la API: E01_02 a E01_05 y E01_11 a E01_21
  - Backlog S6: B14 (20 h sin reestimar)
- **Cambios aprobados el 2026-12-27** (mandan sobre el Scope; ver [11](knowledge-base/11_cambios_sobre_r14s6.md)):
  - M12: la inmobiliaria envía una solicitud de alta sin elegir contraseña; la plataforma la aprueba o la rechaza con motivo. Estados: pendiente, habilitada, suspendida y rechazada. Necesita migración
  - M13, M14 y M16 ya están hechos: perfiles encargado, vendedor y colaborador, y cuenta de administración creada al arrancar
  - M11: los usuarios entran con una contraseña temporal que cambian en el primer ingreso. No hay invitación por correo
  - Provincia y localidad se eligen de listas del conjunto de datos de Argentina (Georef)
- **Depende de**: C-04
- **Entrega a otros**: Alta real de agencias y miembros (reemplaza la semilla). Frena a: C-16, C-25
- **Governance**: CRITICO
- **Leer antes**:
  - `knowledge-base/03_actores_y_roles.md`
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`

### [C-15] `land-and-lots`
- **Estado**: `[ ]` pendiente
- **Responsable**: m4
- **Resultado**: No se publica sin confirmar la fracción
- **Zona**: apps/api/lotes/, apps/web/lotes/, apps/api/revision/, apps/web/revision/
- **Scope**:
  - Contorno de la fracción ofrecida y revisión del terreno
  - Lote individual sin stock global del loteo
  - Tests: publicación bloqueada sin fracción confirmada
  - Sumar la fracción a la vista previa y conectar la confirmación con la regla de faltantes
  - Operaciones de la API: E03_03
  - Backlog S6: B24, B25 (41 h sin reestimar)
  - D04 aprobada el 2026-12-28 (M17 y M18)
- **Depende de**: C-10, C-11
- **Entrega a otros**: Contorno y lote individual. Frena a: C-25
- **Governance**: MEDIO
- **Leer antes**:
  - `knowledge-base/04_modelo_de_datos.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/06_funcionalidades.md`


## FASE 4 — Entrega 4 — Lo que ve el visitante

### [C-16] `public-card-and-qr`
- **Estado**: `[ ]` pendiente
- **Responsable**: m2
- **Resultado**: La ficha y el QR muestran solo lo vigente
- **Zona**: apps/api/publico/, apps/web/publico/
- **Scope**:
  - Ficha pública con marca de la agencia, QR e impresión
  - `noindex` en el piloto
  - Tests: visibilidad por estado y QR tras baja
  - Fotos autorizadas en la ficha pública y en el QR
  - Backlog S6: B33, B36 (39 h sin reestimar)
  - Pendiente: D05
- **Depende de**: C-09, C-10, C-11, C-12, C-13, C-14
- **Entrega a otros**: Ficha pública definitiva. Frena a: C-17, C-24
- **Governance**: MEDIO
- **Leer antes**:
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`
  - `knowledge-base/05_reglas_de_negocio.md`

### [C-17] `catalog-filters-and-map`
- **Estado**: `[ ]` pendiente
- **Responsable**: m3
- **Resultado**: El visitante filtra y ve lista y mapa
- **Zona**: apps/api/catalogo/, apps/web/catalogo/
- **Scope**:
  - `GET /publico/{slug}/ofertas` con tipo, operación, zona, superficie, presupuesto y moneda
  - Lista y mapa (MapLibre con Argenmap); filtros como en la maqueta aprobada
  - Tests: «más de 50 ha» y monedas incompatibles
  - Operaciones de la API: E04_01
  - Backlog S6: B34, B35 (48 h sin reestimar)
- **Depende de**: C-16
- **Entrega a otros**: Búsqueda pública. Frena a: C-18, C-19
- **Governance**: MEDIO
- **Leer antes**:
  - `knowledge-base/06_funcionalidades.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`
  - `knowledge-base/02_descripcion_general.md`
  - `knowledge-base/05_reglas_de_negocio.md`

### [C-18] `limits-and-performance`
- **Estado**: `[ ]` pendiente
- **Responsable**: m6
- **Resultado**: Se cumplen los objetivos de carga
- **Zona**: apps/api/catalogo/, apps/api/limites/
- **Scope**:
  - Índices, paginado por cursor y costo espacial
  - Cupos por agencia y ruta; capacidad separada para bajas
  - Tests: objetivos provisorios de carga
  - Backlog S6: B89, B90, B91 (80 h sin reestimar)
- **Depende de**: C-17
- **Entrega a otros**: Cupos e índices. Frena a: C-19, C-22
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/04_modelo_de_datos.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`

### [C-19] `response-complete`
- **Estado**: `[ ]` pendiente
- **Responsable**: m1
- **Resultado**: Un cambio desde otro teléfono bloquea la copia
- **Zona**: apps/api/respuesta/, apps/web/respuesta/
- **Scope**:
  - Respuesta completa E04_04 a E04_06 con revalidación entre dos dispositivos
  - M4: compartir desde el teléfono sin destinatario
  - Tests: reserva, retiro o precio cambiado bloquean la copia
  - Backlog S6: B37, B38 (52 h sin reestimar)
  - Pendiente: D05
- **Depende de**: C-09, C-12, C-13, C-17, C-18
- **Entrega a otros**: Respuesta completa y compartir. Frena a: C-22, C-24
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/11_cambios_sobre_r14s6.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`


## FASE 5 — Entrega 5 — Operación y recuperación

### [C-20] `task-recovery`
- **Estado**: `[ ]` pendiente
- **Responsable**: m6
- **Resultado**: Un corte no repite efectos
- **Zona**: apps/worker/recuperacion/
- **Scope**:
  - Recuperar tareas sin repetir efectos y revalidar trabajos pendientes
  - Tests: corte del trabajador y del almacén
  - Modo sombra antes de activar la revalidación
  - Backlog S6: B48, B81, B82 (49 h sin reestimar)
- **Depende de**: C-05, C-11
- **Entrega a otros**: Reintento y revalidación de trabajos. Frena a: C-21, C-22, C-24
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/15_desarrollo_y_pruebas.md`
  - `knowledge-base/04_modelo_de_datos.md`

### [C-21] `backup-and-restore`
- **Estado**: `[ ]` pendiente
- **Responsable**: m4
- **Resultado**: Una copia se restaura aislada y se mide
- **Zona**: infra/respaldos/
- **Scope**:
  - Archivado continuo cifrado fuera del servidor y restauración aislada (S09)
  - Tests: pérdida y tiempo medidos contra los límites
  - Backlog S6: B54 (29 h sin reestimar)
  - Pendiente: D08; herramienta de respaldo
- **Depende de**: C-02, C-11, C-12, C-20
- **Entrega a otros**: Procedimiento de respaldo y restauración. Frena a: C-23, C-24
- **Governance**: CRITICO
- **Leer antes**:
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`

### [C-22] `failures-alerts-load`
- **Estado**: `[ ]` pendiente
- **Responsable**: m5
- **Resultado**: Las fallas avisan y se pasa a manual a tiempo
- **Zona**: infra/alertas/, pruebas/carga/
- **Scope**:
  - Fallas parciales, paneles y alertas sobre métricas que existen
  - Saturación y recuperación de colas con la ficha de carga D02
  - Tests: paso a manual cronometrado
  - Backlog S6: B55, B92, B93 (83 h sin reestimar)
  - Pendiente: D08
- **Depende de**: C-03, C-18, C-19, C-20
- **Entrega a otros**: Paneles, alertas y resultados de carga. Frena a: C-23
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`

### [C-23] `integral-recovery`
- **Estado**: `[ ]` pendiente
- **Responsable**: m2
- **Resultado**: Se recupera todo junto sin republicar lo revocado
- **Zona**: pruebas/recuperacion/
- **Scope**:
  - Recuperar base, fotos, permisos y cola juntos
  - Conciliar bajas y revocaciones antes de reabrir
  - Backlog S6: B94 (28 h sin reestimar)
  - Pendiente: D08
- **Depende de**: C-21, C-22
- **Entrega a otros**: Evidencia de recuperación. Frena a: C-25
- **Governance**: CRITICO
- **Leer antes**:
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
  - `knowledge-base/15_desarrollo_y_pruebas.md`


## FASE 6 — Entrega 6 — Transición

### [C-24] `manual-channels-and-transition`
- **Estado**: `[ ]` pendiente
- **Responsable**: m6
- **Resultado**: Las bajas se hacen en dos canales y se puede volver atrás
- **Zona**: apps/api/canales/, apps/web/canales/, docs/operacion/
- **Scope**:
  - No todo es código: demostrar el circuito sobre las once referencias
  - Pantalla de canales: dos canales de ensayo con titular y suplente
  - Guía manual, planilla de control y vuelta atrás
  - Backlog S6: B39, B60a, B56, B60b (69 h sin reestimar)
  - Pendiente: D01, D07
- **Depende de**: C-16, C-19, C-20, C-21
- **Entrega a otros**: Guía manual y planilla de control. Frena a: C-25
- **Governance**: MEDIO
- **Leer antes**:
  - `knowledge-base/06_funcionalidades.md`
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`

### [C-25] `regression-and-candidate`
- **Estado**: `[ ]` pendiente
- **Responsable**: m1
- **Resultado**: Una versión aceptada con toda su evidencia
- **Zona**: pruebas/regresion/
- **Scope**:
  - 43 casos, ocho críticos, 176 casos de contrato y 18 de RN08 sobre una misma versión
  - Sumar pruebas de seguridad por fila, compartir y recuperación
  - Aceptación de la candidata
  - Backlog S6: B09, B57, B59 (78 h sin reestimar)
  - Pendiente: D08, D12
- **Depende de**: C-11, C-14, C-15, C-23, C-24
- **Entrega a otros**: Candidata del piloto. Frena a: nadie
- **Governance**: CRITICO
- **Leer antes**:
  - `knowledge-base/15_desarrollo_y_pruebas.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/11_cambios_sobre_r14s6.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
