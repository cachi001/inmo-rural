#!/bin/sh
# El nombre lleva «pgbackrest»: pgBackRest lo exige en `archive_command` para copiar.
# `archive_command` de PostgreSQL. Sin destino configurado no hay respaldos: se descarta el archivo
# para no llenar el disco. El servicio `respaldo` lo avisa en sus registros.
set -eu
# shellcheck source=infra/respaldos/guiones/comun.sh
. /opt/respaldos/comun.sh
hay_destino || exit 0
configurar_base
exec pgbackrest archive-push "$1"
