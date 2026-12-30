# C-21 · Respaldos y restauración

Estado: propuesta y diseño aprobados por `m4` el 2026-12-29. Autonomía CRÍTICA.

## Why

Hoy la base y las fotos viven solo en los volúmenes del servidor: si se pierde, se pierde todo. La pérdida máxima propuesta es de 15 minutos y las copias semanales de un proveedor no la cumplen (S09, P0).

## What Changes

- **Base:** archivado continuo y copias periódicas, cifradas, en un almacenamiento S3 externo, con pgBackRest.
- **Fotos:** copia incremental cifrada al mismo destino, que nunca borra.
- **Restauración aislada:** un comando que levanta base, fotos y permisos en un entorno aparte, sin puertos públicos, y comprueba que coincidan.
- **Medición:** pérdida y tiempo de recuperación contra 15 minutos y 4 horas.
- **Aviso:** alerta si el archivado o las copias dejan de salir.

**Fuera de alcance:** elegir el proveedor, el encuadre de retención y borrado (S13), conciliar bajas posteriores al respaldo y la recuperación integral (C-23), y volver atrás una versión (C-24b).

## Capabilities

### New Capabilities

- `respaldos`: copiar fuera del servidor, restaurar aislado y medir.

## Impact

- **Código:** `infra/respaldos/`.
- **Fuera de la zona, a avisar:** `infra/compose.yml` (la base pasa a una imagen propia con pgBackRest y gana una red de salida), `infra/entrada/preparar.sh` (claves de cifrado), `infra/alertas/`, `infra/README.md` y CI.
- **Riesgos:** un error en el archivado puede llenar el disco de la base; sin las claves de cifrado guardadas fuera del servidor, las copias no se pueden leer.
- **D08 sigue abierta:** se mide contra los límites propuestos; aceptarlos es del responsable del servicio.
