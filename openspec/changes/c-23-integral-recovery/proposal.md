# Proposal

> Propuesta y diseño aprobados por `m2` el 2026-12-30, escritos con `develop` en `a211f9c`. Autonomía CRÍTICA. C-22b y C-22c se unieron ese día y `m2` pidió construirla sin esperar D08: se mide contra los límites propuestos.

## Why

C-21 ya restaura la base, las fotos y los permisos en un entorno cerrado, pero la copia puede ser anterior a una baja. En el ensayo de C-21 se perdieron entre 191 y 290 segundos. Si en ese lapso alguien retiró una propiedad, revocó una foto o quitó un acceso, la base restaurada no lo sabe y, al abrir, lo volvería a publicar. Tampoco está definido cómo pasa ese entorno cerrado a ser el que atiende.

## What Changes

- **Modo conciliación:** la aplicación restaurada arranca sin catálogo, fichas, fotos públicas ni respuestas para copiar. El panel funciona, para cargar las bajas que faltan.
- **Menos pérdida:** para una recuperación real se usa todo lo archivado, no la última marca de fotos. Así se conservan más bajas; las fotos que falten se informan.
- **Accesos primero:** antes de abrir el panel, un comando suspende a quienes ya no tenían que entrar.
- **Lista por inmobiliaria:** todo lo que quedaría a la vista o habilitado, para que el encargado lo confirme o lo dé de baja contra el registro manual.
- **Reapertura controlada:** un comando compara las listas con la base y no abre si falta una confirmación o algo cambió. Una inmobiliaria sin confirmar queda suspendida y no frena a la otra.
- **Puesta en servicio:** pasos para que el entorno restaurado atienda, con claves de Clerk y un destino de respaldo nuevo.
- **Ensayo completo** con dos inmobiliarias, que mide pérdida, paso a manual y recuperación, y prueba las colas después de una falla parcial.

Fuera de alcance: el respaldo en sí (C-21), volver atrás una versión (C-24b), recuperar copias o avisos ya difundidos fuera del sistema, un segundo servidor siempre encendido y elegir el proveedor.

## Capabilities

### New Capabilities

- `recuperacion-integral`: recuperar todo junto, ponerlo en servicio y medirlo.
- `conciliacion-de-bajas`: qué queda cerrado, qué se confirma y cuándo se puede reabrir.

### Modified Capabilities

Ninguna. Usa `respaldos` (C-21, sin archivar todavía), `visibilidad-de-ofertas`, `fotos-publicadas`, `permiso-de-precision`, `equipo-de-agencia`, `alta-de-agencias` y `recuperacion-de-tareas` como están.

## Impact

- **Zona:** la ficha dice `pruebas/recuperacion/`, que no existe. Las pruebas del proyecto están en `infra/pruebas/` y las de respaldo en `infra/respaldos/`; los comandos quedaron en `infra/recuperacion/` y el ensayo en `pruebas/recuperacion/`.
- **Fuera de la zona, a avisar:** API (modo conciliación y comando `inmorural_api.recuperacion`), `infra/compose.yml` (un servicio a pedido y un volumen) e `infra/respaldos/` (seguir e informar cuando falta una foto, y soltar el destino usado).
- **Sin migración, sin cambio de contrato y sin pantallas nuevas.** La API responde 503, que el contrato ya contempla en esas operaciones, y la web muestra su aviso de «sin servicio».
- **Depende de personas:** el tiempo de los encargados cuenta dentro de las 4 horas.
