# Actores y roles

## Límite del permiso de publicación

La tabla de perfiles describe capacidades generales. Para autorizar una acción se consulta la matriz de la API en la agencia activa. El colaborador puede preparar el borrador y ayudar con las fotos. El pedido de difusión en la candidata sigue la operación E02_12, reservada al encargado y al vendedor con acciones limitadas.

Cambiar el perfil en la maqueta solo ilustra el recorrido. La autorización real se comprueba con una membresía habilitada de la agencia en un entorno de ensayo.

[Estado y fuentes al 02/01/2027](../docs/actualizacion/estado.md) · [Comparar versiones](../docs/actualizacion/versiones.md)

| Sigla | Perfil | Quién es | Puede |
|---|---|---|---|
| R | Encargado | Quien administra la inmobiliaria, sea o no su dueño; puede tener varias | Todo en las suyas: usuarios, aprobar, publicar, retirar, cerrar ventas e importes privados |
| O | Vendedor | Quien atiende y vende; es el perfil por defecto | Cargar, enviar a revisión, responder consultas y reservar |
| C | Colaborador | Asistente de la inmobiliaria | Ver las propiedades con sus precios y cargar borradores, fotos y contorno; no envía a revisión, no responde, no reserva ni vende |
| V | Visitante | Sin cuenta | Ver datos publicados |
| P | Administrador | InmoRural | Aprobar, rechazar y suspender inmobiliarias; no carga ni vende propiedades, ni ve precios mínimos, ventas o clientes |

- Los permisos son del perfil y valen para toda la inmobiliaria: no se asigna propiedad por propiedad.
- Una persona puede tener un perfil distinto en cada inmobiliaria.
- Cada acción comprueba agencia activa y vínculo activo. Una revocación rige en la solicitud siguiente.
- Un encargado no puede quitar al último encargado.
- Segundo factor para P y R (M8): apagado por decisión; se activa antes de cargar datos de personas reales. La API ya sabe exigirlo a encargados y administradores. Ver [09](09_decisiones_y_supuestos.md) y [10](10_preguntas_abiertas.md).

## Rutas públicas

El contrato declara seis operaciones sin sesión. Las consultas se limitan al contenido público permitido.

| Operación | Uso |
|---|---|
| E01_14 | Solicitar el alta de una inmobiliaria |
| E04_07 | Buscar entre inmobiliarias |
| E04_01 | Buscar dentro de una agencia |
| E04_02 | Abrir una ficha o QR |
| E04_08 | Consultar el recorrido y sus lotes |
| E04_03 | Descargar una imagen pública depurada |

Ocultar o retirar una publicación mediante E02_13 corresponde al encargado. El administrador de plataforma gestiona agencias. Consultá la [matriz que ejecuta la API](../apps/api/inmorural_api/auth/matriz.py).

Detalle: [matriz de permisos](../Definitiva/anexos/permisos.csv).

La matriz que se aplica está en `apps/api/inmorural_api/auth/matriz.py`: las columnas R y O del anexo y la lista propia del colaborador (M13).
