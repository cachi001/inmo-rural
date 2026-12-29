# Spec Delta

## MODIFIED Requirements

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
