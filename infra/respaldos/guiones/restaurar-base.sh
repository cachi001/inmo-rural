#!/bin/sh
# Restaura la base sobre una carpeta vacía. Sin argumento, hasta el último momento en que las fotos
# estaban completas; `ultimo`, todo lo archivado; o un momento `AAAA-MM-DD HH:MM:SS+00`.
set -eu
# shellcheck source=infra/respaldos/guiones/comun.sh
. /opt/respaldos/comun.sh
hay_destino || { echo "No hay destino cargado" >&2; exit 1; }
configurar_base
configurar_fotos
momento=${1:-}
[ -n "$momento" ] || momento=$(rclone cat cifrado:marca) || momento=''
[ -n "$momento" ] || { echo "No se pudo leer la marca de las fotos: revisá el destino y las claves" >&2; exit 1; }
install -d -m 700 "$PGBACKREST_PG1_PATH"
[ -z "$(ls -A "$PGBACKREST_PG1_PATH")" ] || { echo "La carpeta de la base no está vacía" >&2; exit 1; }
set -- --recovery-option="restore_command=/opt/respaldos/traer-wal.sh %f \"%p\""
if [ "$momento" != ultimo ]; then
  set -- "$@" --type=time --target="$momento" --target-action=promote
fi
echo "Restaurando la base hasta: $momento"
pgbackrest restore "$@"
