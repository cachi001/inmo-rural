# Quién hace qué

Somos **7** y quedan **21 fichas**. El detalle está en [CHANGES.md](../../CHANGES.md).

## Si recién llegás

Cloná el repositorio, abrí tu asistente (Claude Code o Codex) en la carpeta y escribí **«soy <tu nombre>, ¿qué tengo que hacer?»**.

## Con qué arranca cada uno

| Nombre | GitHub | Arranca con | Cuándo | Después, en orden |
|---|---|---|---|---|
| Emiliano | @cachi001 | **C-26** `complete-data-model` | hoy | C-09, C-19, C-25 |
| Gianfranco | @Gianfranco05 | **C-14** `agencies-members-invitations` | hoy | C-16, C-23 |
| Matías | @MatyAlts | **C-07** `rn08-python` | hoy | C-10, C-17 |
| Juan Cruz | @JuanCruzRobledo | **C-21** `backup-and-restore` | hoy | C-08, C-15 |
| Juani | @JuaniSarmiento | **C-06** `offer-draft` | hoy | C-11, C-22 |
| Nesheen | @Nesheen | **C-20** `task-recovery` | hoy | C-18, C-24 |
| Giuliano | @Giuliano-Espejo | **C-12** `reserve-and-close` | cuando se una C-26 | C-13 |

Hoy arrancan **6 personas** a la vez. **C-26 va primero y conviene que sea corta**: al unirla arranca la que falta y se habilitan nueve fichas más.

## Cómo se leen las dependencias

- **Para empezar:** tiene que estar unido a `develop`. Sin eso no se arranca.
- **Para cerrar:** se puede programar sin esto, contra el contrato y los datos de ejemplo, pero la ficha no se da por terminada hasta que esté unido y la integración probada.
- Las carpetas compartidas entre fichas (`revision/`, `publico/`) se tocan solo al integrar.
- Cada ficha crea su migración: quien une después renumera la suya sobre la última.
- C-14 actualiza primero el contrato, en un pull request propio (ya no hay invitación por correo).
- Los 18 casos de C-07 están en `Definitiva/anexos/planillas-y-auditoria.zip`, `trazabilidad/Casos-RN08.csv`.
- Antes de empezar, aceptá la invitación al repositorio de GitHub y pedí las claves de Clerk de desarrollo.

## Todas las fichas

| Momento | Ficha | Qué se logra | Quién | Para empezar | Para cerrar |
|---|---|---|---|---|---|
| 1 | C-06 `offer-draft` | Se carga un borrador y se edita sin pisar cambios | Juani | nada | — |
| 1 | C-07 `rn08-python` | Los 18 casos dan lo mismo que ZEN | Matías | nada | C-06 |
| 1 | C-14 `agencies-members-invitations` | Una persona invitada entra con su perfil | Gianfranco | nada | — |
| 1 | C-20 `task-recovery` | Un corte no repite efectos | Nesheen | nada | C-11 |
| 1 | C-21 `backup-and-restore` | Una copia se restaura aislada y se mide | Juan Cruz | nada | C-11, C-12, C-20 |
| 1 | C-26 `complete-data-model` | Las tablas que faltan existen, separadas por agencia y con datos de ejemplo | Emiliano | nada | — |
| 2 | C-08 `review-and-approve` | R aprueba una revisión y queda publicada | Juan Cruz | C-26 | C-07 |
| 2 | C-09 `first-copyable-answer` | Se copia una respuesta vigente con su enlace | Emiliano | C-26 | C-08 |
| 2 | C-10 `location-privacy` | El punto privado no sale en ninguna respuesta pública | Matías | C-26 | C-08 |
| 2 | C-11 `private-photos` | Las fotos autorizadas se ven y las revocadas no | Juani | C-26 | C-09, C-10 |
| 2 | C-12 `reserve-and-close` | Una oferta reservada o cerrada deja de ofrecerse | Giuliano | C-26 | C-08 |
| 2 | C-13 `hide-and-withdraw` | Lo oculto o retirado no se ve | Giuliano | C-26 | C-08, C-11, C-12 |
| 2 | C-15 `land-and-lots` | No se publica sin confirmar la fracción | Juan Cruz | C-26 | C-10, C-11 |
| 2 | C-16 `public-card-and-qr` | La ficha y el QR muestran solo lo vigente | Gianfranco | C-26 | C-09, C-10, C-11, C-12, C-13, C-14 |
| 2 | C-17 `catalog-filters-and-map` | El visitante filtra y ve lista y mapa | Matías | C-26 | C-16 |
| 3 | C-18 `limits-and-performance` | Se cumplen los objetivos de carga | Nesheen | C-17 | C-17 |
| 3 | C-19 `response-complete` | Un cambio desde otro teléfono bloquea la copia | Emiliano | C-09 | C-09, C-12, C-13, C-17, C-18 |
| 4 | C-22 `failures-alerts-load` | Las fallas avisan y se pasa a manual a tiempo | Juani | C-18, C-19 | C-18, C-19, C-20 |
| 4 | C-24 `manual-channels-and-transition` | Las bajas se hacen en dos canales y se puede volver atrás | Nesheen | C-16, C-19 | C-16, C-19, C-20, C-21 |
| 5 | C-23 `integral-recovery` | Se recupera todo junto sin republicar lo revocado | Gianfranco | C-21, C-22 | C-21, C-22 |
| 6 | C-25 `regression-and-candidate` | Una versión aceptada con toda su evidencia | Emiliano | C-23, C-24 | C-11, C-14, C-15, C-23, C-24 |

Las fichas del mismo momento se pueden empezar a la vez.

```mermaid
flowchart LR
  C06["C-06 Juani"]
  C07["C-07 Matías"]
  C08["C-08 Juan Cruz"]
  C09["C-09 Emiliano"]
  C10["C-10 Matías"]
  C11["C-11 Juani"]
  C12["C-12 Giuliano"]
  C13["C-13 Giuliano"]
  C14["C-14 Gianfranco"]
  C15["C-15 Juan Cruz"]
  C16["C-16 Gianfranco"]
  C17["C-17 Matías"]
  C18["C-18 Nesheen"]
  C19["C-19 Emiliano"]
  C20["C-20 Nesheen"]
  C21["C-21 Juan Cruz"]
  C22["C-22 Juani"]
  C23["C-23 Gianfranco"]
  C24["C-24 Nesheen"]
  C25["C-25 Emiliano"]
  C26["C-26 Emiliano"]
  C26 --> C08
  C26 --> C09
  C26 --> C10
  C26 --> C11
  C26 --> C12
  C26 --> C13
  C26 --> C15
  C26 --> C16
  C26 --> C17
  C17 --> C18
  C09 --> C19
  C18 --> C22
  C19 --> C22
  C21 --> C23
  C22 --> C23
  C16 --> C24
  C19 --> C24
  C23 --> C25
  C24 --> C25
```

El diagrama muestra solo lo que hace falta para **empezar**.

## Riesgo de avanzar en paralelo

Lo que se programa contra datos de ejemplo puede necesitar ajustes al integrarlo. Para que sean chicos: respetá el [contrato](../../Definitiva/anexos/openapi.json), uní seguido y avisá si necesitás cambiarlo.

## Reglas

- Una rama por ficha (`C-06-offer-draft`) desde `develop`, y pull request contra `develop`. Las reglas están en [AGENTS.md](../../AGENTS.md).
- Para levantar el proyecto: [README.md](../../README.md).
