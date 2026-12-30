<!-- active-stack:agent-instruction -->
# InmoRural: instrucciones para agentes

Aplicación multiagencia para cargar, aprobar, mostrar y responder ofertas de terrenos y campos. Especificada y en construcción.

## Stack

| Capa | Tecnología |
|---|---|
| Web | Next.js y TypeScript; pino |
| API y trabajador | Python con FastAPI, SQLAlchemy, Alembic y Pydantic; structlog |
| Base de datos | PostgreSQL con PostGIS y seguridad por fila |
| Entrada | NGINX, con Docker |
| Regla RN08 | Función en Python durante el piloto; ZEN vuelve después |
| Mapas | MapLibre con Argenmap |
| Archivos | Almacén privado compatible con S3 |
| Observación | OpenTelemetry, Prometheus, Grafana, Loki, Jaeger, Alertmanager |

### Versiones

Falta probarlas juntas en el primer armado.

| Componente | Versión |
|---|---|
| Python | 3.14 |
| Node.js | 26 |
| Next.js / React | 16.5.3 / 19.3.1 |
| TypeScript | 6.0.3 |
| PostgreSQL / PostGIS | 18 / 3.6 |
| FastAPI / SQLAlchemy | 0.168.5 / 2.1.10 |
| Alembic / Pydantic / psycopg | 1.20.1 / 2.14.4 / 3.3.11 |
| structlog / pino | 26.1.0 / 10.4.0 |
| MapLibre GL / @clerk/nextjs | 6.23.1 / 7.15.3 |

## Base de conocimiento

Leé los archivos relevantes **antes** de implementar. Donde [11 Cambios](knowledge-base/11_cambios_sobre_r14s6.md) difiera de [Definitiva](Definitiva/LEEME.md), manda 11; en lo demás manda Definitiva. Las pantallas definitivas son las [maquetas de C-04](openspec/changes/archive/2026-12-27-c-04-auth-clerk-authz/mockups/index.html), de toda la aplicación; [design-system](design-system/README.md) solo aporta los estilos comunes y, si difieren, mandan las maquetas.

| Archivo | Contenido |
|---|---|
| [01 Visión](knowledge-base/01_vision_y_objetivos.md) | Problema, alcance y éxito |
| [02 Descripción](knowledge-base/02_descripcion_general.md) | Stack, arquitectura y servicios externos |
| [03 Actores](knowledge-base/03_actores_y_roles.md) | Perfiles y permisos |
| [04 Datos](knowledge-base/04_modelo_de_datos.md) | Entidades e invariantes |
| [05 Reglas](knowledge-base/05_reglas_de_negocio.md) | Reglas que no se pueden romper |
| [06 Funcionalidades](knowledge-base/06_funcionalidades.md) | Épicas e historias del piloto |
| [07 Flujos](knowledge-base/07_flujos_principales.md) | Recorridos principales |
| [08 Arquitectura](knowledge-base/08_arquitectura_propuesta.md) | Estructura, seguridad y operación |
| [09 Decisiones](knowledge-base/09_decisiones_y_supuestos.md) | Qué se decidió y qué se supone |
| [10 Preguntas](knowledge-base/10_preguntas_abiertas.md) | Contradicciones y pendientes |
| [11 Cambios](knowledge-base/11_cambios_sobre_r14s6.md) | Mejoras aprobadas y su trazabilidad |
| [12 Pantallas](knowledge-base/12_pantallas_y_navegacion.md) | Qué ve cada perfil |
| [13 Infraestructura y operación](knowledge-base/13_infraestructura_y_operacion.md) | Servidor, respaldos, recuperación y fallas |
| [14 Seguridad](knowledge-base/14_seguridad_y_datos_personales.md) | Aislamiento y datos personales |
| [15 Desarrollo y pruebas](knowledge-base/15_desarrollo_y_pruebas.md) | Convenciones, pruebas y fallas a no repetir |

Las preguntas de prioridad alta de [10](knowledge-base/10_preguntas_abiertas.md) siguen abiertas: revisalas antes de la ficha que toquen.

## Skills

| Rol | Skills |
|---|---|
| Datos | `design-postgres-tables`, `postgres-database-migration`, `postgresql-code-review`, `design-postgis-tables` |
| API y trabajador | `fastapi`, `pydantic`, `security-review` |
| Web | `clerk-nextjs-patterns`, `vercel-react-best-practices`, `maplibre-tile-sources`, `design-system`, `frontend-design`, `impeccable` (sin scripts), `emil-design-eng` |
| Operación | `opentelemetry`, `loki`, `prometheus`, `dashboarding`, `multi-stage-dockerfile`, `github-actions-hardening` |
| Entrega | `active-delivery`, `active-roadmap` |

Cargá la skill que corresponda antes de escribir código. Las reglas resumidas están en [.atl/skill-registry.md](.atl/skill-registry.md) (local, no versionado).

## Roadmap

[CHANGES.md](CHANGES.md) tiene 32 fichas: C-01 a C-25, con C-11, C-18, C-19, C-22 y C-24 partidas en letras. Treinta y una están hechas. El avance y los responsables se llevan en ClickUp. Antes de empezar una ficha, leé sus dependencias, su zona y su «Leer antes».

## Reglas duras

Las reglas generales del archivo global del cliente (autonomía por dominio, maquetas, memoria) se heredan y no se repiten.

**Datos y seguridad**
1. NUNCA consultar datos sin separar por agencia → filtrar y aplicar seguridad por fila; probar con dos agencias.
2. NUNCA confiar el permiso a la web ni solo a Clerk → lo decide la API en cada acción.
3. NUNCA poner datos personales en registros, métricas o trazas, ni claves en el repositorio o las imágenes.
4. NUNCA poner datos personales reales en el repositorio, las pruebas ni las maquetas → ahí van inventados. El sistema se construye para funcionar con datos reales.

**Código**
5. Python con tipos y Ruff limpio; los datos de entrada rechazan campos no declarados (`extra='forbid'`).
6. TypeScript estricto → NUNCA `any`.
7. NUNCA acceder a la base desde la web → pasar por la API.
8. NUNCA cambiar el esquema a mano → migraciones de Alembic.
9. NUNCA simular la base en las pruebas → PostgreSQL real.

**Forma de trabajo**
10. Antes de cambiar lenguajes, frameworks, base de datos, proveedores pagos o una decisión aprobada en [09](knowledge-base/09_decisiones_y_supuestos.md), frenar, explicar por qué y esperar la aprobación.
11. Terminar cada ficha completa y tocar solo su zona.
12. Commits con formato convencional (`feat:`, `fix:`).
13. El consumo de tokens se toma siempre, desde el primer bloque de trabajo; si falta, se recupera después y no frena (ver [Consumo de tokens](#consumo-de-tokens)).

## Flujo de trabajo

Base de conocimiento → ficha de CHANGES.md → acordar alcance y criterios → implementar y verificar.
<!-- /active-stack:agent-instruction -->

<!-- active-stack:team-mode -->
## Cuando alguien dice «soy X, ¿qué tengo que hacer?»

Contestá en lenguaje llano, sin tocar archivos todavía:

1. Actualizá `develop` (`git fetch`) y buscá a la persona en [quién hace qué](knowledge-base/entrega/asignaciones.md) por nombre o usuario de GitHub. Si no está, decilo: no la asignes vos.
2. Contale sus fichas en orden: qué se logra con cada una y qué necesita antes.
3. Mirá en `CHANGES.md` cuáles ya están hechas (`[x]`) y decí **cuál puede empezar hoy**. Si ninguna, decí qué ficha espera y de quién es, y qué puede adelantar.
4. Para la que puede empezar, explicá los pasos: levantar el proyecto, leer su «Leer antes», acordar alcance y criterios, maqueta si tiene pantalla, rama `<id>-slug`, pruebas y pull request contra `develop`.
5. Preguntale si arrancan.

## Reglas de equipo

Proyecto de equipo: la configuración vive en `.active-stack/team.json`.

- Al iniciar la sesión, si existe `.active-stack/team.json`, usá la skill `active-delivery` para identificar a la persona y mostrar «qué me toca». Detalle en las `references/` de esa skill.
- Una rama y un worktree por ficha: `<id>-slug`, creada desde `develop` actualizada. Nunca dos agentes en la misma rama o carpeta.
- Nada directo a `main` ni a `develop`. Los PR de cada ficha van contra `develop`; a `main` solo pasa, por PR, lo ya probado, al cerrar una etapa de [CHANGES.md](CHANGES.md) y con autorización del responsable del repositorio. PR chicos. Commit, push y PR solo con autorización de la persona.
- La revisión de PR sigue [CHANGES.md](CHANGES.md#revisión-de-pr-en-equipo): sin revisor fijo; quien revisa corrige y une.
- No inventes nombres ni cuentas de integrantes: lo que falte queda pendiente hasta que el equipo lo complete.

**Si la skill `active-delivery` no está disponible en este cliente**, aplicá la misma convención a mano:

1. Una rama por ficha (`<id>-slug`) creada desde `develop` actualizada.
2. Todo cambio entra por pull request contra `develop`; sin push a `main` ni `develop`, y sin force-push.
3. Al terminar, dejá el handoff en `knowledge-base/entrega/<id>.md`: qué se hizo, cómo se verificó, qué sigue y qué decisiones quedan abiertas.
<!-- /active-stack:team-mode -->

## Consumo de tokens

Es obligatorio en todas las fichas, con cualquier cliente de IA, y nadie queda eximido. Rige desde el 2026-12-28: lo anterior que quedó sin registrar no se recupera.

1. Desde el primer bloque de trabajo, anotá la hora de inicio y de fin (UTC) de cada bloque.
2. Tomá los tokens por modelo y categoría (entrada, salida y caché), incluidos revisiones, correcciones y subagentes. Cómo leerlos en cada cliente: `references/usage-accounting.md` de la skill `active-delivery`. En Claude Code, si la telemetría no estaba activa, se leen de la transcripción local de la sesión.
3. Dejá las horas y los tokens en «Tiempo y consumo» de `knowledge-base/entrega/<id>.md`.
4. Si falta, queda como pendiente de recuperar y no frena el cierre ni el archivado; nunca como descartada.
