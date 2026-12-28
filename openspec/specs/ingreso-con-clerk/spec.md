# ingreso-con-clerk Specification

## Purpose

Saber con certeza quién hace un pedido privado.

## Requirements

### Requirement: Token verificado
La API MUST aceptar un pedido privado solo con un token cuya firma, emisor, vencimiento y origen autorizado sean correctos.

#### Scenario: Token válido
- **WHEN** llega un token vigente de la instancia configurada
- **THEN** la API identifica a la persona

#### Scenario: Token inválido
- **WHEN** el token falta, está vencido, tiene otra firma, otro emisor u otro origen
- **THEN** responde 401 y no consulta datos

### Requirement: Segundo factor configurable
La API MUST poder exigir segundo factor en las acciones de responsable mediante configuración, y esa exigencia MUST estar apagada mientras siga sin decidirse.

#### Scenario: Apagado
- **WHEN** un responsable sin segundo factor intenta una acción permitida
- **THEN** la API la acepta

#### Scenario: Encendido
- **WHEN** la configuración lo exige y la sesión no lo verificó
- **THEN** responde 403, aunque el vínculo esté activo

### Requirement: Sesión propia
`GET /api/v1/me` MUST devolver solo la persona de la sesión, sus vínculos activos y si tiene una contraseña temporal pendiente o vencida.

#### Scenario: Persona con dos agencias
- **WHEN** consulta su sesión
- **THEN** recibe los dos accesos, cada uno con su perfil

#### Scenario: Identidad desconocida
- **WHEN** el token es válido y no corresponde a ninguna persona
- **THEN** responde 403 y no crea nada

#### Scenario: Persona sin vínculos activos
- **WHEN** consulta su sesión
- **THEN** recibe la lista vacía y la web muestra «sin acceso»

#### Scenario: Contraseña temporal pendiente
- **WHEN** consulta su sesión sin haberla cambiado
- **THEN** la respuesta lo indica y la web lleva a elegir una contraseña propia

### Requirement: Claves fuera del repositorio
Las claves de Clerk MUST leerse como secretos y no aparecer en el repositorio, las imágenes ni los registros.

#### Scenario: Falta una clave
- **WHEN** un servicio arranca sin ella
- **THEN** se detiene y nombra cuál falta, sin mostrar valores
