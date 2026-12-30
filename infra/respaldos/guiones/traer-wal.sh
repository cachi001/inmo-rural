#!/bin/sh
# `restore_command` de una base restaurada.
set -eu
# shellcheck source=infra/respaldos/guiones/comun.sh
. /opt/respaldos/comun.sh
configurar_base
exec pgbackrest archive-get "$1" "$2"
