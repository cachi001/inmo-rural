# Ingreso y permisos (C-04)

## Why

Hoy no hay forma de saber quién pide algo. C-04 agrega el ingreso con Clerk y hace que la API autorice cada pedido privado según la agencia y el perfil. Clerk dice quién es la persona; qué puede hacer lo decide la API.

## What Changes

- Ingreso con correo y contraseña. El segundo factor queda **apagado** y su obligatoriedad con datos reales, **TBD**.
- La API valida el token de sesión sin llamar a Clerk en cada pedido.
- Un control único de autorización por agencia y por acción, para que lo use cualquier endpoint. Una baja local rige en el pedido siguiente.
- `GET /api/v1/me` (E01_01): la persona y sus vínculos activos.
- Pantallas de ingreso, elección de agencia y «sin acceso».
- Claves de Clerk como secretos, y un comando que vincula un usuario de Clerk con una persona inventada.

## Capabilities

### New Capabilities
- `ingreso-con-clerk`: acreditar la identidad; poder exigir segundo factor cuando se decida.
- `autorizacion-por-agencia`: decidir cada acción según vínculo, agencia y perfil.

### Modified Capabilities
- Ninguna.

## Impact

- **Zona:** `apps/api/inmorural_api/auth/` y `apps/web/auth/`.
- **Fuera de la zona:** `apps/web/proxy.ts` y `comun/csp.ts` (política de contenido), `infra/` (claves), `apps/api/datos_sinteticos/` (vincular usuarios).
- **Dependencias nuevas:** `PyJWT` con `cryptography` en la API; `@clerk/nextjs` 7.15.3 en la web, ya prevista.
- **Base:** sin migraciones. Las lecturas necesarias quedaron en C-02.
- **Segundo factor (TBD, Emiliano 2026-12-27):** no está decidido ni validado pagar el plan de Clerk que pide en producción. S01 lo daba por obligatorio; queda abierto.
- **Gobierno:** CRÍTICO. No se escribe código hasta que Emiliano apruebe.
- **Queda para C-14:** invitaciones, equipo, último responsable y todo lo de Plataforma (P).
