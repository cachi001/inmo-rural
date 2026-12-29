# aislamiento-agencias Specification

## Purpose

Impedir que una agencia vea o modifique datos de otra, aunque la aplicación se equivoque.

## Requirements

### Requirement: Filas limitadas a la agencia de la transacción
Con una agencia fijada, la base MUST limitar toda lectura y escritura de datos de agencia a esa agencia.

#### Scenario: Consulta sin filtro
- **WHEN** la API consulta una tabla de agencia sin filtrar, con la agencia A fijada
- **THEN** recibe solo filas de A

#### Scenario: Escritura en otra agencia
- **WHEN** intenta crear o mover una fila a la agencia B con A fijada
- **THEN** la base la rechaza y no queda ningún cambio

#### Scenario: Misma referencia en dos agencias
- **WHEN** A y B tienen una oferta con la misma referencia
- **THEN** cada una obtiene solo la propia

### Requirement: Sin agencia no hay datos de agencia
Sin una agencia fijada, la base MUST NOT devolver ni aceptar datos comerciales.

#### Scenario: Olvido de la agencia
- **WHEN** la API consulta ofertas sin haber fijado una agencia
- **THEN** recibe cero filas

#### Scenario: Conexión reutilizada
- **WHEN** una conexión que trabajó para A vuelve a usarse, tras confirmar o tras un error
- **THEN** no conserva la agencia ni la persona anteriores

### Requirement: Vínculos propios antes de elegir agencia
Una persona identificada y sin agencia fijada SHALL poder leer solo sus vínculos activos y las agencias activas a las que corresponden.

#### Scenario: Persona con dos agencias
- **WHEN** una persona con vínculo activo en A y revocado en B consulta sus vínculos
- **THEN** obtiene solo el de A

#### Scenario: Agencia ya elegida
- **WHEN** esa persona fija la agencia A
- **THEN** deja de ver sus vínculos con otras agencias

### Requirement: Agencia por dirección web
La base SHALL resolver un `slug` exacto de una agencia activa y MUST NOT permitir listar agencias sin sesión.

#### Scenario: Agencia suspendida o inexistente
- **WHEN** se consulta el `slug` de una agencia suspendida o uno que no existe
- **THEN** los dos casos devuelven el mismo resultado vacío

### Requirement: Plataforma sin acceso a la cartera
El usuario de plataforma SHALL poder resolver solicitudes, dar de alta una agencia con su primer encargado, listar las agencias con sus datos de contacto, su encargado inicial y su estado, y cambiar su estado. MUST NOT leer inmuebles, ofertas, revisiones ni el equipo.

#### Scenario: Consulta de la cartera
- **WHEN** el usuario de plataforma consulta ofertas
- **THEN** la base rechaza la consulta por falta de permiso

#### Scenario: Lista de agencias
- **WHEN** la administración pide las agencias
- **THEN** recibe nombre, dirección web, localidad, WhatsApp, correo, encargado inicial, estado y si su acceso está pendiente, sin equipo ni cartera

### Requirement: Personas visibles solo por vínculo
La base SHALL mostrar a cada persona su registro y, con una agencia fijada, además el de quienes tienen o tuvieron vínculo con ella.

#### Scenario: Persona de otra agencia
- **WHEN** la API consulta personas con la agencia A fijada
- **THEN** no recibe a quien nunca tuvo vínculo con A

#### Scenario: Vínculo revocado
- **WHEN** una persona tuvo un vínculo con A que se revocó
- **THEN** A sigue viendo su registro

### Requirement: Persona por su identidad
La API y plataforma SHALL obtener el identificador de una persona a partir de su emisor y sujeto exactos, sin poder listar personas.

#### Scenario: Inicio de sesión
- **WHEN** la API consulta una identidad registrada, sin agencia fijada
- **THEN** recibe solo su identificador

#### Scenario: Responsable ya registrado
- **WHEN** plataforma da de alta una agencia con una persona que ya existe
- **THEN** la vincula sin duplicarla ni leer sus datos

### Requirement: Usuarios sin privilegios de más
La API, el trabajador y plataforma MUST usar usuarios que no sean dueños de las tablas ni puedan saltear la seguridad por fila o cambiar el esquema.

#### Scenario: Intento de desactivar la protección
- **WHEN** el usuario de la API intenta modificar una tabla o desactivar su seguridad
- **THEN** la base lo rechaza

#### Scenario: Tabla nueva sin protección
- **WHEN** una migración agrega una tabla sin seguridad por fila forzada
- **THEN** los controles fallan y la nombran

### Requirement: Cada servicio con su propia clave
Cada servicio MUST recibir solo la clave de su usuario.

#### Scenario: Clave ajena
- **WHEN** se buscan claves dentro del contenedor de la API o del trabajador
- **THEN** no está la del superusuario ni la de migraciones

### Requirement: Actividad inalterable
La API SHALL poder agregar actividad y MUST NOT modificarla ni borrarla.

#### Scenario: Corrección de un registro
- **WHEN** el usuario de la API intenta cambiar o borrar una actividad
- **THEN** la base lo rechaza

### Requirement: Solicitudes reservadas a la plataforma
La base SHALL permitir a la API agregar solicitudes de alta y MUST NOT permitirle leerlas ni cambiarlas.

#### Scenario: Lectura desde la API
- **WHEN** el usuario de la API consulta las solicitudes, con o sin agencia fijada
- **THEN** la base lo rechaza

### Requirement: Accesos temporales por agencia
La base SHALL mostrar a una agencia solo los accesos temporales que emitió, y a cada persona solo el suyo. Una agencia MUST NOT emitirlos para quien no tiene vínculo con ella.

#### Scenario: Persona ajena
- **WHEN** una agencia emite un acceso para alguien que no es de su equipo
- **THEN** la base lo rechaza

#### Scenario: Acceso vencido
- **WHEN** la persona intenta quitar su acceso después del vencimiento
- **THEN** la base no lo quita

### Requirement: Comandos de plataforma
El usuario de plataforma MUST ver solo los comandos de la persona que administra.

#### Scenario: Comando de una inmobiliaria
- **WHEN** consulta los comandos de una agencia
- **THEN** no recibe los de su equipo
