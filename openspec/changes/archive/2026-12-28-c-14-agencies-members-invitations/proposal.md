# Propuesta

## Why

Hoy las inmobiliarias y sus usuarios solo existen por datos de ensayo: nadie puede pedir el alta, aprobarla ni sumar a su equipo. Los cambios M11 y M12 ya definieron cómo tiene que funcionar, y C-16 y C-25 lo necesitan.

## What Changes

- Una inmobiliaria envía una **solicitud de alta** pública, sin elegir contraseña. La plataforma la aprueba o la rechaza con motivo.
- La plataforma también registra una inmobiliaria a mano, y la suspende o reactiva con motivo.
- El encargado edita los datos de su inmobiliaria, suma personas, cambia perfiles, suspende y revoca. No se puede dejar una inmobiliaria sin encargado activo.
- Quien entra por primera vez usa una **contraseña temporal** y tiene que cambiarla antes de hacer otra cosa.
- **La contraseña temporal se muestra una sola vez** a quien da el alta, que se la pasa a la persona. El sistema no la guarda ni la envía.
- **Quien ya tiene cuenta** queda vinculado a la nueva inmobiliaria con la contraseña que ya usa.
- Provincia y localidad se eligen de listas de Georef guardadas en el proyecto.
- **BREAKING** El contacto único de la inmobiliaria se separa en WhatsApp y correo; se suman matrícula y dirección, opcionales.
- **BREAKING** Salen del contrato las operaciones de invitación (E01_06 a E01_10). `E01_02` recibe los datos del encargado en lugar de un identificador, y `/me` informa si falta cambiar la contraseña.

Fuera de alcance: segundo factor (sigue apagado), avisos por correo o WhatsApp, borrado de cuentas, y logo de la inmobiliaria.

## Capabilities

### New Capabilities
- `alta-de-agencias`: solicitud, aprobación, rechazo, alta manual, suspensión y datos de una inmobiliaria.
- `equipo-de-agencia`: sumar personas, perfiles, suspensión, revocación y protección del último encargado.
- `clave-temporal`: emisión, entrega, vencimiento y cambio obligatorio de la contraseña temporal.

### Modified Capabilities
- `aislamiento-agencias`: qué puede leer y escribir la plataforma, con las solicitudes y los datos de contacto de cada inmobiliaria.
- `ingreso-con-clerk`: la sesión propia informa la contraseña temporal pendiente.
- `modelo-base`: cantidad de tablas, campos y relaciones.
- `contrato-api`: cantidad de casos de contrato.

## Impact

- **Contrato:** `openapi.json`, `permisos.csv`, `casos-contrato.json` y cliente generado, en un pull request propio y anterior.
- **Base:** una migración nueva. C-06 agrega otra a la vez: quien une segundo renumera.
- **API:** módulo `agencias/`; cambios chicos en `auth/`, `db/` y el arranque.
- **Web:** módulo `agencias/`, solicitud pública y paso de cambio de contraseña en `ingreso/`.
- **Infraestructura:** la clave secreta de Clerk pasa a estar también en la API, un usuario de base para plataforma y un límite de pedidos en NGINX.
- **Fuera de la zona de la ficha:** `auth/`, `db/`, `ingreso/` e `infra/`. Se avisa al equipo antes de tocarlas.
- **Datos personales:** se guardan nombre y correo de quien pide el alta, además del WhatsApp y el correo de la inmobiliaria. Con datos inventados hasta cerrar DD-13.
