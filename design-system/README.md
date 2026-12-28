# Sistema de diseño

Mode: system-and-mockups
Mobile: responsive
Revision: 5
Approval: approved (2026-12-27, by user)

Revisión 5: `tokens.css` toma los colores de las maquetas de ingreso que el usuario aprobó el 2026-12-27 y el producto se llama InmoRural. Las capturas `previews/componentes-*.png` son anteriores.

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
| Encargado | Cartera | Cartera, Por aprobar, Canales, Agencia |
| Vendedor | Cartera | Cartera, Borradores, Canales |
| Colaborador | Cartera | Cartera, Borradores |
| Visitante | Catálogo | Sin pestañas |
| Plataforma | Agencias | Agencias |
| Persona invitada | Ingreso | Sin pestañas |

Aprobado como base: un vistazo del sistema que se mejora durante el desarrollo. Las maquetas no son el detalle final de cada pantalla; cada cambio visual lleva la suya.

## Pendiente (TBD)

- Logo definitivo.
- Confirmar contra el modelo de datos los datos de ejemplo de las tarjetas.

## Cómo reemplazar

Nombre: `brand.js`. Logo: `assets/logo.svg`. Colores y medidas: `tokens.css`. Después se regenera `mockups/index.html` y se sube `Revision`.
