# Design

## Context

C-24a dejó la pantalla «Canales», la [guía](../../../docs/operacion/canales.md) y dos planillas. B60b pide que un operador repita alta, cambio, baja y vuelta al circuito manual, con tiempos y constancias, y AC3 lo verifica con once referencias y dos canales.

B60b parte del inventario conciliado de B56, que no figura en ninguna ficha de `CHANGES.md`.

## Goals / Non-Goals

**Goals:** que la guía alcance sin ayuda; evidencia de AC3; comprobar que volver no reactiva ofertas.

**Non-Goals:** los de la [propuesta](proposal.md).

## Decisions

### Aprobadas (2026-12-30, por `m4`)

1. **De B56 se hace lo mínimo que necesita el ensayo:** las once referencias inventadas y su conciliación con la planilla. No las 25 horas de B56 con la fuente real. Alternativa: que `m1` o el equipo le den ficha propia y C-24b la espere.
2. **D07 provisoria:** 24 horas corridas y una reserva también pide la baja. El acta dice con qué valores se hizo; si D07 cambia, se repite lo afectado.
3. **El ensayo es en el entorno local**, con el sistema detenido de verdad para pasar a la planilla. Los dos canales son simulados: hojas donde se anota si el aviso está puesto.
4. **«Volver atrás» es volver al circuito manual y de ahí al sistema**, no instalar la versión anterior del programa.

### Técnicas

5. **El ensayo manual no se automatiza:** lo que se prueba es que una persona pueda seguir la guía.
6. **La prueba automática cubre solo lo que tiene que garantizar el sistema** después de la vuelta, por la API y con PostgreSQL real.
7. **La planilla se compara con el sistema a mano**, como dice la guía. Con once filas no hace falta un programa.

## Risks / Trade-offs

- **Quien ensaya conoce el sistema** → que siga la guía alguien que no la escribió; si es del equipo, el acta lo dice.
- **El entorno local necesita las claves de Clerk de desarrollo** para entrar con las cuentas de ensayo.
- **Canales simulados** → no prueban cuánto tarda un portal real en quitar un aviso.
- **Sin la conformidad de Romero** → la evidencia es de ensayo y D07 sigue abierta.

## Open Questions

- D07: horario, a quién avisar y quién guarda la planilla.
- Quién hace de operador en el ensayo.
