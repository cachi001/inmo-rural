# Quién hace qué

Faltan **20 fichas** (C-06 a C-25) y somos **6**: a dos personas les tocan 4 y a cuatro les tocan 3. El detalle de cada ficha está en [CHANGES.md](../../CHANGES.md).

## Por persona

| Id | GitHub | Fichas | Cantidad |
|---|---|---|---|
| m1 | @cachi001 | C-06, C-13, C-19, C-25 | 4 |
| m2 | @Gianfranco05 | C-12, C-14, C-16, C-23 | 4 |
| m3 | @MatyAlts | C-07, C-10, C-17 | 3 |
| m4 | @JuanCruzRobledo | C-08, C-15, C-21 | 3 |
| m5 | @JuaniSarmiento | C-09, C-11, C-22 | 3 |
| m6 | @Nesheen | C-18, C-20, C-24 | 3 |

## En orden de trabajo

Una ficha empieza cuando las de «Depende de» están terminadas y unidas a `develop`. Al principio solo se pueden empezar **C-06** y **C-14**.

| Etapa | Ficha | Qué es | Quién | Depende de |
|---|---|---|---|---|
| 2 | C-06 `offer-draft` | Se carga un borrador y se edita sin pisar cambios | @cachi001 | C-04 |
| 2 | C-07 `rn08-python` | Los 18 casos dan lo mismo que ZEN | @MatyAlts | C-06 |
| 2 | C-08 `review-and-approve` | R aprueba una revisión y queda publicada | @JuanCruzRobledo | C-05, C-07 |
| 2 | C-09 `first-copyable-answer` | Se copia una respuesta vigente con su enlace | @JuaniSarmiento | C-08 |
| 2 | C-14 `agencies-members-invitations` | Una persona invitada entra con su perfil | @Gianfranco05 | C-04 |
| 3 | C-10 `location-privacy` | El punto privado no sale en ninguna respuesta pública | @MatyAlts | C-08 |
| 3 | C-11 `private-photos` | Las fotos autorizadas se ven y las revocadas no | @JuaniSarmiento | C-05, C-09, C-10 |
| 3 | C-12 `reserve-and-close` | Una oferta reservada o cerrada deja de ofrecerse | @Gianfranco05 | C-08 |
| 3 | C-13 `hide-and-withdraw` | Lo oculto o retirado no se ve | @cachi001 | C-08, C-11, C-12 |
| 3 | C-15 `land-and-lots` | No se publica sin confirmar la fracción | @JuanCruzRobledo | C-10, C-11 |
| 3 | C-20 `task-recovery` | Un corte no repite efectos | @Nesheen | C-05, C-11 |
| 4 | C-16 `public-card-and-qr` | La ficha y el QR muestran solo lo vigente | @Gianfranco05 | C-09, C-10, C-11, C-12, C-13, C-14 |
| 4 | C-17 `catalog-filters-and-map` | El visitante filtra y ve lista y mapa | @MatyAlts | C-16 |
| 4 | C-18 `limits-and-performance` | Se cumplen los objetivos de carga | @Nesheen | C-17 |
| 4 | C-21 `backup-and-restore` | Una copia se restaura aislada y se mide | @JuanCruzRobledo | C-02, C-11, C-12, C-20 |
| 5 | C-19 `response-complete` | Un cambio desde otro teléfono bloquea la copia | @cachi001 | C-09, C-12, C-13, C-17, C-18 |
| 5 | C-22 `failures-alerts-load` | Las fallas avisan y se pasa a manual a tiempo | @JuaniSarmiento | C-03, C-18, C-19, C-20 |
| 5 | C-23 `integral-recovery` | Se recupera todo junto sin republicar lo revocado | @Gianfranco05 | C-21, C-22 |
| 5 | C-24 `manual-channels-and-transition` | Las bajas se hacen en dos canales y se puede volver atrás | @Nesheen | C-16, C-19, C-20, C-21 |
| 5 | C-25 `regression-and-candidate` | Una versión aceptada con toda su evidencia | @cachi001 | C-11, C-14, C-15, C-23, C-24 |

## Cómo empezar

1. Cloná el repositorio y pasate a `develop`.
2. Abrí tu asistente (Claude Code o Codex) en la carpeta y preguntá «qué me toca».
3. Una rama por ficha (`C-06-offer-draft`), pull request contra `develop`. Las reglas están en [AGENTS.md](../../AGENTS.md).
4. Para levantar el proyecto: [README.md](../../README.md). Las claves de Clerk de desarrollo se piden al responsable del repositorio, nunca se suben.
