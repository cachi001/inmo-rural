# Actores y roles

| Sigla | Perfil | Quién es | Puede |
|---|---|---|---|
| R | Encargado | Quien administra la inmobiliaria, sea o no su dueño; puede tener varias | Todo en las suyas: usuarios, aprobar, publicar, retirar, cerrar ventas e importes privados |
| O | Vendedor | Quien atiende y vende; es el perfil por defecto | Cargar, enviar a revisión, responder consultas y reservar |
| C | Colaborador | Asistente de la inmobiliaria | Ver las propiedades con sus precios y cargar borradores, fotos y contorno; no envía a revisión, no responde, no reserva ni vende |
| V | Visitante | Sin cuenta | Ver datos publicados |
| P | Administrador | InmoRural | Aprobar, rechazar y suspender inmobiliarias y ocultar publicaciones con motivo; no carga ni vende propiedades, ni ve precios mínimos, ventas o clientes |

- Los permisos son del perfil y valen para toda la inmobiliaria: no se asigna propiedad por propiedad.
- Una persona puede tener un perfil distinto en cada inmobiliaria.
- Cada acción comprueba agencia activa y vínculo activo. Una revocación rige en la solicitud siguiente.
- Un encargado no puede quitar al último encargado.
- Segundo factor para P y R (M8): apagado por decisión; se activa antes de cargar datos de personas reales. La API ya sabe exigirlo a encargados y administradores. Ver [09](09_decisiones_y_supuestos.md) y [10](10_preguntas_abiertas.md).

## Rutas públicas

Solo las tres de catálogo, E04_01 a E04_03, en agencias habilitadas.

Detalle: [matriz de permisos](../Definitiva/anexos/permisos.csv).

La matriz que se aplica está en `apps/api/inmorural_api/auth/matriz.py`: las columnas R y O del anexo y la lista propia del colaborador (M13).
