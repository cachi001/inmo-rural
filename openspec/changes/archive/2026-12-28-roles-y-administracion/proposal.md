## Why

Los perfiles responsable, operador y soporte no decían quién es quién en una inmobiliaria, y no había forma de entrar como InmoRural. El usuario aprobó los nuevos perfiles el 2026-12-28.

## What Changes

- **BREAKING** Los perfiles pasan a ser dueño, vendedor y colaborador (asistente).
- El colaborador ve las propiedades con sus precios y carga borradores y fotos; no publica, responde, reserva ni vende.
- La cuenta de administración de la plataforma se crea sola al arrancar.
- Las rutas de muestra que no existen se llaman `/ensayo/...`.

## Capabilities

### New Capabilities

### Modified Capabilities
- `autorizacion-por-agencia`: perfiles y cuenta de administración.
- `datos-sinteticos`: nombre de las rutas de muestra.

## Impact

Migración 0004, `auth/`, contrato (`Perfil`, `Sesion.es_administrador`), pantalla del panel, arranque de Docker y documentos.
