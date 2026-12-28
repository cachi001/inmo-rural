## Context

C-04 dejó la matriz de permisos y la sesión propia. No había identidad de plataforma.

## Decisions

- Los perfiles se guardan como `dueno`, `vendedor` y `colaborador`; la migración convierte los existentes.
- Los permisos son del perfil y valen para toda la agencia; no hay asignación por propiedad.
- La administración es una tabla aparte que la API no puede leer ni escribir: solo pregunta por una persona con `es_administrador`.
- La cuenta se registra en cada arranque con el usuario de migraciones; el usuario de Clerk se crea al cargar las claves, sin contraseña.

## Risks / Trade-offs

- El correo de administración por defecto es de prueba (`+clerk_test`, código fijo) → para uso real se define `INMORURAL_ADMIN_CORREO`.
- El segundo factor sigue apagado por decisión → se activa antes de cargar datos de personas reales.

## UI Mockups

- Design system revision: 5
- Decision: no (la única pantalla nueva es un aviso en la tarjeta ya aprobada de ingreso)
