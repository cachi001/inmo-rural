# Actores y roles

| Sigla | Actor | Puede |
|---|---|---|
| R | Responsable de agencia | Gestionar vínculos, aprobar, rechazar, ocultar, retirar, liberar, cerrar, reofertar y ver importes privados |
| O | Operador | Cargar, enviar a revisión, reservar y preparar respuestas |
| S | Soporte asignado | Colaborar solo donde fue asignado; no prepara respuestas |
| V | Visitante | Ver datos publicados |
| U | Identidad autenticada | Consultar su identidad y aceptar su invitación |
| P | Plataforma | Dar de alta y suspender agencias; no accede a la cartera |

- No hay permisos heredados entre perfiles.
- Cada acción comprueba agencia activa y vínculo activo. Una revocación rige en la solicitud siguiente.
- R no puede quitar al último responsable.
- Segundo factor para P y R (M8): **TBD** con datos reales. Hoy está apagado; la API ya sabe exigirlo a quien actúa como R. Ver [09](09_decisiones_y_supuestos.md) y [10](10_preguntas_abiertas.md).

## Rutas públicas

Solo las tres de catálogo, E04_01 a E04_03, en agencias habilitadas.

Detalle: [matriz de permisos](../Definitiva/anexos/permisos.csv).
