# Design

Alcance y modo aprobados por Matías (`m3`) el 2026-12-29. Propuesta aprobada por `m3` ese mismo día. Gobernanza ALTO.

## Context

Hoy `Grupo` (`packages/comun`) cuenta lugares sin mirar la inmobiliaria, y la espera ocurre dentro de un hilo, al pedir la conexión. Las rutas son sincrónicas y comparten los 40 hilos del servidor.

| Hecho | Cómo se sabe |
|---|---|
| Con 42 pedidos esperando, uno que no usa la base pasó de 3 a 1.720 ms; con 30 no cambió | Ensayo aislado del mecanismo, 2026-12-29, sin la API ni la base |
| La cola de fotos públicas admite 42 | `db/grupos.py`: 2 conexiones y 40 en espera |
| Una baja abre dos transacciones de lectura para el permiso y una de escritura | `auth/dependencias.py`, `visibilidad/rutas.py` |
| Una carga de foto espera hasta 10 s con un hilo tomado, sin máximo de cargas en espera | `fotos/rutas.py`, `_reconocer` |
| Con 20 visitas juntas, 15 segundos dan 1,7 % de 429 | [C-18b](../../../knowledge-base/entrega/C-18b.md) |

Reproducido en la API real el 2026-12-29: con 45 fotos lentas, una baja no terminó en 8 segundos.

## Goals / Non-Goals

**Goals:** que las garantías no dependan de que las consultas sean rápidas; mantener el total de conexiones; un solo lugar donde se definen los números.

**Non-Goals:** repartir entre varias réplicas (hay una; dos conviven solo durante una entrega, y cada una cuenta por su lado); dar prioridades configurables por inmobiliaria.

## Decisions

1. **Turno antes del hilo.** `limites/` guarda, en memoria del proceso, los pedidos en curso y en espera de cada tipo. La espera es asincrónica y no ocupa hilos. Alternativas descartadas: subir la cantidad de hilos corre el problema sin resolverlo; `max_concurrency` de FastAPI espera sin hilo, pero no separa por inmobiliaria ni limita la cola o el plazo; Redis agrega un servicio que con una réplica no hace falta.
2. **Pedidos simultáneos, no por minuto.** Protege la capacidad sin frenar a quien navega rápido.
3. **Reparto.** Por réplica, provisorio hasta medir en el servidor definitivo:

| Tipo | Conexiones, hoy → propuesta | En curso (por inmobiliaria) | En espera (por inmobiliaria) | Plazo |
|---|---|---|---|---|
| Catálogo y ficha | 2 → 2 | 2 (1) | 40 (20) | 2 s |
| Fotos públicas | comparten las 2 → 1 | 4 (2) | 60 (30) | 5 s |
| Lecturas del panel | 5 → 4 | 4 (2) | 120 (60) | 5 s |
| Guardados | 3 → 2 | 2 (1) | 20 (10) | 2 s |
| Bajas, reservas, cierres y permiso de fotos | — → 1 | 1 | 20 (10) | 2 s |
| Control de estado | 1 → 1 | — | — | — |
| **Total** | **11 → 11** | | | |

   Las fotos admiten más pedidos en curso que conexiones porque casi todo el tiempo es la lectura del almacén. Los 30 lugares de espera por inmobiliaria son una galería entera (RN14).
4. **Cada tipo usa solo sus conexiones, permiso incluido.** `exigir(operacion)` toma el tipo de la operación. Así una lectura lenta no retiene el permiso de una baja.
5. **Turnos alternados.** Al liberarse un lugar pasa la inmobiliaria que menos tiene en curso y, a igualdad, la que hace más que no pasa. Sin esto, 10 bajas de A demoran todas la primera de B.
6. **E02_13 entera va a la capacidad reservada**, incluso `mostrar`: la acción viene en el cuerpo y el turno se toma antes de leerlo. Los cierres (E05_04) y el permiso de una foto (E07_05) también: una propiedad publicada y disponible se cierra sin reservarla antes, y una foto revocada sigue a la vista hasta que se guarda el cambio. La liberación de una reserva sigue en guardados: rechazarla no deja nada publicado de más.
7. **A quién se cuenta.** En lo público, la dirección web pedida. En el panel, la inmobiliaria de la ruta, recién con la sesión verificada (no usa la base). Una persona ocupa como máximo la mitad del cupo de una inmobiliaria: sin eso, alguien de B podría agotar el de A con pedidos que terminan en 404.
8. **Cargas de fotos.** Hasta 10 a la vez, 5 por inmobiliaria, contadas antes de recibir el archivo: acota también la memoria. El análisis sigue de a uno, con plazo de 10 s y turnos alternados. Los pasos con la base usan el cupo de guardados.
9. **El turno termina antes de enviar la respuesta**, para que una conexión lenta del visitante no lo retenga.
10. **NGINX:** 100 pedidos simultáneos por dirección de origen, con el mismo 429 del contrato. Es un control grueso: una oficina entera comparte dirección y una galería pide 30.
11. **`Grupo` se conserva** como segunda barrera: si un módulo nuevo olvida declarar su tipo, sigue acotado. Una prueba recorre las rutas y falla si alguna que usa la base no lo declara.
12. **El contador sale del registro**, como los demás de C-22a: la API anota el rechazo con su tipo y el colector lo cuenta. La lista de campos permitidos suma solo ese. La alerta y su umbral quedan para C-22b.

## Cambios al programar

Posteriores a la aprobación de la propuesta. Los cuatro primeros, confirmados por `m3` el 2026-12-29.

1. **Lecturas del panel: 120 en espera y 5 s**, en vez de 40 y 2 s. Una persona abre en el panel una galería de 30 fotos, y con 40 le tocaban 11 lugares.
2. **Altas y contraseñas, tipo propio.** Esperan a Clerk y ya iban de a una. Dentro de los guardados, un Clerk lento ocupaba el único lugar de esa inmobiliaria.
3. **Plataforma, tipo propio**, para lo que hace el administrador sin una inmobiliaria de por medio.
4. **Las rutas no declaran su tipo.** Sale de una tabla por operación y, si no figura, del método. El turno se agrega solo al registrar cada módulo, así que no se puede olvidar. La prueba de la decisión 11 comprueba eso.
5. **Cierres y permiso de fotos, con las bajas.** Lo sumó `m2` en la revisión del PR 54: la propuesta los dejaba en guardados (decisión 6).

## Risks / Trade-offs

- [Una inmobiliaria sola usa la mitad de las conexiones aunque la otra mitad esté libre] → Es lo que garantiza lugar a la otra. El ensayo de C-18b mide si sigue cumpliendo los 800 ms.
- [Menos conexiones para lecturas y guardados] → Se mide el p95 del panel antes y después. Si empeora fuera del objetivo, se frena y se decide.
- [Tres inmobiliarias saturadas a la vez agotan un tipo] → El piloto tiene dos. Las bajas quedan aparte igual.
- [Muchas direcciones web inventadas ocupan lugares del catálogo] → Siguen dentro del máximo total, pero NGINX no lo evita: admite 100 pedidos por origen y el catálogo tiene 42 lugares, así que un solo origen puede llenarlo. Ajustar esos números queda para C-22b.
- [Un error al devolver el turno lo pierde] → Pruebas con excepción, cancelación y plazo vencido que comprueban que queda en cero.

## Migration Plan

Sin cambios en la base. Se vuelve atrás con la versión anterior de la API y de la entrada. El máximo de conexiones por usuario no cambia, así que las dos versiones conviven.

## UI Mockups

- `Decision: no (no UI)`, 2026-12-29
