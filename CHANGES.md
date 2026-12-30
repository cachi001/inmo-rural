# CHANGES — Secuencia de Implementación

> Índice canónico de todos los changes del proyecto **InmoRural**.
> Cada ficha agrupa trabajos del backlog de R14-S6 y **lleva varias sesiones**: quien la toma la puede dividir en pasos propios, pero nadie continúa sobre una tarea sin terminar.
> **Leer este archivo antes de empezar un item.**

El 2026-12-29 se reorganizó lo pendiente para que el equipo trabaje en paralelo ([decisión](knowledge-base/09_decisiones_y_supuestos.md)): 20 entregas, 722 h sin reestimar, y seis pueden empezar el primer día. La cadena más larga es de 205 h; sirve para comparar, no para prometer fechas. El cálculo supone una entrega a la vez por persona, sin revisiones ni imprevistos, y unas 8 h de prueba compartida en C-25, sin medir.

## Comprobaciones que pasan a otra entrega

Una tarea no espera a otra solo para comprobar un caso: ese caso pasa a una entrega que sí espera a las dos.

| Entrega | Ya no espera a | Por qué se puede | Dónde se comprueba |
|---|---|---|---|
| C-13 (B32) | Descarga de fotos (B27) | Todavía no hay fotos publicadas | C-11b |
| C-16 (B33) | Ocultar y retirar (C-13) | Disponible, reservada y cerrada ya existen | C-18a |
| C-17 (B34) | C-13 | Filtros y mapa no dependen de las bajas, que C-13 aplica en la consulta pública | C-18b |
| C-19a (B37) | Catálogo (B34) | Usa la ficha, no la búsqueda | C-24a |
| C-19b (B38) | Cupos (B91) | Comprobar la vigencia no depende de los límites | C-22b |
| C-22a (B92) | Recuperar trabajos (C-20) | La cola y los registros ya existen | C-20 y C-22b |
| C-22a (B92) | Fallas parciales (B55) | Se arman sobre lo que ya se mide | C-22b |
| C-22c (B93) | Fallas parciales (B55) | La carga se prueba sobre la cola y los cupos | C-23 |

Además, C-15 deja de esperar a las fotos: este archivo lo pedía antes, pero el plan de R14-S6 no.

**Riesgo:** un error que aparezca al comprobar se corrige más tarde, y puede tocarlo alguien que no escribió el código.

---

## Cómo usar este documento

1. Identificar la entrega y verificar que sus dependencias figuran completas.
2. Leer los docs indicados en «Leer antes».
3. Acordar el alcance y los criterios de aceptación: los de cada B están en [08 Plan y backlog](Definitiva/08-Plan-y-backlog.md).
4. Implementar, verificar los criterios acordados y registrar la evidencia.
5. Marcar el checkbox `[x]` al completar la verificación técnica.

Reglas que siguen igual:

- Si [Cambios sobre R14-S6](knowledge-base/11_cambios_sobre_r14s6.md) difiere de `Definitiva`, vale el de cambios.
- Las horas no incluyen M1, M4, M6, M8 ni M9. B75 y B76 (ZEN) quedan postergados.
- **Supuesto a confirmar:** se puede programar con datos sintéticos y opciones provisionales antes de que se firmen las decisiones D.
- Cada ficha con pantalla parte de las [maquetas de C-04](openspec/changes/archive/2026-12-27-c-04-auth-clerk-authz/mockups/index.html), que son las definitivas y mandan sobre los [estilos comunes](design-system/README.md).
- **El orden lo marca el valor**: cada entrega deja algo que se puede mostrar.
- El objetivo es un software que funcione: al terminar se puede dar de alta una inmobiliaria real. Los datos inventados son para probar y mostrar.
- Antes de cargar datos de personas reales tienen que estar hechos los controles de seguridad y de datos personales de las fichas de cierre, incluido el segundo factor.

Reglas de trabajo en equipo:

- **Una entrega se empieza solo cuando todo lo de «Depende de» está terminado y unido a `develop`.** No hay arranques provisorios.
- **Unida** (código en `develop`, pruebas en verde y revisión hecha) destraba a las que siguen. **Cerrada** exige además sus comprobaciones y decisiones. A `main` solo pasa lo cerrado.
- **Un responsable por entrega**, que la termina completa, y **una sola entrega en construcción por persona**.
- **Contrato primero:** el cambio de `openapi.json` se une en un PR propio; después web y API avanzan a la vez.
- **PR de 1 a 3 días.** No hay revisor fijo: antes de empezar algo nuevo, cada uno mira si hay un PR esperando y lo toma.
- **Toda decisión pendiente tiene responsable y fecha.** Mientras tanto se programa con la opción provisional.
- **El consumo de tokens se registra**; si falta, queda pendiente de recuperar y no frena.

Archivos que tocarían todos:

| Archivo | Regla |
|---|---|
| Registro de rutas de la API y menú de la web | Cada módulo se registra solo desde su carpeta |
| Contrato `openapi.json` | Cambia en un PR propio; el cliente se regenera, no se edita |
| Migraciones | Un archivo por cambio, rebasado sobre la última antes de unir |
| Dependencias y archivos de bloqueo | Se agregan en un PR propio |
| Estilos comunes (`design-system/`) | Solo cambian con aprobación del diseño |
| `CHANGES.md` | Cada persona toca solo su tarea |

Cruces previstos entre entregas que van a la vez:

| Entregas | Archivo o carpeta | Acuerdo |
|---|---|---|
| C-13 y C-17 | Regla de visibilidad | Se acuerda antes: el catálogo usa la misma que la ficha, para no mostrar ofertas retiradas |
| C-13 y C-16 | `publico/` | C-13 cambia las reglas de la API y C-16 la pantalla; el segundo en unir se rebasa |
| C-13 y C-15 | `revision/faltantes.py` | El segundo en unir se rebasa |
| C-11a, C-13 y C-15 | Migraciones | Una por vez; la siguiente renumera |
| C-11b y C-18b | Consulta del catálogo | Acordar el contrato antes: C-11b suma la portada y C-18b cambia índices y paginado |
| C-11b y C-18a | `apps/api/pruebas/acceso/` | C-11b se unió primero; C-18a suma ahí también las pruebas con fotos |

---

## Personas y perfiles

| Id | Persona | Perfil | Entregas, en orden | Horas como responsable |
|---|---|---|---|---|
| m1 | Emiliano | Arquitectura | C-19a, C-19b, C-22b, C-25 | 159 |
| m2 | Gianfranco | Front-end 1 | C-16, C-24a, C-23 | 99 |
| m3 | Matías | Base de datos | C-17, C-18a, C-18c | 96 |
| m4 | Juan Cruz | Back-end 2 | C-15, C-21, C-24b | 82 |
| m5 | Juani | Front-end 2 | C-11a, C-11b | 106 |
| m6 | Nesheen | DevOps | C-22a, C-20 | 73 |
| m7 | Giuliano | Back-end 1 | C-13, C-18b, C-22c | 107 |

Las 78 h de C-25 figuran en quien la cierra, aunque las pruebas se reparten.

El perfil dice **qué cuida cada persona en todo el proyecto**, además de sus entregas. No limita lo que programa: cada responsable hace su entrega completa, con base, API y pantalla si las tiene.

| Perfil | Persona | Qué cuida | Se le avisa cuando se va a |
|---|---|---|---|
| Arquitectura | Emiliano | `openapi.json`, las dependencias, las decisiones técnicas y el cierre | cambiar el contrato o una dependencia |
| Back-end 1 | Giuliano | La API: permisos, visibilidad, consultas y rendimiento | cambiar un permiso o una consulta |
| Back-end 2 | Juan Cruz | La lógica de revisión, disponibilidad y la transición | cambiar estados de una oferta |
| Front-end 1 | Gianfranco | La parte pública: ficha, QR y circuito comercial, y las maquetas | cambiar una pantalla pública |
| Front-end 2 | Juani | Las pantallas y las fotos | cambiar una pantalla o las fotos |
| Base de datos | Matías | Toda migración y el aislamiento entre inmobiliarias | agregar una migración |
| DevOps | Nesheen | Docker, integración, alertas, respaldos y tareas en segundo plano | tocar `infra/` |

El reparto sale de las entregas asignadas y de las fichas ya hechas, **no de la especialidad de cada persona**, que no está registrada. Hay que confirmarlo con cada una.

## Revisión de PR en equipo

No hay revisor fijo. El autor avisa en el grupo al abrir el PR; lo toma el primer compañero libre, nunca su autor, y lo anota. Comprueba el SHA actual y los checks requeridos; si todo está correcto, aprueba y fusiona, y si encuentra errores, **los corrige quien revisa**, en la misma rama, y con las pruebas en verde fusiona. Los perfiles opinan, pero **no frenan una unión**.

---

## Etapas y pases a `main`

Cada etapa termina en algo que se puede probar. Ninguna entrega depende de otra de una etapa posterior. Una entrega puede empezar antes de que cierre la etapa anterior.

| Etapa | Fichas | Qué se puede probar al cerrarla |
|---|---|---|
| 1. Base (terminada) | C-01, C-02, C-03, C-04, C-05 | Ingresar y elegir inmobiliaria |
| 2. Primera respuesta (terminada) | C-06, C-07, C-08, C-09, C-14 | Sumar usuarios, cargar una oferta, aprobarla y copiar la respuesta |
| 3. Lo que ve el visitante (terminada) | C-10 ✓, C-12 ✓, C-13 ✓, C-15 ✓, C-11a ✓, C-16 ✓, C-17 ✓ | Ficha pública con QR, catálogo con mapa, lotes y bajas; las fotos ya se guardan y procesan |
| 4. Fotos, respuesta y límites | C-19a ✓, C-11b ✓, C-20 ✓, C-18a ✓, C-18b ✓, C-19b ✓, C-18c ✓ | Fotos publicadas, respuesta completa entre dos teléfonos, objetivos de carga, portada y visor 3D |
| 5. Operación | C-22a ✓, C-21 ✓, C-24a ✓, C-22b ✓, C-22c ✓ | Respaldos, alertas, fallas ensayadas y circuito comercial completo |
| 6. Cierre | C-24b ✓, C-23 ✓, C-25 | Recuperación total, transición y versión final del piloto |

De `develop` a `main` se pasa al cerrar una etapa, por pull request, cuando:

1. Todas sus fichas están cerradas y sus cambios archivados.
2. Los controles de GitHub y `infra/pruebas/integral.sh` pasan.
3. La persona responsable del repositorio probó la aplicación.
4. Esa persona autoriza la unión.

Un arreglo urgente de algo que falla en `main` puede pasar antes, también por pull request y con su autorización.

C-10 todavía pide una prueba con una sesión real de Clerk antes de pasar a `main`.

---

## Orden de trabajo

Las tandas ordenan la lectura. Cada entrega arranca apenas está lo que ella necesita, sin esperar al resto de la tanda.

| Tanda | Emiliano | Gianfranco | Matías | Juan Cruz | Juani | Nesheen | Giuliano |
|---|---|---|---|---|---|---|---|
| 4 |  | C-16 | C-17 | C-15 | C-11a | C-22a | C-13 |
| 5 | C-19a |  | C-18a |  | C-11b | C-20 | C-18b |
| 6 | C-19b |  | C-18c |  |  |  |  |
| 7 | C-22b | C-24a |  | C-21 |  |  | C-22c |
| 8 |  | C-23 |  | C-24b |  |  |  |
| 9 | C-25 | C-25 | C-25 | C-25 | C-25 | C-25 | C-25 |

El primer día empiezan seis. Emiliano arranca con C-19a cuando están C-13 y C-16, y mientras tanto revisa PR y cuida el contrato. No hay trabajo para que los siete programen sin parar: fotos, respuesta y operación van en cadena. En los huecos se revisa, se prueba y se prepara la maqueta siguiente.

### Orden sugerido y margen

Horas contadas desde el arranque. **Margen** es cuánto se puede atrasar sin mover el final, si nadie más se atrasa.

| Entrega | Responsable | Desde | Hasta | Margen |
|---|---|---|---|---|
| C-13 Ocultar y retirar | Giuliano | 0 | 45 | 4 |
| C-15 Terrenos y lotes | Juan Cruz | 0 | 41 | 9 |
| C-11a Fotos: guardar y procesar | Juani | 0 | 50 | ninguno |
| C-16 Ficha pública y QR | Gianfranco | 0 | 39 | 11 |
| C-17 Catálogo con filtros y mapa | Matías | 0 | 48 | 1 |
| C-22a Paneles y alertas | Nesheen | 0 | 24 | 33 |
| C-19a Respuesta: armar | Emiliano | 45 | 72 | 9 |
| C-18a Acceso y vigencia del QR | Matías | 48 | 69 | 12 |
| C-18b Velocidad de búsqueda | Giuliano | 48 | 80 | 1 |
| C-11b Fotos: pantalla y publicación | Juani | 50 | 106 | ninguno |
| C-20 Recuperar trabajos | Nesheen | 50 | 99 | 7 |
| C-19b Respuesta: vigencia | Emiliano | 72 | 97 | 9 |
| C-18c Cupos por inmobiliaria | Matías | 80 | 107 | 1 |
| C-21 Respaldos y restauración | Juan Cruz | 106 | 135 | 3 |
| C-24a Circuito comercial y guía | Gianfranco | 106 | 138 | ninguno |
| C-22b Fallas parciales | Emiliano | 107 | 136 | 2 |
| C-22c Carga y recuperación de colas | Giuliano | 107 | 137 | 1 |
| C-24b Transición y vuelta atrás | Juan Cruz | 138 | 150 | 16 |
| C-23 Recuperación total | Gianfranco | 138 | 166 | ninguno |
| C-25 Cierre y versión final | Todos; cierra Emiliano | 166 | 205 | ninguno |

### Camino crítico (205 h)

```
C-11a → C-11b → C-24a → C-23 → C-25
```

C-23 no necesita C-24a: se encadenan porque las dos son de Gianfranco.

C-11a y C-11b ya están hechas. Un atraso en las otras tres atrasa el final.

### Árbol de dependencias

Solo lo pendiente, sin las dependencias ya implícitas. En rojo, el camino crítico.

```mermaid
flowchart LR
  C18c["C-18c Cupos por inmobiliaria · 27 h"]
  C21["C-21 Respaldos y restauración · 29 h"]
  C24a["C-24a Circuito comercial y guía · 32 h"]
  C22b["C-22b Fallas parciales · 29 h"]
  C22c["C-22c Carga y recuperación de colas · 30 h"]
  C24b["C-24b Transición y vuelta atrás · 12 h"]
  C23["C-23 Recuperación total · 28 h"]
  C25["C-25 Cierre y versión final · 78 h"]
  C18c --> C22b
  C18c --> C22c
  C21 --> C24b
  C24a --> C24b
  C21 --> C23
  C22b --> C23
  C22c --> C23
  C23 --> C25
  C24b --> C25
  classDef critico fill:#fde2e1,stroke:#b03a2e,color:#111
  class C24a,C23,C25 critico
```

---

## Decisiones pendientes

Cada decisión la toma quien tiene la ficha que la necesita primero. Cuando se decida, se anota la respuesta y la fecha en esta tabla.

| Decisión | Qué hay que decidir | Sin ella no se cierra | Decide | Fecha |
|---|---|---|---|---|
| D02 y proveedor de fotos | Dónde se guardan las fotos y con qué datos y ubicaciones de prueba se mide la carga | C-11a, C-22c | Giuliano (m7) | Datos y límites del ensayo: 2026-12-30. Proveedor: Garage en el servidor propio, decidido por Emiliano (m1) el 2026-12-30 |
| Respuesta del IGN sobre el mapa | En qué condiciones se puede usar el mapa en producción | Publicar C-16 y C-17 | Gianfranco (m2) y Matías (m3) | (TBD) |
| D07, canales y responsables | Quién controla cada canal y cuánto puede tardar, qué prueba una baja externa y cómo se vuelve a la planilla. Decidida: [D07](knowledge-base/09_decisiones_y_supuestos.md#d07-canales-y-responsables) | C-24a, C-24b | Gianfranco (m2) y Juan Cruz (m4) | 2026-12-30 |
| D08, pérdida y caída aceptables | Cuánto trabajo se puede perder, cuánto puede estar detenido y qué se recupera junto | C-21, C-22b, C-23, C-25 | Juan Cruz (m4) | Decidida por Emiliano (m1) el 2026-12-30: [D08](knowledge-base/09_decisiones_y_supuestos.md#d08-pérdida-y-caída-aceptables) |
| D12 | Qué decide el motor de reglas en la prueba y qué pasa si falla. Decidida: [M26](knowledge-base/11_cambios_sobre_r14s6.md#m26-en-detalle). Falta que Romero confirme los casos | C-25 | Gianfranco (m2) | 2026-12-29 |
| Visor 3D | Resuelto: imagen de Esri con clave (si no, IGN y Sentinel-2); el visitante ve el contorno solo con permiso de exacta | C-19b | Emiliano (m1) | Resuelto el 2026-12-30 |

D04 y D05 están aprobadas.

## ETAPA 1 — Base (terminada)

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
- **Entrega a otros**: Estructura de carpetas, Docker, pruebas y cliente generado desde OpenAPI. Frena a: C-02, C-07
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
- **Entrega a otros**: Tablas base, contexto de agencia y datos sintéticos. Frena a: C-03, C-04, C-05, C-18a, C-18b, C-21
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
- **Entrega a otros**: Módulo común de telemetría. Frena a: C-04, C-05, C-22a, C-18a, C-22b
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
- **Entrega a otros**: Usuario, agencia y permiso disponibles para cualquier endpoint. Frena a: C-06, C-14, C-11a, C-18c, C-22b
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
- **Entrega a otros**: Cola y trabajador para cualquier tarea en segundo plano. Frena a: C-08, C-11a, C-22a, C-20, C-21, C-22c
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/04_modelo_de_datos.md`
  - `knowledge-base/08_arquitectura_propuesta.md`
  - `knowledge-base/13_infraestructura_y_operacion.md`

## ETAPA 2 — Primera respuesta (terminada)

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
  -   - D04 aprobada el 2026-12-28 (M17 y M18)
  - La cartera reemplaza la pantalla provisoria de `/panel/<inmobiliaria>`
  - Se difunden campos, lotes y casas (M10, revisado el 2026-12-28)
  - Casas: superficie cubierta, y terreno aparte y opcional; precio total o «a consultar», nunca por hectárea
- **Depende de**: C-04
- **Entrega a otros**: Modelo de oferta y revisión con su versión. Frena a: C-08, C-15, C-11a, C-17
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
- **Entrega a otros**: Función que devuelve decisión y faltantes. Frena a: C-08, C-20, C-23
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
  - Respecto de S6: B29 se construye con datos sintéticos
- **Depende de**: C-05, C-06, C-07
- **Entrega a otros**: Revisión vigente y publicada que se puede consultar. Frena a: C-09, C-10, C-12, C-13, C-15, C-17, C-20, C-24b
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/03_actores_y_roles.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`

### [C-09] `first-copyable-answer`
- **Estado**: `[x]` hecha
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
- **Entrega a otros**: Ficha mínima por referencia y preparación de respuesta. Frena a: C-16, C-19a
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/11_cambios_sobre_r14s6.md`
  - `knowledge-base/06_funcionalidades.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`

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

## ETAPA 3 — Lo que ve el visitante

### [C-10] `location-privacy`
- **Estado**: `[x]`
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
- **Entrega a otros**: Zona, entrada y contorno públicos. Frena a: C-13, C-15, C-16, C-17
- **Governance**: CRITICO
- **Leer antes**:
  - `knowledge-base/04_modelo_de_datos.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`

### [C-12] `reserve-and-close`
- **Estado**: `[x]`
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
- **Entrega a otros**: Estado de disponibilidad. Frena a: C-13, C-16, C-17, C-19a, C-19b, C-21
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/04_modelo_de_datos.md`

### [C-13] `hide-and-withdraw`
- **Estado**: `[x]`
- **Responsable**: m7
- **Resultado**: Lo oculto o retirado no se ve
- **Zona**: apps/api/inmorural_api/visibilidad/, apps/web/visibilidad/, apps/api/inmorural_api/publico/
- **Scope**:
  - Ocultar, mostrar, proteger y retirar sin depender de RN08
  - La regla de visibilidad vive en la consulta pública: la ficha y el catálogo la heredan
  - Barrera de difusión: una oferta reservada o cerrada no se prepara ni se copia
  - Quitar el freno `ubicacion_exacta` de `revision/faltantes.py` y definir qué pasa cuando vence un permiso
  - Al perder el permiso de ubicación exacta, caducar la respuesta ya preparada
  - Pruebas: retirada 410, oculta 404 y ubicación exacta retirada
  - Operaciones de la API: E02_13
  - Backlog S6: B06, B07, B32 (45 h sin reestimar)
  - Respecto de S6: B32 pide la descarga de fotos (B27): se comprueba en C-11b
  - Se construye con datos sintéticos
- **Depende de**: C-08, C-10, C-12
- **Frena a**: C-19a, C-11b, C-18a, C-18b, C-19b
- **Governance**: CRITICO
- **Leer antes**:
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/entrega/C-10.md`
  - `knowledge-base/entrega/C-12.md`

### [C-15] `land-and-lots`
- **Estado**: `[x]`
- **Responsable**: m4
- **Resultado**: No se publica un lote sin confirmar la fracción
- **Zona**: apps/api/inmorural_api/lotes/, apps/web/lotes/, apps/api/inmorural_api/revision/, apps/web/revision/
- **Scope**:
  - Contorno de la fracción ofrecida y revisión del terreno
  - Lote individual, sin stock global del loteo
  - Sumar la fracción a la vista previa y conectarla con la regla de faltantes
  - Pruebas: publicación bloqueada sin fracción confirmada
  - Operaciones de la API: E03_03
  - Backlog S6: B24, B25 (41 h sin reestimar)
- **Depende de**: C-06, C-08, C-10
- **Frena a**: C-11b, C-24a, C-25
- **Governance**: MEDIO
- **Leer antes**:
  - `knowledge-base/04_modelo_de_datos.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/06_funcionalidades.md`
  - `knowledge-base/entrega/C-08.md`
  - `knowledge-base/entrega/C-10.md`

### [C-11a] `private-photos-storage`
- **Estado**: `[x]`
- **Responsable**: m5
- **Resultado**: Una foto se guarda en privado y se procesa una sola vez
- **Zona**: apps/api/inmorural_api/fotos/, apps/worker/inmorural_worker/fotos/, infra/
- **Scope**:
  - Almacén privado compatible con S3; los originales nunca se sirven
  - Derivados en segundo plano: primera tarea real de la cola, medir cuánto tarda
  - Autorizar y revocar desde la API: una revocación gana aunque el trabajo termine tarde
  - Pruebas: carga interrumpida, doble proceso y revocación durante el proceso
  - Operaciones de la API: E07_01 a E07_05
  - Backlog S6: B86, B88 (50 h sin reestimar)
  - Pendiente: D02; proveedor de almacenamiento
- **Depende de**: C-04, C-05, C-06
- **Frena a**: C-11b, C-20
- **Governance**: CRITICO
- **Leer antes**:
  - `knowledge-base/04_modelo_de_datos.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`
  - `knowledge-base/entrega/C-05.md`

### [C-16] `public-card-and-qr`
- **Estado**: `[x]`
- **Responsable**: m2
- **Resultado**: La ficha y el QR muestran bien disponible, reservada y cerrada
- **Zona**: apps/api/inmorural_api/publico/, apps/web/publico/
- **Scope**:
  - Ficha pública con marca de la agencia, QR e impresión; todavía sin fotos
  - Usar solo `ficha_publica_ubicada`, que no lee el punto privado
  - `noindex` en el piloto
  - Pruebas: visibilidad de disponible, reservada y cerrada
  - Backlog S6: B33, B36 (39 h sin reestimar)
  - Respecto de S6: B33 pide B32: la oculta y la retirada las construye C-13 y el QR de una baja se comprueba en C-18a; las fotos, en C-11b
  - Pendiente: Respuesta del IGN sobre el mapa
- **Depende de**: C-09, C-10, C-12, C-14
- **Frena a**: C-19a, C-11b, C-18a
- **Governance**: MEDIO
- **Leer antes**:
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/entrega/C-09.md`
  - `knowledge-base/entrega/C-10.md`
  - `knowledge-base/entrega/C-12.md`

### [C-17] `catalog-filters-and-map`
- **Estado**: `[x]`
- **Responsable**: m3
- **Resultado**: El visitante filtra y ve lista y mapa
- **Zona**: apps/api/inmorural_api/catalogo/, apps/web/catalogo/, apps/web/comun/csp.ts
- **Scope**:
  - `GET /publico/{slug}/ofertas` con tipo, operación, zona, superficie, presupuesto y moneda
  - Lista y mapa (MapLibre con Argenmap), como en la maqueta aprobada
  - Habilitar el dominio del mapa en las páginas públicas
  - Los enlaces apuntan a la ficha pública de C-09
  - Pruebas: «más de 50 ha» y monedas incompatibles
  - Operaciones de la API: E04_01
  - Backlog S6: B34, B35 (48 h sin reestimar)
  - Respecto de S6: B34 pide B32: que una baja no aparezca se comprueba en C-18b
  - Pendiente: Respuesta del IGN sobre el mapa
- **Depende de**: C-06, C-08, C-10, C-12
- **Frena a**: C-11b, C-18b, C-22b
- **Governance**: MEDIO
- **Leer antes**:
  - `knowledge-base/06_funcionalidades.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`
  - `knowledge-base/02_descripcion_general.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/entrega/C-10.md`

## ETAPA 4 — Fotos, respuesta y límites

### [C-19a] `response-composition`
- **Estado**: `[x]`
- **Responsable**: m1
- **Resultado**: Se arma una respuesta completa sin destinatario
- **Zona**: apps/api/inmorural_api/respuesta/, apps/web/respuesta/
- **Scope**:
  - Completar la respuesta mínima de C-09 con los criterios de B37
  - M4: compartir desde el teléfono sin destinatario
  - Operaciones de la API: E04_04, E04_05
  - Backlog S6: B37 (27 h sin reestimar)
  - Pruebas: no se prepara ni se copia algo oculto o retirado
  - Respecto de S6: B37 pide B34: el catálogo se comprueba en C-24a
- **Depende de**: C-09, C-12, C-13, C-16
- **Frena a**: C-19b
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/11_cambios_sobre_r14s6.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`
  - `knowledge-base/entrega/C-09.md`

### [C-11b] `private-photos-publishing`
- **Estado**: `[x]`
- **Responsable**: m5
- **Resultado**: Las fotos autorizadas se ven y las revocadas no
- **Zona**: apps/web/fotos/, apps/web/cartera/, apps/api/inmorural_api/fotos/, apps/api/inmorural_api/publico/, apps/web/publico/, apps/web/catalogo/, apps/api/inmorural_api/revision/, apps/web/revision/
- **Scope**:
  - Pantalla de fotos, orden y portada
  - Sumar las fotos a la vista previa, la ficha pública y el catálogo
  - Dar de baja una foto caduca la respuesta ya preparada, en la misma operación
  - Pruebas: revocar o retirar corta la descarga, también desde un enlace anterior
  - Completar las comprobaciones con fotos de B32, B33 y B89
  - Operaciones de la API: E04_03
  - Backlog S6: B26, B27 (56 h sin reestimar)
- **Depende de**: C-11a, C-13, C-15, C-16, C-17
- **Frena a**: C-21, C-24a
- **Governance**: CRITICO
- **Leer antes**:
  - `knowledge-base/04_modelo_de_datos.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`
  - `knowledge-base/entrega/C-08.md`
  - `knowledge-base/entrega/C-09.md`

### [C-20] `task-recovery`
- **Estado**: `[x]`
- **Responsable**: m6
- **Resultado**: Un corte no repite efectos
- **Zona**: apps/worker/inmorural_worker/recuperacion/, apps/worker/inmorural_worker/cola/
- **Scope**:
  - Recuperar tareas sin repetir efectos y revalidar trabajos pendientes
  - Modo sombra antes de activar la revalidación
  - Sumar sus medidas a los paneles de C-22a
  - Pruebas: corte del trabajador y del almacén
  - Backlog S6: B48, B81, B82 (49 h sin reestimar). La comparación de RN08 en sombra (B82) queda para cuando vuelva ZEN
- **Depende de**: C-05, C-07, C-08, C-11a
- **Frena a**: C-21, C-24a, C-22b, C-22c
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/15_desarrollo_y_pruebas.md`
  - `knowledge-base/04_modelo_de_datos.md`
  - `knowledge-base/entrega/C-05.md`

### [C-18a] `public-access-and-qr-checks`
- **Estado**: `[x]`
- **Responsable**: m3
- **Resultado**: Un enlace o QR viejo nunca muestra algo dado de baja
- **Zona**: apps/api/pruebas/acceso/, apps/api/inmorural_api/db/
- **Scope**:
  - Leer una ficha por agencia y referencia sin recorrer las demás
  - Pruebas: oculta 404, retirada 410 y antecedente mínimo de reservada y cerrada
  - Comprobar el QR de una oferta dada de baja (viene de C-16)
  - Comparar planes y tiempos con dos tamaños de inventario
  - Backlog S6: B89 (21 h sin reestimar)
- **Depende de**: C-02, C-03, C-13, C-16
- **Frena a**: C-19b, C-18c
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/04_modelo_de_datos.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
  - `knowledge-base/entrega/C-09.md`

### [C-18b] `catalog-indexes`
- **Estado**: `[x]`
- **Responsable**: m7
- **Resultado**: La búsqueda cumple los tiempos
- **Zona**: apps/api/inmorural_api/catalogo/, apps/api/inmorural_api/db/
- **Scope**:
  - Índices, paginado por cursor y costo espacial
  - Comprobar que una baja no aparece en la lista ni en el mapa (viene de C-17)
  - Pruebas: objetivos provisorios de carga
  - Backlog S6: B90 (32 h sin reestimar)
- **Depende de**: C-02, C-13, C-17
- **Frena a**: C-18c, C-24a
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/04_modelo_de_datos.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`

### [C-19b] `response-freshness`
- **Estado**: `[x]`
- **Responsable**: m1
- **Resultado**: Un cambio desde otro teléfono bloquea la copia
- **Zona**: apps/api/inmorural_api/respuesta/, apps/web/respuesta/, apps/web/app/(sitio)/, apps/web/inicio/, apps/web/publico/, apps/web/recorrido/, apps/web/catalogo/, apps/web/ubicacion/, apps/web/comun/, apps/web/proxy.ts, apps/api/inmorural_api/publico/, apps/api/inmorural_api/catalogo/
- **Scope**:
  - Revalidar entre dos dispositivos antes de copiar
  - Conciliar por ET_01 un resultado incierto
  - Pruebas: reserva, retiro o precio cambiado bloquean la copia
  - Operaciones de la API: E04_06
  - Portada pública, «Nosotros», «Sumá tu inmobiliaria», menú y pie, como en las maquetas de C-04; la portada reemplaza la pantalla provisoria
  - Visor 3D del terreno («Recorrido 3D» desde la ficha), sin mostrar el punto privado sin permiso ni en ofertas ocultas o retiradas; esta parte es de nivel CRITICO
  - Decidido (2026-12-30): imagen de Esri con clave, y si no IGN y Sentinel-2; contorno solo con permiso de exacta
  - Sumado al construir: catálogo general en `/propiedades` (E04_07); en el recorrido (E04_08), lotes del mismo loteo y ficha al costado; vista satelital y pantalla completa al marcar
  - Quedó sin hacer: buscador de `/propiedades` como en la maqueta de C-04 (ver el traspaso)
  - Backlog S6: B38 (25 h sin reestimar)
  - Respecto de S6: B38 pide B91: los cupos se comprueban en C-22b
- **Depende de**: C-12, C-13, C-18a, C-19a
- **Frena a**: C-24a, C-22b
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/11_cambios_sobre_r14s6.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`
  - `knowledge-base/entrega/C-09.md`

### [C-18c] `agency-limits`
- **Estado**: `[x]`
- **Responsable**: m3
- **Resultado**: Una inmobiliaria saturada no frena las bajas
- **Zona**: apps/api/inmorural_api/limites/
- **Scope**:
  - Cupos por agencia y ruta; capacidad separada para bajas
  - Pruebas: cupos agotados y bajas que siguen respondiendo
  - Backlog S6: B91 (27 h sin reestimar)
- **Depende de**: C-04, C-18a, C-18b
- **Frena a**: C-22b, C-22c
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
  - `knowledge-base/04_modelo_de_datos.md`

## ETAPA 5 — Operación

### [C-22a] `dashboards-and-alerts`
- **Estado**: `[x]`
- **Responsable**: m6
- **Resultado**: Una demora o una falla avisa a tiempo
- **Zona**: infra/alertas/, infra/telemetria/
- **Scope**:
  - Paneles y alertas sobre métricas que ya existen
  - Umbrales provisorios y configurables; C-22b los ajusta con D08
  - Preparar la ficha de carga de D02 que necesita C-22c
  - Pruebas: provocar una demora y comprobar la alerta y su normalización
  - Backlog S6: B92 (24 h sin reestimar)
  - Respecto de S6: B92 pide B48 y B55: C-20 suma sus medidas y C-22b ajusta
- **Depende de**: C-03, C-05
- **Frena a**: C-22b, C-22c, C-23
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
  - `knowledge-base/entrega/C-03.md`

### [C-21] `backup-and-restore`
- **Estado**: `[x]`
- **Responsable**: m4
- **Resultado**: Una copia se restaura aislada y se mide
- **Zona**: infra/respaldos/
- **Scope**:
  - Archivado continuo cifrado fuera del servidor y restauración aislada (S09)
  - Restaurar juntos la base, las versiones de las fotos y los permisos
  - Pruebas: pérdida y tiempo medidos contra los límites
  - Backlog S6: B54 (29 h sin reestimar)
  - Pendiente: D08; elegir proveedor de respaldo, cargar el destino real y guardar las claves fuera del servidor
- **Depende de**: C-02, C-05, C-11b, C-12, C-20
- **Frena a**: C-24b, C-23
- **Governance**: CRITICO
- **Leer antes**:
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
  - `knowledge-base/entrega/C-12.md`

### [C-24a] `commercial-circuit-and-guide`
- **Estado**: `[x]` cerrada por `m1` el 2026-12-30 sin el recorrido en dos teléfonos reales con dos inmobiliarias y que otra persona siga la guía
- **Responsable**: m2
- **Resultado**: El circuito completo funciona en dos teléfonos
- **Zona**: apps/api/inmorural_api/canales/, apps/web/canales/, docs/operacion/
- **Scope**:
  - Recorrer campo, casa y lote con dos agencias, desde el alta hasta la reserva
  - Pantalla de canales: dos canales de ensayo con titular y suplente
  - Guía manual y planilla de control
  - Comprobar la respuesta contra el catálogo (viene de C-19a)
  - Backlog S6: B39, B60a (32 h sin reestimar)
- **Depende de**: C-11b, C-15, C-18b, C-19b, C-20
- **Frena a**: C-24b
- **Governance**: MEDIO
- **Leer antes**:
  - `knowledge-base/06_funcionalidades.md`
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`

### [C-22b] `partial-failures`
- **Estado**: `[x]`
- **Responsable**: m1
- **Resultado**: Si algo falla, el resto sigue y se pasa a manual a tiempo
- **Zona**: pruebas/fallas/
- **Scope**:
  - Cortar mapa, ingreso, API y respuesta de escritura, de a uno
  - Ajustar los umbrales de C-22a
  - Repetir los cupos con la respuesta (viene de C-19b)
  - Pruebas: paso a manual cronometrado
  - Backlog S6: B55 (29 h sin reestimar)
  - Pendiente: D08; que una persona cronometre el paso a manual
- **Depende de**: C-03, C-04, C-17, C-18c, C-19b, C-20, C-22a
- **Frena a**: C-23
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`

### [C-22c] `load-and-queue-recovery`
- **Estado**: `[x]`
- **Responsable**: m7
- **Resultado**: Una inmobiliaria saturada no frena a otra
- **Zona**: pruebas/carga/
- **Scope**:
  - Saturación y recuperación de colas con la ficha de carga de D02
  - Pruebas: dos agencias, trabajador detenido y respuesta incierta del almacén
  - Backlog S6: B93 (30 h sin reestimar)
  - Respecto de S6: B93 pide B55: la carga con fallas se comprueba en C-23
  - Pendiente: repetir el ensayo de carga en el servidor definitivo
- **Depende de**: C-05, C-18c, C-20, C-22a
- **Frena a**: C-23
- **Governance**: ALTO
- **Leer antes**:
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`

## ETAPA 6 — Cierre

### [C-24b] `transition-and-rollback`
- **Estado**: `[x]` cerrada por `m1` el 2026-12-30 sin el ensayo repetido por una persona llenando las planillas a mano; lo hizo un asistente
- **Responsable**: m4
- **Resultado**: Las bajas se hacen en dos canales y se puede volver atrás
- **Zona**: docs/operacion/, pruebas/transicion/
- **Scope**:
  - Repetir alta, cambio, baja y vuelta al circuito manual
  - No todo es código
  - Backlog S6: B60b (12 h sin reestimar)
- **Depende de**: C-08, C-21, C-24a
- **Frena a**: C-25
- **Governance**: MEDIO
- **Leer antes**:
  - `knowledge-base/06_funcionalidades.md`
  - `knowledge-base/07_flujos_principales.md`
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/12_pantallas_y_navegacion.md`

### [C-23] `integral-recovery`
- **Estado**: `[x]` cerrada por `m1` el 2026-12-30 sin el ensayo con dos encargados reales y en el servidor definitivo, y la revisión de `m4` sobre `infra/respaldos/`. D08 la decidió `m1`
- **Responsable**: m2
- **Resultado**: Se recupera todo junto sin republicar lo revocado
- **Zona**: pruebas/recuperacion/
- **Scope**:
  - Recuperar base, fotos, permisos y cola juntos
  - Conciliar bajas y revocaciones antes de reabrir
  - Probar las colas después de fallas parciales (viene de C-22c)
  - Backlog S6: B94 (28 h sin reestimar)
- **Depende de**: C-07, C-21, C-22a, C-22b, C-22c
- **Frena a**: C-25
- **Governance**: CRITICO
- **Leer antes**:
  - `knowledge-base/13_infraestructura_y_operacion.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
  - `knowledge-base/15_desarrollo_y_pruebas.md`

### [C-25] `regression-and-candidate`
- **Estado**: `[ ]` pendiente
- **Responsable**: m1
- **Resultado**: Una versión aceptada con toda su evidencia
- **Zona**: pruebas/regresion/
- **Scope**:
  - Primero, entre los siete: los ocho casos críticos (B09) y la regresión por áreas sobre una misma versión
  - 43 casos, 176 de contrato y 18 de RN08; seguridad por fila, compartir y recuperación
  - Después, quien es responsable corrige, repite el ensayo y firma la aceptación
  - Backlog S6: B09, B57, B59 (78 h sin reestimar)
  - Pendiente: D08; que Romero confirme los casos de D12
- **Depende de**: C-14, C-15, C-23, C-24b
- **Frena a**: nadie
- **Governance**: CRITICO
- **Leer antes**:
  - `knowledge-base/15_desarrollo_y_pruebas.md`
  - `knowledge-base/05_reglas_de_negocio.md`
  - `knowledge-base/11_cambios_sobre_r14s6.md`
  - `knowledge-base/14_seguridad_y_datos_personales.md`
