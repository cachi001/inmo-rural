#!/usr/bin/env bash
# Simula el motor para forzar fallas que no se deben provocar en un servidor.
set -euo pipefail
export INMORURAL_HISTORIAL=/dev/null
docker() {
  local comando="$*" servicio=${!#}
  case "$comando" in
    'compose -f infra/compose.yml ps -q api') echo instancia ;;
    'compose -f infra/compose.yml ps -q entrada') echo puerta ;;
    'compose -f infra/compose.yml config --hash entrada') echo "entrada $huella_prueba" ;;
    'compose -f infra/compose.yml run -d '*) echo "id-$servicio" ;;
    'compose -f infra/compose.yml up '*)
      case "$comando" in
        *' api worker web'*) echo "activar $INMORURAL_VERSION $servicio"
          if [[ $fallo == doble || ($fallo == definitivo && $INMORURAL_VERSION == B) ]]; then return 1; fi ;;
        *' entrada') echo "recrear entrada" ;;
      esac >> "$registro" ;;
    'image inspect '*) if [[ $fallo == imagen ]]; then echo nueva; else echo imagen; fi ;;
    'inspect '*)
      case "$servicio" in
        instancia) echo inmorural-api:A ;;
        puerta) echo 'inmorural-entrada:A imagen igual' ;;
        *) printf 'running healthy\n%.0s' {1..3} ;;
      esac ;;
    'exec -i puerta sh -s -- '*)
      cat >/dev/null
      echo "$7" >> "$registro"
      if [[ ($fallo == relevo && $7 == subir) || ($fallo == retorno && $7 == volver) ]]; then return 1; fi ;;
    'rm -f '*) echo retirar >> "$registro" ;;
    'compose -f infra/compose.yml run --rm '*) ;;
    *) echo "Operación no prevista: $comando" >&2; return 2 ;;
  esac
}
export -f docker
registro=$(mktemp)
export registro fallo huella_prueba
trap 'rm -f "$registro"' EXIT
probar() {
  fallo=$1 huella_prueba=$2
  local estado=0
  : > "$registro"
  bash infra/entregar.sh B > /dev/null 2>&1 || estado=$?
  if [[ $estado != "$3" || $(cat "$registro") != "$4" ]]; then
    echo "Secuencia inesperada en $1 ($estado)" >&2
    cat "$registro" >&2
    exit 1
  fi
  echo "  ok: relevo simulado $1"
}
probar normal igual 0 $'subir\nactivar B web\nvolver\nretirar'
probar definitivo igual 1 $'subir\nactivar B web\nactivar A web\nvolver\nretirar'
probar relevo igual 1 $'subir\nvolver\nretirar'
probar cambio distinta 0 $'activar B entrada\nretirar'
probar imagen igual 0 $'activar B entrada\nretirar'
probar doble igual 1 $'subir\nactivar B web\nactivar A web'
probar retorno igual 1 $'subir\nactivar B web\nvolver'

# Una medición sin datos o con errores nunca se interpreta como servicio continuo.
# shellcheck source=infra/pruebas/continuidad.sh
. infra/pruebas/continuidad.sh
resumir control <(printf '1.0 0\n1.4 0\n') > /dev/null
if resumir vacio /dev/null > /dev/null; then exit 1; fi
if resumir corte <(printf '1.0 0\n1.4 1\n') > /dev/null; then exit 1; fi
echo "  ok: el medidor rechaza fallos y muestras insuficientes"

# Forzar una única muestra real del medidor, con la respuesta de curl simulada.
(
  muestras=$(mktemp -d)
  trap 'rm -f "$muestras/fin"; rmdir "$muestras"' EXIT
  INMORURAL_PUERTO_HTTPS=8443
  curl() { touch "$muestras/fin"; printf '%s\n200' "$cuerpo"; }
  for cuerpo in '{"estado":"vivo"}' '{"estado":"listo"}'; do
    rm -f "$muestras/fin"
    lectura=$(muestrear /salud/listo 1 0)
    if [[ $cuerpo == '{"estado":"listo"}' ]]; then
      [[ $lectura == *" 0" ]]
    else
      [[ $lectura == *" 1" ]]
    fi
  done
)
echo "  ok: el medidor distingue una API viva de una API lista"
