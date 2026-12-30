#!/usr/bin/env bash
# Segundo paso: suspende los accesos marcados y abre el panel, con lo público todavía cerrado.
#   bash infra/recuperacion/panel.sh <carpeta>
# Pide decididas las inmobiliarias y las personas; lo demás se puede completar después.
set -euo pipefail
uso="Uso: bash infra/recuperacion/panel.sh <carpeta>"
# shellcheck source=infra/recuperacion/comun.sh
. infra/recuperacion/comun.sh
abrir_carpeta "${1:-}"

# Lo que se cargue desde ahora ya tiene que respaldarse, y no en el destino de la que se perdió.
c run --rm --no-deps -T --entrypoint sh claves-respaldo -c '[ -s /destino/destino.env ]' ||
  fin "Falta el destino de respaldo nuevo: COMPOSE_PROJECT_NAME=$proyecto bash infra/respaldos/configurar.sh destino <archivo>"
listas | recuperacion panel

# Sin el trabajador: la cola restaurada espera a que estén cargadas las bajas.
c up -d --wait --no-build base respaldo collector api web entrada > /dev/null 2>&1 ||
  { c ps >&2; fin "Los servicios no quedaron listos"; }
[ -n "$(tiempo panel)" ] || anotar panel "$(ahora)"
echo "Panel abierto y lo público cerrado. Cada encargado carga ahora sus bajas"
