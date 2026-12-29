# Sistema de diseño

Mode: system-and-mockups
Mobile: responsive
Revision: 7
Approval: approved (2026-12-28, by user: pidió igualarlo a las maquetas y publicarlo)

Revisión 7 (C-12): vendida y alquilada tienen su propio color (`--done`, verde muy oscuro con letra blanca) y dejan de compartirlo con reservada, pedido y aprobado por Giuliano Espejo con la maqueta de C-12 el 2026-12-28. No cambia ninguna otra pantalla.

Revisión 6: `tokens.css`, `ui.css` y `components.html` toman los colores, la tipografía, las medidas y los componentes comunes de las maquetas de C-04. En `previews/` solo `componentes-*.png` es de esta revisión; las demás capturas son del diseño anterior y no sirven de referencia.

Fuentes: [pantallas](../knowledge-base/12_pantallas_y_navegacion.md), [flujos](../knowledge-base/07_flujos_principales.md). Sin logo ni colores previos.

| Archivo | Para qué |
|---|---|
| [brand.md](brand.md) | Marca y tono |
| [tokens.css](tokens.css) | Colores, tipografía, medidas y movimiento |
| [components.html](components.html) | Componentes y estados |
| [Maquetas de C-04](../openspec/changes/archive/2026-12-27-c-04-auth-clerk-authz/mockups/index.html) | Pantallas definitivas de toda la aplicación |
| [previews/](previews/) | Capturas |

## Qué manda

Las maquetas de C-04 definen cómo se ve cada pantalla (indicado por el usuario, 2026-12-28). Este sistema solo aporta los estilos comunes: si difiere de ellas, se corrige el sistema, no la maqueta.

## Mapa de navegación

| Perfil | Entrada | Pestañas |
|---|---|---|
| Encargado | Cartera | Cartera, Por aprobar, Canales, Agencia |
| Vendedor | Cartera | Cartera, Borradores, Canales |
| Colaborador | Cartera | Cartera, Borradores |
| Visitante | Catálogo | Sin pestañas |
| Plataforma | Agencias | Agencias |
| Persona invitada | Ingreso | Sin pestañas |

Aprobado como base: un vistazo del sistema que se mejora durante el desarrollo. Cada cambio visual lleva su maqueta, a partir de las de C-04.

## Pendiente (TBD)

- Logo definitivo.
- Confirmar contra el modelo de datos los datos de ejemplo de las tarjetas.

## Cómo reemplazar

Nombre: `brand.js`. Logo: `assets/logo.svg`. Colores y medidas: `tokens.css`. Después se sube `Revision`.
