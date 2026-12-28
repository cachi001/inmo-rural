# Sistema de diseño

Mode: system-and-mockups
Mobile: responsive
Revision: 4
Approval: pending

Revisión 4: cambia solo el nombre del producto a InmoRural, pedido por el usuario el 2026-12-27. Colores, tipografía, medidas, logo y componentes son los de la revisión 3, aprobada el 2026-12-26. Falta que el usuario apruebe la revisión 4. Capturas afectadas: `previews/componentes-*.png`.

Fuentes: [pantallas](../knowledge-base/12_pantallas_y_navegacion.md), [flujos](../knowledge-base/07_flujos_principales.md). Sin logo ni colores previos.

| Archivo | Para qué |
|---|---|
| [brand.md](brand.md) | Marca y tono |
| [tokens.css](tokens.css) | Colores, tipografía, medidas y movimiento |
| [components.html](components.html) | Componentes y estados |
| [mockups/index.html](mockups/index.html) | Maquetas navegables |
| [previews/](previews/) | Capturas |

## Mapa de navegación

| Perfil | Entrada | Pestañas |
|---|---|---|
| Responsable | Cartera | Cartera, Por aprobar, Canales, Agencia |
| Operador | Cartera | Cartera, Borradores, Canales |
| Visitante | Catálogo | Sin pestañas |
| Plataforma | Agencias | Agencias |
| Persona invitada | Ingreso | Sin pestañas |

Aprobado como base: un vistazo del sistema que se mejora durante el desarrollo. Las maquetas no son el detalle final de cada pantalla; cada cambio visual lleva la suya.

## Pendiente (TBD)

- Logo y color definitivos.
- Confirmar contra el modelo de datos los datos de ejemplo de las tarjetas.

## Cómo reemplazar

Nombre: `brand.js`. Logo: `assets/logo.svg`. Colores y medidas: `tokens.css`. Después se regenera `mockups/index.html` y se sube `Revision`.
