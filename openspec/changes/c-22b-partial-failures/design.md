# Design

## Context

- `infra/pruebas/integral.sh` ya corta la base, la API y el almacén, pero no mira catálogos ni fichas con la API caída, no toca el mapa ni el ingreso y no cronometra nada.
- La API valida la sesión con la clave pública, sin llamar a Clerk. Las rutas públicas de la web no usan Clerk.
- La web concilia por ET_01 al preparar y copiar (`apps/web/respuesta/api.ts`).
- Catálogo y ficha comparten 2 lugares en curso y 40 en espera; cada nombre puede ocupar 21. Las fotos, 4 y 60; cada nombre, 32. El nombre se toma de la dirección, exista o no.
- Las páginas piden sus datos a la API por dentro, sin pasar por la entrada.

## Goals / Non-Goals

**Goals:** ensayar cada corte, medir el paso a manual, cerrar el pendiente de C-18c y avisar de los rechazos.

**Non-Goals:** cambiar cupos de la API, pantallas o contrato; decidir D08; recibir avisos en un teléfono.

## Decisions

1. **Dos niveles de prueba.** Los cortes se ensayan contra el entorno completo de Compose, temporal como el de la integral (`pruebas/fallas/ensayo.sh`). Los cupos con la respuesta, con pytest sobre la API y PostgreSQL real, reusando lo de `apps/api/pruebas/`: agotar cupos desde afuera depende del azar.
2. **Se corre a mano.** No entra a los controles de GitHub: tarda, y los tiempos reales no sirven en un equipo compartido.
3. **Cómo se corta cada cosa.**

   | Corte | Cómo |
   |---|---|
   | Mapa | El Chrome instalado, sin ventana, bloqueando el origen del proveedor (no hace falta bajar una imagen) |
   | Ingreso | El dominio de Clerk y su API apuntan a ningún lado; sesiones firmadas con la clave de ensayo |
   | API | `stop api` |
   | Respuesta de escritura | Un intermediario de prueba reenvía el pedido y descarta la respuesta |
   | Recolector | `stop collector` |

4. **Tiempos reales para cronometrar.** A diferencia de `alertas.sh`, no se acortan los plazos. La hora del aviso sale de los registros de `avisos`; la del paso a manual la marca la persona al terminar el primer paso de la guía.
5. **Límite por origen por tipo de dirección.** Dos zonas de `limit_conn` cuya clave queda vacía fuera de sus rutas: catálogos y fichas (páginas y `/api/v1/publico/…/ofertas`), **20** a la vez; fotos públicas, **40**. 20 es menos que los 21 de un nombre, así que un origen no llega a la mitad de los 42; 40 deja pasar una galería de 30 y queda bajo los 64. Se repite `limit_conn origen 100` donde haga falta, porque una `location` con límite propio no hereda los del servidor.
6. **Alerta de cupos** sobre `inmorural_cupos_rechazados_total`: `bajas` avisa desde 1 (severidad alta); el resto, desde 50 en 5 minutos (media). 50 es provisorio. La regla cuenta también la serie que nace, como `TareaEnRevision`.
7. **Umbrales.** D08 no está decidida y la planilla de límites está vacía. No se cambian los valores actuales salvo que una medición lo justifique; el motivo queda escrito.
8. **Manual.** La guía propia solo dice detectar, decidir y volver. Los pasos de la planilla se enlazan a `docs/operacion/` cuando se una el PR 57; hasta entonces, a `knowledge-base/13`.

9. **Cambios fuera de zona que aparecieron al implementar.** `infra/pruebas/integral.sh`: la saturación de un nombre va directo a la API, porque por la entrada un origen ya no llega a 21. `alertas.sh`, `plazos.sh` y `simulador.mjs`: cubren las dos alertas nuevas.

## Risks / Trade-offs

- [Muchos visitantes detrás de una misma dirección reciben 429] → El ensayo comprueba 20 visitas juntas y la galería. También hay que medir las precargas de enlaces del catálogo, que pasan por la entrada; si chocan con el tope, se ajusta antes de seguir.
- [Un ataque repartido entre muchos orígenes] → No se frena acá. Queda anotado.
- [El ingreso en el navegador no se ensaya con Clerk real] → Se anota qué muestra `/ingresar` sin Clerk. Si queda en blanco, es un seguimiento de la web.
- [La conciliación de la web necesita una sesión de navegador] → El ensayo prueba la API; la web queda cubierta por sus pruebas actuales.
- [Mapa y ingreso no tienen alerta] → La detección es de una persona. Se informa como hueco.

## UI Mockups

Decision: no (no UI), 2026-12-30.
