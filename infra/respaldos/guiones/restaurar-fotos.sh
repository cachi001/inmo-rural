#!/bin/sh
# Trae las fotos del destino al almacén del entorno restaurado.
set -eu
# shellcheck source=infra/respaldos/guiones/comun.sh
. /opt/respaldos/comun.sh
configurar_fotos
configurar_almacen
rclone copy cifrado:actual "almacen:$CUBETA_DE_FOTOS"
