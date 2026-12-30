# conciliacion-de-bajas Specification

## Purpose

TBD - created by archiving change c-23-integral-recovery. Update Purpose after archive.

## Requirements

### Requirement: Cerrado hasta conciliar
En modo conciliación el sistema MUST NOT entregar catálogo, fichas, recorridos, fotos públicas ni respuestas para copiar.

#### Scenario: Visita pública
- **WHEN** alguien abre una ficha, un QR, un catálogo o una foto pública
- **THEN** recibe 503 con el aviso de sin servicio, sin datos de la propiedad

#### Scenario: Respuesta para copiar
- **WHEN** un vendedor prepara, lee o copia una respuesta
- **THEN** recibe 503 sin texto ni enlace

#### Scenario: Panel
- **WHEN** el encargado entra al panel
- **THEN** puede ocultar, retirar, reservar, revocar fotos y permisos, y quitar accesos

#### Scenario: Operación pública nueva
- **WHEN** se agrega una operación sin sesión que no está clasificada
- **THEN** una prueba falla

### Requirement: Lista de lo que quedaría habilitado
Quien opera el sistema MUST poder obtener, por inmobiliaria, todo lo que quedaría a la vista o con acceso.

#### Scenario: Dos inmobiliarias
- **WHEN** se genera la lista de una
- **THEN** incluye sus ofertas publicadas y ocultas, las fotos y ubicaciones exactas que podrían volver a verse sin otra aprobación, los miembros activos y las tareas pendientes
- **AND** nada de la otra

#### Scenario: Datos personales
- **WHEN** se genera la lista
- **THEN** queda solo en el servidor, con acceso de quien opera, y nada de ella pasa a registros, métricas o trazas

### Requirement: Accesos suspendidos antes de abrir el panel
Quien opera el sistema MUST suspender los accesos marcados como quitados antes de abrir el panel.

#### Scenario: Persona a la que se le había quitado el acceso
- **WHEN** la copia la trae activa y está marcada en la lista de accesos
- **THEN** queda suspendida antes de abrir el panel y nunca llega a verlo
- **AND** conserva su acceso en otra inmobiliaria donde no fue marcada

#### Scenario: Único encargado
- **WHEN** la persona marcada es el único encargado activo
- **THEN** el comando no la suspende, lo avisa y no se abre el panel hasta suspender la inmobiliaria

#### Scenario: Repetición
- **WHEN** el comando se corre dos veces con la misma lista
- **THEN** el resultado es el mismo y nadie se reactiva

### Requirement: Nada revocado vuelve
Una baja anterior a la falla y ausente de la copia MUST volver a cargarse antes de reabrir.

#### Scenario: Baja que la copia no tiene
- **WHEN** se recupera una copia anterior a un retiro, una reserva, una foto revocada, un permiso exacto retirado y un acceso quitado, y se concilian
- **THEN** al reabrir ninguno está a la vista ni tiene acceso
- **AND** cada carga tiene un autor y un solo efecto

#### Scenario: Respuestas anteriores a la baja
- **WHEN** su autor lee, después de reabrir, una respuesta preparada y otra habilitada antes de la baja
- **THEN** ambas figuran caducadas, sin texto ni enlace
- **AND** copiarlas da 409, con una clave nueva o con la anterior

### Requirement: No se reabre con diferencias
La reapertura MUST comparar las listas confirmadas con la base y rechazarse ante cualquier diferencia.

#### Scenario: Falta una confirmación
- **WHEN** un elemento visible no está confirmado
- **THEN** no se abre y se nombra cuál falta

#### Scenario: Baja anotada y sin cargar
- **WHEN** la lista dice que algo se dio de baja y en el sistema sigue habilitado, se vea hoy o no
- **THEN** no se abre

#### Scenario: Foto revocada de una propiedad que hoy no se ve
- **WHEN** la propiedad está reservada u oculta en la copia, o se reserva durante la conciliación
- **THEN** no se abre hasta revocar la foto
- **AND** al liberar o mostrar la propiedad después, la foto no se ve

#### Scenario: Algo cambió después de confirmar
- **WHEN** aparece un elemento visible que no estaba en la lista
- **THEN** no se abre hasta confirmarlo

#### Scenario: Una inmobiliaria no confirma
- **WHEN** una confirma todo y la otra no
- **THEN** la segunda se suspende y la primera puede abrir
