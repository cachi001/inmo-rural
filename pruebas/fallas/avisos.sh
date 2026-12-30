#!/usr/bin/env bash
# Cuánto tarda en llegar cada aviso, con los plazos reales (unos 20 minutos). Desde la raíz:
#   bash pruebas/fallas/avisos.sh
# Mide la detección. El paso a mano lo cronometra una persona: ver README.md.
# shellcheck disable=SC2015 # `ok` no falla y `falla` termina el script
set -euo pipefail
# shellcheck source=pruebas/fallas/comun.sh
. pruebas/fallas/comun.sh

terminar() {
  resultado=$?
  c start api web worker collector > /dev/null 2>&1 || true
  bajar
  [ "$resultado" -eq 0 ] && echo "Medición de avisos: correcta" || echo "Medición de avisos: con fallas"
}
trap terminar EXIT

levantar
llego() { # alerta, estado, desde
  docker logs --since "$3" "$(c ps -aq avisos)" 2> /dev/null | grep -q "\"alerta\":\"$1\".*\"estado\":\"$2\""
}
aguardar() { # alerta, estado, desde
  for _ in $(seq 180); do
    llego "$@" && return
    sleep 5
  done
  falla "$1 no llegó como $2 en 15 minutos"
}
medir() { # servicio, alerta
  local desde inicio
  sleep 90 # que Prometheus tenga datos sanos antes del corte
  desde=$(ahora) inicio=$SECONDS
  c stop -t 3 "$1" > /dev/null 2>&1
  aguardar "$2" activa "$desde"
  echo "  $2: cortado $desde, aviso a los $((SECONDS - inicio)) s"
  desde=$(ahora) inicio=$SECONDS
  c start "$1" > /dev/null 2>&1
  aguardar "$2" normalizada "$desde"
  echo "  $2: repuesto $desde, normalizada a los $((SECONDS - inicio)) s"
}

medir api ApiNoDisponible
medir web WebNoDisponible
medir worker TrabajadorDetenido
medir collector SinTelemetria
