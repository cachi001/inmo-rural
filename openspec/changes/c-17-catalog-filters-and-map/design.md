# Design

## Context

E04_01 está en el contrato y en el cliente generado, pero nadie la publica. El usuario de la API no puede leer tablas sin una agencia en sesión: C-09 y C-10 resolvieron la ficha con funciones acotadas de la base (`ficha_publica_ubicada`, y desde C-16 `ficha_publica_completa`). C-10 dejó el mapa con Argenmap, habilitado solo en las páginas con sesión.

## Goals / Non-Goals

**Goals:** una sola consulta para lista y mapa, con los filtros resueltos en la base.

**Non-Goals:** índices nuevos y medición de tiempos (C-18b), agrupar puntos y buscar al mover el mapa.

## Decisions

### Aprobadas (2026-12-29, por m3)

1. **Un catálogo por inmobiliaria, en `/<inmobiliaria>`.** Es lo que define el contrato. La maqueta de C-04 junta todas; eso pediría otra operación.
2. **Las reservadas no aparecen.** La maqueta de C-04 las muestra con precio, pero la API y la ficha pública no entregan datos comerciales de una reservada. Su enlace sigue mostrando el aviso.
3. **Se quitan «Ordenar» y el gráfico de precios** de la maqueta de C-04: el contrato no los tiene. El orden es de la más nueva a la más vieja.
4. **Se agregan operación, moneda, tope por hectárea y clase de superficie**, que la maqueta no tenía y las reglas piden.
5. **El tope por hectárea solo compara precios cargados por hectárea.** No se calcula a partir de un total (RN32: se excluyen las bases incompatibles). El tope total sí incluye los campos por hectárea, con el total calculado.
6. **El mapa muestra la página que se está viendo**, hasta 25 propiedades. Así lista y mapa siempre coinciden.
7. **Tarjetas sin foto** hasta C-11b.

### Técnicas

8. **Una función nueva en la base**, `catalogo_publico`, con los filtros como parámetros y las mismas columnas que `ficha_publica_completa`, para que una propiedad diga lo mismo en el catálogo y en la ficha. Sin filas, la agencia no existe (404); con una fila vacía, no hay resultados. Reemplaza a las dos funciones previstas: es una sola lectura y siempre informa `sin_punto`. Con `SECURITY DEFINER`, `search_path` fijo y permiso solo para `inmorural_api`. Se descartó filtrar en Python: obligaría a leer toda la cartera.
9. **La elegibilidad vive en `catalogo_publico`**: `publicada`, `disponible` y agencia activa. Cuando C-13 oculte o retire, el catálogo lo hereda sin cambios.
10. **La ubicación se une igual que en la ficha**: solo `punto_publico` y nunca una exacta. La ventana compara contra ese punto.
11. **El tope exacto se compara multiplicando**: `importe × ofrecida_m2 <= tope × 10.000`, sin dividir ni redondear. El exceso de rango sí usa el total redondeado, como `faltantes.total`.
12. **La zona se busca sin mayúsculas ni tildes** con `normalize` y `strpos`, sin extensión nueva y sin comodines. Se cambió `translate` por `normalize` porque también reconoce una tilde escrita como carácter aparte.
13. **El cursor lleva la referencia de la última oferta y una huella de los filtros**, no fechas ni identificadores internos. El orden es `oferta.creado_en` e `id`, que no cambian. C-18b cubre los índices y la prueba de volumen.
14. **Los filtros son un formulario GET** que resuelve el servidor: funciona sin JavaScript y se comparte. La web convierte hectáreas a m² y valida antes de llamar a la API.
15. **El nombre de la inmobiliaria sale de los resultados.** Si no hay ninguno, la web pide una oferta sin filtros: así sabe el nombre y distingue «sin resultados» de «sin propiedades».
16. **Un componente de mapa propio en `catalogo/`**, que reutiliza `mapaBase.ts`. No se toca `ubicacion/Mapa.tsx`, que usan el panel y la ficha: ese marca puntos y este muestra varias propiedades.
17. **El dominio del mapa se habilita en el catálogo**, con la misma política que C-16 dejó en la ficha. Los enlaces a la ficha recargan la página para no arrastrar la política de una a otra.
18. **`proxy.ts` responde 503** si la API no contesta, igual que con la ficha, y con la misma página. Si la falla llega después de esa consulta, avisa `error.tsx`.

## Risks / Trade-offs

- **El grupo de lectura pública tiene 2 conexiones** y el catálogo hace dos pedidos por visita → el exceso ya da 429 sin afectar al panel. C-18b mide y C-18c pone los límites.
- **Sin índices propios, la búsqueda recorre las ofertas publicadas de la agencia** → alcanza para el piloto; C-18b lo mide con volumen.
- **Varias migraciones a la vez** (C-13 y C-15) → esta es la `0015`, porque C-16 unió antes la `0013` y C-15 la `0014`; quien une segundo renumera.
- **El IGN recibe la dirección de internet del visitante y la zona que mira**, no la página → igual que en C-16. El mapa se carga recién al elegir esa vista.
- **Dos propiedades en la misma zona se superponen en el mapa** → la lista las muestra a las dos.

## Migration Plan

La migración solo agrega una función y el permiso de leer `oferta.creado_en`: la API anterior sigue andando durante la entrega. Para volver atrás se quita la función después de volver la API.

## UI Mockups

- Design system revision: 7
- Decision: yes (2026-12-29)
- Mockups: [mockups/](mockups/README.md)
- Approval: approved (2026-12-29, by user)
- Preview: rendered (2026-12-29, `mockups/previews/`, 390x844 y 1440x900)
- Visual verify: differences (2026-12-29, `mockups/verify/`)
- Referencia: [maquetas de C-04](../archive/2026-12-27-c-04-auth-clerk-authz/mockups/index.html), pantalla `catalogo`

### Comparación con la maqueta

Se revisaron las diez pantallas en 390 y 1440 de ancho, con la web compilada y la API y PostGIS reales. Sin desbordes ni errores de consola, salvo el 404 esperado de la inmobiliaria que no existe. No hay diferencias graves ni medianas; quedan estas, menores:

| Pantalla | Maqueta | Aplicación |
|---|---|---|
| Sin servicio | Barra con dibujo del logo y «Ingresar», letra Figtree | Solo el nombre y la letra del sistema: el proxy la arma sin los archivos de la web |
| Filtro mal cargado | «Corregí la superficie…» | «Corregí lo que está marcado…», porque sirve para cualquier campo |
| Mapa caído | Sin nota debajo | Queda la nota de las zonas aproximadas |
| Referencias | LA-024 | la-024, como en la ficha pública |

## Open Questions

- Respuesta del IGN sobre el uso comercial del mapa. No frena la construcción.
