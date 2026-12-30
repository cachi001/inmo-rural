# Design

## Context

`catalogo_publico` (`0015`, rehecha por la `0016` de C-13) es SQL, `STABLE` y `SECURITY DEFINER`, de `inmorural_funciones`. Arma tres pasos: `elegidas`, `filtradas` y `pagina`. La usan solo E04_01 y la web, que hace dos pedidos por visita: `limite=1` y la página.

### Qué se midió

El 2026-12-29, en una base temporal con las migraciones de C-13 (hasta `0016`), PostgreSQL 18 con PostGIS 3.6 y Docker con 4 procesadores. Datos inventados: 20.000, 2.000 y 100 ofertas, la mitad publicada. Mediana de 12 pedidos, con los datos en memoria y sin pasar por la API:

| Pedido, con 10.000 publicadas | Hoy | Con índices, misma función | Propuesta |
|---|---|---|---|
| Primera página | 111 ms | 112 ms | 1,9 ms |
| `limite=1` | 133 ms | 111 ms | 1,6 ms |
| Zona «cordoba» | 128 ms | 121 ms | 4,8 ms |
| Campo de más de 50 ha con tope en USD | 98 ms | 119 ms | 4,6 ms |
| Ventana chica | 112 ms | 111 ms | 35 ms |
| Página cerca del final | 148 ms | 145 ms | 5,5 ms |

- Zona sin coincidencias, con la propuesta: 37 ms. Es el caso que igual recorre todo.
- Primera página con dos conexiones a la vez, las que tiene el grupo público: de 12 a 582 pedidos por segundo.
- Con 1.000 publicadas, la primera página pasa de 10 a 2 ms. La ventana no mejora: de 8 a 15 ms.
- La función nueva y la actual dieron lo mismo en 509 páginas, salvo `sin_punto` sin ventana: con todos los filtros, ventanas y cursor, fechas iguales y permisos vigentes, vencidos, por empezar y faltantes. Los revocados se probaron después, en `test_catalogo_velocidad.py`.

Son tiempos de la base sola: no prueban el objetivo, que se mide en la API con el ensayo. Ese resultado está en [la entrega](../../../knowledge-base/entrega/C-18b.md).

### Por qué los índices solos no sirven

1. `filtradas` se usa dos veces, para la página y para contar `sin_punto`. PostgreSQL la guarda entera antes de elegir 25.
2. La cuenta de `sin_punto` recorre todo lo que cumple los filtros.
3. La agencia entra por una unión, y así el orden del índice no se aprovecha.
4. `clock_timestamp()`, que trae C-13 para el vencimiento del permiso, es volátil y obliga a guardar `elegidas` aunque se pida lo contrario. Con ella, la misma consulta reescrita tarda 92 ms en lugar de 1,9.

## Goals / Non-Goals

**Goals:** cumplir el objetivo provisorio con dos inmobiliarias desiguales; que una página de la lista, sin ventana y con coincidencias, cueste según su tamaño y no según la cartera; demostrar que las bajas no salen; dejar un ensayo repetible.

**Non-Goals:** cupos y prioridad de las bajas (C-18c); caché; cambiar la web, los filtros o el orden; índices para buscar texto.

## Decisions

1. **Índice de la lista:** `oferta (agencia_id, creado_en DESC, id DESC) WHERE visibilidad = 'publicada' AND disponibilidad = 'disponible'`. Coincide con el orden y el cursor. Sin él, la primera página tarda 44 ms (medido en una variante que nunca cuenta `sin_punto`).
2. **Índice espacial:** GiST sobre `ubicacion (punto_publico) WHERE precision <> 'exacta' AND punto_publico IS NOT NULL`. Sin él, la ventana tarda 80 ms en lugar de 35. No lleva la agencia: haría falta la extensión `btree_gist`, y con dos inmobiliarias no se justifica.
3. **Reescribir la función con la misma firma.** `NOT MATERIALIZED` en los pasos intermedios, la agencia como subconsulta y `statement_timestamp()` en lugar de `clock_timestamp()`. Esa hora queda fija al empezar la consulta. Un permiso que vence mientras corre la consulta se corta en el pedido siguiente. Las demás funciones de C-13 no se tocan. Lleva `SET plan_cache_mode = force_custom_plan`, como la variante medida: casi todas las condiciones son «si el filtro vino», y las conexiones duran mucho. Sin esa opción los tiempos fueron parecidos, así que es una precaución.
4. **`sin_punto` solo con ventana.** Alternativa descartada: contarlas siempre deja la primera página en 32 ms y vuelve a crecer con la cartera. Sin ventana, la función devuelve 0 y nunca NULL, porque la API anterior la sigue leyendo durante la entrega y espera un entero. La API nueva omite el campo cuando no hay `bbox`, sin mirar el valor: con ventana, 0 es una cuenta válida.
5. **Sin índices por zona, precio o superficie.** La zona se busca por parte del texto y sin tildes. Con el recorrido en orden, los filtros medidos tardan menos de 5 ms y el peor caso, 37 ms.
6. **Migración:** `down_revision` es la última de `develop` al empezar, hoy prevista la `0016`. El migrador no es dueño de la función: la quita con `SET ROLE inmorural_funciones`, la crea, da los permisos y cambia el dueño, igual que la `0016`. Los índices se crean dentro de la transacción: bloquean las escrituras mientras se arman, y con el volumen del piloto es breve. Pesan 648 y 872 kB con 22.100 ofertas. La bajada quita los índices y repone la función anterior.
7. **Ensayo de carga:** un script en `apps/api/pruebas/db/`, fuera de las pruebas de cada PR, contra la API real y una base descartable. Son 20 usuarios con 1 segundo de pausa entre páginas, dos pedidos por página como la web y unos 60 segundos. Los visitantes entran repartidos en el primer segundo; con `--juntos`, todos en el mismo instante. En las pruebas comunes se comprueba el plan, no el tiempo, para que no fallen según la máquina.
8. **Respuestas de movimientos anteriores (PR41):** la web navega con páginas completas, sin pedidos propios del navegador, y el navegador descarta la navegación anterior. No hace falta código; se comprueba en el recorrido.

## Risks / Trade-offs

- [El grupo público admite 12 pedidos a la vez, 2 en curso y 10 en espera] → 20 pedidos en el mismo instante dan 429 aunque cada uno sea rápido. El ensayo lo mide. Si supera el 1 %, se frena y se decide junto con C-18c; esta ficha no cambia esos números.
- [Un índice más por escritura] → El ensayo de la verificación mide publicar y ocultar antes y después, contra el objetivo de 1,5 s.
- [El plan puede cambiar con otra cartera] → La prueba de planes usa una inmobiliaria grande y una chica, con las estadísticas actualizadas.
- [C-11b también prevé cambiar `catalogo_publico`] → Quien entre segundo rehace la función sobre la del otro.
- [C-13 cambia en su revisión] → No se programa hasta que esté en `develop`, y se vuelve a medir.

## UI Mockups

- Decision: no (no UI), 2026-12-29

## Aprobación

Propuesta aprobada por `m7` el 2026-12-29, con sus cinco puntos: índices y consulta reescrita, `sin_punto` solo con ventana, el tiempo como requisito, el volumen del ensayo y esperar a que C-13 esté en `develop`.
