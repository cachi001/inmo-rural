# Quién hace qué

Faltan **20 fichas** (C-06 a C-25) y somos **7**: seis tienen 3 y Giuliano tiene 2. El detalle de cada una está en [CHANGES.md](../../CHANGES.md).

## Si recién llegás

Cloná el repositorio, abrí tu asistente (Claude Code o Codex) en la carpeta y escribí **«soy <tu nombre>, ¿qué tengo que hacer?»**.

## Por persona

| Id | Nombre | GitHub | Fichas, en tu orden |
|---|---|---|---|
| m1 | Emiliano | @cachi001 | C-06, C-19, C-25 |
| m2 | Gianfranco | @Gianfranco05 | C-14, C-16, C-23 |
| m3 | Matías | @MatyAlts | C-07, C-10, C-17 |
| m4 | Juan Cruz | @JuanCruzRobledo | C-08, C-15, C-21 |
| m5 | Juani | @JuaniSarmiento | C-09, C-11, C-22 |
| m6 | Nesheen | @Nesheen | C-20, C-18, C-24 |
| m7 | Giuliano | @Giuliano-Espejo | C-12, C-13 |

## Orden y qué se hace a la vez

Las fichas de una misma tanda **se pueden hacer a la vez**: no dependen entre sí y no comparten carpetas. Una ficha empieza cuando **todas** las de «Necesita» están terminadas y unidas a `develop`; no hace falta que termine el resto de la tanda anterior.

| Tanda | Ficha | Qué se logra | Quién | Necesita |
|---|---|---|---|---|
| 1 | C-06 `offer-draft` | Se carga un borrador y se edita sin pisar cambios | Emiliano | nada: se puede empezar ya |
| 1 | C-07 `rn08-python` | Los 18 casos dan lo mismo que ZEN | Matías | nada: se puede empezar ya |
| 1 | C-14 `agencies-members-invitations` | Una persona invitada entra con su perfil | Gianfranco | nada: se puede empezar ya |
| 2 | C-08 `review-and-approve` | R aprueba una revisión y queda publicada | Juan Cruz | C-06, C-07 |
| 3 | C-09 `first-copyable-answer` | Se copia una respuesta vigente con su enlace | Juani | C-08 |
| 3 | C-10 `location-privacy` | El punto privado no sale en ninguna respuesta pública | Matías | C-08 |
| 3 | C-12 `reserve-and-close` | Una oferta reservada o cerrada deja de ofrecerse | Giuliano | C-08 |
| 4 | C-11 `private-photos` | Las fotos autorizadas se ven y las revocadas no | Juani | C-09, C-10 |
| 5 | C-13 `hide-and-withdraw` | Lo oculto o retirado no se ve | Giuliano | C-08, C-11, C-12 |
| 5 | C-15 `land-and-lots` | No se publica sin confirmar la fracción | Juan Cruz | C-10, C-11 |
| 5 | C-20 `task-recovery` | Un corte no repite efectos | Nesheen | C-11 |
| 6 | C-16 `public-card-and-qr` | La ficha y el QR muestran solo lo vigente | Gianfranco | C-09, C-10, C-11, C-12, C-13, C-14 |
| 6 | C-21 `backup-and-restore` | Una copia se restaura aislada y se mide | Juan Cruz | C-11, C-12, C-20 |
| 7 | C-17 `catalog-filters-and-map` | El visitante filtra y ve lista y mapa | Matías | C-16 |
| 8 | C-18 `limits-and-performance` | Se cumplen los objetivos de carga | Nesheen | C-17 |
| 9 | C-19 `response-complete` | Un cambio desde otro teléfono bloquea la copia | Emiliano | C-09, C-12, C-13, C-17, C-18 |
| 10 | C-22 `failures-alerts-load` | Las fallas avisan y se pasa a manual a tiempo | Juani | C-18, C-19, C-20 |
| 10 | C-24 `manual-channels-and-transition` | Las bajas se hacen en dos canales y se puede volver atrás | Nesheen | C-16, C-19, C-20, C-21 |
| 11 | C-23 `integral-recovery` | Se recupera todo junto sin republicar lo revocado | Gianfranco | C-21, C-22 |
| 12 | C-25 `regression-and-candidate` | Una versión aceptada con toda su evidencia | Emiliano | C-11, C-14, C-15, C-23, C-24 |

```mermaid
flowchart LR
  C06["C-06 Emiliano"]
  C07["C-07 Matías"]
  C14["C-14 Gianfranco"]
  C08["C-08 Juan Cruz"]
  C09["C-09 Juani"]
  C10["C-10 Matías"]
  C12["C-12 Giuliano"]
  C11["C-11 Juani"]
  C13["C-13 Giuliano"]
  C15["C-15 Juan Cruz"]
  C20["C-20 Nesheen"]
  C16["C-16 Gianfranco"]
  C21["C-21 Juan Cruz"]
  C17["C-17 Matías"]
  C18["C-18 Nesheen"]
  C19["C-19 Emiliano"]
  C22["C-22 Juani"]
  C24["C-24 Nesheen"]
  C23["C-23 Gianfranco"]
  C25["C-25 Emiliano"]
  C06 --> C08
  C07 --> C08
  C08 --> C09
  C08 --> C10
  C08 --> C12
  C09 --> C11
  C10 --> C11
  C11 --> C13
  C12 --> C13
  C11 --> C15
  C11 --> C20
  C13 --> C16
  C14 --> C16
  C12 --> C21
  C20 --> C21
  C16 --> C17
  C17 --> C18
  C18 --> C19
  C19 --> C22
  C20 --> C22
  C19 --> C24
  C21 --> C24
  C21 --> C23
  C22 --> C23
  C15 --> C25
  C23 --> C25
  C24 --> C25
```

## Lo que conviene saber

- Hay **12 tandas** y como mucho **3 fichas a la vez**: no todos van a estar programando al mismo tiempo.
- La cadena más larga es C-06 → C-08 → C-09 → C-11 → C-13 → C-16 → C-17 → C-18 → C-19 → C-22 → C-23 → C-25. Un atraso ahí atrasa todo.
- Mientras esperás: revisá pull requests de otros, prepará la maqueta de tu ficha y leé sus documentos. No empieces código de una ficha bloqueada.
- C-06 y C-14 agregan migraciones a la vez: quien una segundo renumera la suya sobre la última.
- C-14 actualiza primero el contrato, en un pull request propio (ya no hay invitación por correo).
- Los 18 casos de C-07 están en `Definitiva/anexos/planillas-y-auditoria.zip`, `trazabilidad/Casos-RN08.csv`.
- Antes de empezar, aceptá la invitación al repositorio de GitHub y pedí las claves de Clerk de desarrollo.

## Reglas

- Una rama por ficha (`C-06-offer-draft`) desde `develop`, y pull request contra `develop`. Las reglas están en [AGENTS.md](../../AGENTS.md).
- Para levantar el proyecto: [README.md](../../README.md).
