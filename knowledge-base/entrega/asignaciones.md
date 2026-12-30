# Quién hace qué

Quedan **9 entregas** y somos **7**. El detalle de cada una está en [CHANGES.md](../../CHANGES.md).

## Si recién llegás

Cloná el repositorio, abrí tu asistente (Claude Code o Codex) en la carpeta y escribí **«soy <tu nombre>, ¿qué tengo que hacer?»**.

## Por persona

| Id | Nombre | GitHub | Perfil | Fichas, en tu orden |
|---|---|---|---|---|
| m1 | Emiliano | @cachi001 | Arquitectura | C-19a, C-19b, C-22b, C-25 |
| m2 | Gianfranco | @Gianfranco05 | Front-end 1 | C-16, C-24a, C-23 |
| m3 | Matías | @MatyAlts | Base de datos | C-17, C-18a, C-18c |
| m4 | Juan Cruz | @JuanCruzRobledo | Back-end 2 | C-15, C-21, C-24b |
| m5 | Juani | @JuaniSarmiento | Front-end 2 | C-11a, C-11b |
| m6 | Nesheen | @Nesheen | DevOps | C-22a, C-20 |
| m7 | Giuliano | @Giuliano-Espejo | Back-end 1 | C-13, C-18b, C-22c |

El perfil dice qué cuida cada uno en todo el proyecto y no frena ninguna unión. Sale de las entregas asignadas, no de la especialidad de cada persona: hay que confirmarlo.

## Orden y qué se hace a la vez

Una entrega empieza cuando **todas** las de «Necesita» están unidas a `develop`; no hace falta que termine el resto de la tanda anterior.

| Tanda | Ficha | Qué se logra | Quién | Necesita |
|---|---|---|---|---|
| 4 | C-13 `hide-and-withdraw` | Lo oculto o retirado no se ve | Giuliano | nada pendiente |
| 4 | C-15 `land-and-lots` | No se publica un lote sin confirmar la fracción | Juan Cruz | nada pendiente |
| 4 | C-11a `private-photos-storage` | Una foto se guarda en privado y se procesa una sola vez | Juani | nada pendiente |
| 4 | C-16 `public-card-and-qr` | La ficha y el QR muestran bien disponible, reservada y cerrada | Gianfranco | nada pendiente |
| 4 | C-17 `catalog-filters-and-map` | El visitante filtra y ve lista y mapa | Matías | nada pendiente |
| 4 | C-22a `dashboards-and-alerts` | Una demora o una falla avisa a tiempo | Nesheen | nada pendiente |
| 5 | C-19a `response-composition` | Se arma una respuesta completa sin destinatario | Emiliano | C-13, C-16 |
| 5 | C-11b `private-photos-publishing` | Las fotos autorizadas se ven y las revocadas no | Juani | C-11a, C-13, C-15, C-16, C-17 |
| 5 | C-20 `task-recovery` | Un corte no repite efectos | Nesheen | C-11a |
| 5 | C-18a `public-access-and-qr-checks` | Un enlace o QR viejo nunca muestra algo dado de baja | Matías | C-13, C-16 |
| 5 | C-18b `catalog-indexes` | La búsqueda cumple los tiempos | Giuliano | C-13, C-17 |
| 6 | C-19b `response-freshness` | Un cambio desde otro teléfono bloquea la copia | Emiliano | C-13, C-18a, C-19a |
| 6 | C-18c `agency-limits` | Una inmobiliaria saturada no frena las bajas | Matías | C-18a, C-18b |
| 7 | C-21 `backup-and-restore` | Una copia se restaura aislada y se mide | Juan Cruz | C-11b, C-20 |
| 7 | C-24a `commercial-circuit-and-guide` | El circuito completo funciona en dos teléfonos | Gianfranco | C-11b, C-15, C-18b, C-19b, C-20 |
| 7 | C-22b `partial-failures` | Si algo falla, el resto sigue y se pasa a manual a tiempo | Emiliano | C-17, C-18c, C-19b, C-20, C-22a |
| 7 | C-22c `load-and-queue-recovery` | Una inmobiliaria saturada no frena a otra | Giuliano | C-18c, C-20, C-22a |
| 8 | C-24b `transition-and-rollback` | Las bajas se hacen en dos canales y se puede volver atrás | Juan Cruz | C-21, C-24a |
| 8 | C-23 `integral-recovery` | Se recupera todo junto sin republicar lo revocado | Gianfranco | C-21, C-22a, C-22b, C-22c |
| 9 | C-25 `regression-and-candidate` | Una versión aceptada con toda su evidencia | Todos; cierra Emiliano | C-15, C-23, C-24b |

Las tandas 1 a 4 están hechas (C-01 a C-10, C-11a, C-12 a C-17 y C-22a), y de la 5, C-19a, C-11b, C-18a, C-18b, C-18c, C-19b, C-20 y C-21, y después C-22b, C-22c, C-23, C-24a, C-24b y C-25. No quedan fichas. Las [decisiones pendientes](../../CHANGES.md#decisiones-pendientes) dicen quién decide cada punto.

```mermaid
flowchart LR
  C13["C-13 Giuliano"]
  C15["C-15 Juan Cruz"]
  C11a["C-11a Juani"]
  C16["C-16 Gianfranco"]
  C17["C-17 Matías"]
  C19a["C-19a Emiliano"]
  C22a["C-22a Nesheen"]
  C11b["C-11b Juani"]
  C20["C-20 Nesheen"]
  C18a["C-18a Matías"]
  C18b["C-18b Giuliano"]
  C19b["C-19b Emiliano"]
  C18c["C-18c Matías"]
  C21["C-21 Juan Cruz"]
  C24a["C-24a Gianfranco"]
  C22b["C-22b Emiliano"]
  C22c["C-22c Giuliano"]
  C24b["C-24b Juan Cruz"]
  C23["C-23 Gianfranco"]
  C25["C-25 Todos; cierra Emiliano"]
  C13 --> C19a
  C16 --> C19a
  C11a --> C11b
  C13 --> C11b
  C15 --> C11b
  C16 --> C11b
  C17 --> C11b
  C11a --> C20
  C13 --> C18a
  C16 --> C18a
  C13 --> C18b
  C17 --> C18b
  C18a --> C19b
  C19a --> C19b
  C18a --> C18c
  C18b --> C18c
  C11b --> C21
  C20 --> C21
  C11b --> C24a
  C18b --> C24a
  C19b --> C24a
  C20 --> C24a
  C18c --> C22b
  C19b --> C22b
  C20 --> C22b
  C22a --> C22b
  C18c --> C22c
  C20 --> C22c
  C22a --> C22c
  C21 --> C24b
  C24a --> C24b
  C21 --> C23
  C22b --> C23
  C22c --> C23
  C23 --> C25
  C24b --> C25
```

## Lo que conviene saber

- C-18c ya tiene todo lo que necesita y puede empezar.
- La cadena más larga es C-11a → C-11b → C-24a → C-23 → C-25. Un atraso ahí atrasa todo.
- C-13 y C-17 acuerdan antes la regla para ocultar ofertas. C-13 y C-15 cambian `revision/faltantes.py`.
- C-11a, C-13 y C-15 agregan migraciones: quien une segundo renumera la suya sobre la última.
- No hay revisor fijo: el primero libre toma el PR y corrige lo que encuentra.
- Mientras esperás: revisá pull requests, prepará la maqueta de tu ficha y leé sus documentos. No empieces código de una ficha bloqueada.
- Antes de empezar, aceptá la invitación al repositorio de GitHub y pedí las claves de Clerk de desarrollo.

## Reglas

- Una rama por ficha (`C-13-hide-and-withdraw`) desde `develop`, y pull request contra `develop`. Las reglas están en [AGENTS.md](../../AGENTS.md).
- Para levantar el proyecto: [README.md](../../README.md).
