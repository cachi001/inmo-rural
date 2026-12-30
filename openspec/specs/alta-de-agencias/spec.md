# alta-de-agencias Specification

## Purpose

Que una inmobiliaria real pueda empezar a usar InmoRural solo con la aprobación de la plataforma, y que la plataforma pueda frenarla cuando haga falta.

## Requirements

### Requirement: Solicitud pública de alta
Cualquier persona SHALL poder enviar una solicitud con los datos de la inmobiliaria y de su encargado, sin iniciar sesión ni elegir contraseña. La solicitud MUST NOT crear una inmobiliaria, una cuenta ni un permiso.

#### Scenario: Solicitud válida
- **WHEN** se envían nombre, provincia, localidad, WhatsApp, correo y dirección web propuesta de la inmobiliaria, y nombre y correo del encargado
- **THEN** queda pendiente y se confirma la recepción

#### Scenario: Datos inválidos
- **WHEN** falta un dato, sobra un campo o la localidad no es de la provincia elegida
- **THEN** responde 400, nombra el campo y no guarda nada

#### Scenario: Correo con una solicitud pendiente
- **WHEN** se envía otra solicitud con el mismo correo
- **THEN** la respuesta es igual a la de una solicitud nueva y no se crea otra

### Requirement: Dirección web propuesta
La solicitud SHALL llevar la dirección web que propone la inmobiliaria. MUST NOT reservarla: la plataforma la confirma o la cambia al aprobar.

#### Scenario: Dirección ya usada
- **WHEN** se propone una dirección que ya usa otra inmobiliaria
- **THEN** la solicitud se recibe igual y no se revela que está ocupada

### Requirement: Datos opcionales
La matrícula del corredor y la dirección de la oficina SHALL ser opcionales.

#### Scenario: Sin matrícula
- **WHEN** se envía la solicitud sin matrícula
- **THEN** se acepta y queda pendiente

### Requirement: Freno a los envíos repetidos
El sistema MUST limitar las solicitudes que acepta por origen en un período.

#### Scenario: Envíos en serie
- **WHEN** un mismo origen supera el límite
- **THEN** responde 429 y no guarda la solicitud

### Requirement: Revisión de solicitudes
Solo la plataforma SHALL poder ver y resolver solicitudes, y MUST quedar registrado quién y cuándo. Una rechazada SHALL poder aprobarse después; una aprobada es definitiva.

#### Scenario: Aprobación
- **WHEN** la plataforma aprueba una solicitud pendiente y confirma su dirección web
- **THEN** quedan creadas la inmobiliaria activa y su encargado activo, en una unidad

#### Scenario: Rechazo
- **WHEN** la plataforma la rechaza con motivo
- **THEN** queda rechazada, con el motivo guardado, y no se crea nada más

#### Scenario: Aprobar una rechazada
- **WHEN** la plataforma aprueba una solicitud que había rechazado
- **THEN** el resultado es el de una aprobación y se conserva el motivo del rechazo

#### Scenario: Rechazo sin motivo
- **WHEN** el motivo falta o tiene solo espacios
- **THEN** responde 400 y la solicitud sigue pendiente

#### Scenario: Dos resoluciones a la vez
- **WHEN** dos administradores resuelven la misma solicitud
- **THEN** vale una y la otra responde 409

#### Scenario: Dirección web ocupada
- **WHEN** la dirección elegida ya la usa otra inmobiliaria
- **THEN** responde 409 y la solicitud sigue pendiente

#### Scenario: Encargado de una inmobiliaria
- **WHEN** alguien que no administra la plataforma pide las solicitudes
- **THEN** responde 403

### Requirement: Alta manual
La plataforma SHALL poder registrar una inmobiliaria con su encargado sin una solicitud previa.

#### Scenario: Alta completa
- **WHEN** envía los datos de la inmobiliaria y del encargado
- **THEN** el resultado es el mismo que el de una solicitud aprobada

#### Scenario: Reintento
- **WHEN** repite el pedido con la misma clave de operación
- **THEN** no se duplica nada y la respuesta no vuelve a mostrar la contraseña

#### Scenario: Falla a mitad del alta
- **WHEN** el proveedor de identidad o la base fallan durante el alta
- **THEN** responde 503, no queda una inmobiliaria a medias y se puede reintentar

### Requirement: Suspensión y reactivación
La plataforma SHALL poder suspender y reactivar una inmobiliaria con motivo. La suspensión MUST regir desde el pedido siguiente.

#### Scenario: Suspensión
- **WHEN** se suspende una inmobiliaria
- **THEN** su equipo deja de operar en ella y conserva el acceso a sus otras inmobiliarias

#### Scenario: Reactivación sin encargado
- **WHEN** se reactiva una inmobiliaria sin encargado activo
- **THEN** responde 422 y sigue suspendida

#### Scenario: Versión vieja
- **WHEN** el estado cambió desde que se cargó la pantalla
- **THEN** responde 409 y no cambia nada

### Requirement: Datos de la inmobiliaria
El encargado SHALL poder editar nombre, WhatsApp, correo, provincia, localidad, dirección, matrícula y zona horaria. La dirección web MUST NOT cambiar.

#### Scenario: Edición
- **WHEN** el encargado guarda los cambios con la versión vigente
- **THEN** se ven en el pedido siguiente y queda registrado quién los hizo

#### Scenario: Vendedor o colaborador
- **WHEN** intentan editar los datos
- **THEN** responde 403

### Requirement: Identificadores reservados
El alta MUST rechazar como identificador de inmobiliaria el primer tramo de una página propia: `administracion`, `api`, `ingresar`, `lugares`, `nosotros`, `panel`, `propiedades`, `registrar`, `salud`, `sumar`.

#### Scenario: Nombre de una página
- **WHEN** se aprueba o registra una inmobiliaria con identificador `propiedades`
- **THEN** la API responde conflicto en el campo `slug`
