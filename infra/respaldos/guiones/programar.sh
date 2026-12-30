#!/bin/sh
# Servicio `respaldo`: copia las fotos cada pocos minutos, hace la copia base completa cada semana
# y diferencial cada día, e informa cuánto hace de cada cosa. El WAL lo archiva la propia base.
set -u
# shellcheck source=infra/respaldos/guiones/comun.sh
. /opt/respaldos/comun.sh
FOTOS_CADA=${INMORURAL_RESPALDO_FOTOS_CADA:-300}
REVISAR_CADA=${INMORURAL_RESPALDO_REVISAR_CADA:-60}
COLECTOR=${INMORURAL_RESPALDO_COLECTOR:-http://collector:4318}
inicio=$(date +%s)

anotar() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*"; }
sql() { psql -h /var/run/postgresql -U inmorural -d inmorural -qtAX -v ON_ERROR_STOP=1 -c "$1"; }

# Copia las fotos y deja anotado hasta qué momento están completas. La base se restaura a ese
# momento: así toda foto que nombre ya está en el destino.
copiar_fotos() {
  momento=$(sql "SELECT to_char(now() AT TIME ZONE 'UTC', 'YYYY-MM-DD HH24:MI:SS.US') || '+00'") || return 1
  # Nunca borra. Si un objeto cambió, la versión anterior se guarda aparte.
  rclone copy "almacen:$CUBETA_DE_FOTOS" cifrado:actual \
    --backup-dir "cifrado:versiones/$(date -u +%Y%m%dT%H%M%S)" || return 1
  # Deja en el WAL un commit posterior al momento y lo manda, para poder restaurar hasta ahí.
  sql "SELECT pg_logical_emit_message(true, 'respaldo', 'fotos')" > /dev/null || return 1
  segmento=$(sql "SELECT pg_walfile_name(pg_switch_wal())") || return 1
  for _ in $(seq 60); do
    archivado=$(sql "SELECT coalesce(last_archived_wal >= '$segmento', false) FROM pg_stat_archiver")
    [ "$archivado" = t ] && break
    sleep 1
  done
  [ "$archivado" = t ] || return 1
  printf '%s' "$momento" | rclone rcat cifrado:marca || return 1
  date +%s > /tmp/fotos
}

ultima_copia() { # [tipo] -> época del final de la última copia base, o vacío
  pgbackrest info --output=json | jq -r --arg t "${1:-}" \
    '[.[0].backup // [] | .[] | select($t == "" or .type == $t) | .timestamp.stop] | max // empty'
}

copiar_base() {
  pgbackrest stanza-create > /dev/null || return 1
  ahora=$(date +%s)
  completa=$(ultima_copia full) || return 1
  cualquiera=$(ultima_copia) || return 1
  if [ -z "$completa" ] || [ $((ahora - completa)) -ge 604800 ]; then
    anotar "Copia base completa"
    pgbackrest backup --type=full --start-fast || return 1
  elif [ $((ahora - cualquiera)) -ge 86400 ]; then
    anotar "Copia base diferencial"
    pgbackrest backup --type=diff --start-fast || return 1
  fi
  # Por un archivo aparte: `informar` nunca lo encuentra a medio escribir.
  ultima_copia > /tmp/copia.nueva && [ -s /tmp/copia.nueva ] && mv /tmp/copia.nueva /tmp/copia
}

anotado() { # archivo -> su contenido, o el inicio del servicio si falta o está vacío
  leido=$(cat "$1" 2> /dev/null)
  echo "${leido:-$inicio}"
}

# Cuánto lleva sin salir cada parte, en segundos, para las alertas de infra/alertas/.
informar() {
  ahora=$(date +%s)
  pendiente=$(sql "SELECT coalesce(extract(epoch FROM now() - min(modification))::bigint, 0) FROM pg_ls_archive_statusdir() WHERE name LIKE '%.ready'") || return 1
  # Un valor vacío acá sería un error aritmético, que termina el script aunque haya `|| true`.
  fotos=$((ahora - $(anotado /tmp/fotos)))
  copia=$((ahora - $(anotado /tmp/copia)))
  jq -nc --arg t "${ahora}000000000" --argjson ahora "$ahora" \
    --argjson base "$pendiente" --argjson fotos "$fotos" --argjson copia "$copia" '
    def punto(v; parte): {timeUnixNano: $t, asInt: (v | tostring),
      attributes: (if parte == "" then [] else [{key: "parte", value: {stringValue: parte}}] end)};
    {resourceMetrics: [{
      resource: {attributes: [{key: "service.name", value: {stringValue: "inmorural-respaldo"}}]},
      scopeMetrics: [{scope: {}, metrics: [
        {name: "inmorural.respaldo.atraso", unit: "s", gauge: {dataPoints: [
          punto($base; "base"), punto($fotos; "fotos"), punto($copia; "copia")]}},
        {name: "inmorural.respaldo.informado", unit: "s", gauge: {dataPoints: [punto($ahora; "")]}}
      ]}]}]}' |
    curl -sS -o /dev/null --max-time 5 -H 'Content-Type: application/json' --data-binary @- "$COLECTOR/v1/metrics" 2> /dev/null
}

esperar_destino() {
  avisado=0
  until hay_destino; do
    if [ $(($(date +%s) - avisado)) -ge 3600 ]; then
      anotar "SIN RESPALDOS: no hay destino externo configurado. Ver infra/respaldos/README.md"
      avisado=$(date +%s)
    fi
    touch /tmp/latido
    sleep "$REVISAR_CADA"
  done
}

esperar_destino
configurar_base
configurar_fotos
configurar_almacen
# Las fotos y la copia base van aparte: una copia base larga no atrasa las fotos.
(
  while :; do
    if ! [ -s /tmp/copia ] && [ -z "$(ultima_copia 2> /dev/null)" ]; then sleep 5; continue; fi
    copiar_fotos || anotar "Falló la copia de las fotos"
    sleep "$FOTOS_CADA"
  done
) &
(
  while :; do
    copiar_base || anotar "Falló la copia base"
    sleep "$REVISAR_CADA"
  done
) &
while :; do
  touch /tmp/latido
  informar || true
  sleep "$REVISAR_CADA"
done
