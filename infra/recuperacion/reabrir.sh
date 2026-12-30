#!/usr/bin/env bash
# Último paso: comprueba todo, pone a trabajar la cola y abre lo público. No se puede forzar.
#   bash infra/recuperacion/reabrir.sh <carpeta>
set -euo pipefail
uso="Uso: bash infra/recuperacion/reabrir.sh <carpeta>"
# shellcheck source=infra/recuperacion/comun.sh
. infra/recuperacion/comun.sh
abrir_carpeta "${1:-}"
[ -n "$(tiempo panel)" ] || fin "Primero hay que abrir el panel: infra/recuperacion/panel.sh"

echo "== Versión"
version=${INMORURAL_VERSION:-local}
for servicio in api web entrada; do
  imagen=$(docker inspect -f '{{.Config.Image}}' "$(c ps -q "$servicio")" 2> /dev/null || true)
  [ "$imagen" = "inmorural-$servicio:$version" ] || fin "El servicio $servicio no está en marcha con la versión $version"
done

echo "== Respaldo propio"
# shellcheck disable=SC2016 # se expande dentro del contenedor
copia=$(c exec -T respaldo sh -c '. /opt/respaldos/comun.sh; hay_destino || exit 1; configurar_base
  pgbackrest info --output=json | jq -r "[.[0].backup // [] | .[] | select(.type == \"full\") | .timestamp.stop] | max // 0"' || echo 0)
# Posterior a la restauración: una anterior no puede ser de este entorno.
[ "${copia:-0}" -gt "$(tiempo recuperado)" ] ||
  fin "Todavía no hay una copia completa en el destino nuevo. Mirá: docker compose -p $proyecto -f infra/compose.yml logs respaldo"

echo "== Listas"
listas | recuperacion comprobar

echo "== Cola"
# Quien perdió el acceso no confirma tareas que había pedido.
INMORURAL_REVALIDAR_ACCESO=activa c up -d --wait --no-build --no-deps worker > /dev/null 2>&1 || fin "El trabajador no quedó listo"

echo "== Reapertura"
# Se vuelve a comprobar en el mismo paso que abre.
listas | recuperacion reabrir
reabierto=$(ahora)
anotar reabierto "$reabierto"

# Solo cantidades y horas: el acta se puede compartir, las listas no.
minutos() { [ -n "$1" ] && [ -n "$2" ] && echo $((($2 - $1 + 59) / 60)) || true; }
fila() { # medida, desde, hasta, límite en minutos
  local m estado
  m=$(minutos "$2" "$3")
  if [ -z "$m" ]; then estado="Sin medir"; elif [ "$m" -le "$4" ]; then estado="Dentro"; else estado="**Fuera**"; fi
  echo "| $1 | ${m:-—} min | $4 min | $estado |"
}
decididos() { listas | grep -c ";$1;" || true; }
{
  echo "# Acta de recuperación"
  echo
  echo "Versión \`$version\`. Falla detectada el $(fecha "$(tiempo detectado)"); reapertura el $(fecha "$reabierto")."
  echo
  echo "| Medida | Resultado | Límite propuesto | |"
  echo "|---|---|---|---|"
  fila "Pérdida, como máximo" "$(tiempo ultimo)" "$(tiempo detectado)" 15
  fila "De la detección al paso a manual" "$(tiempo detectado)" "$(tiempo manual)" 30
  fila "De la detección a la reapertura" "$(tiempo detectado)" "$reabierto" 240
  echo
  echo "Confirmados que siguen: $(decididos sigue). Dados de baja: $(decididos baja)."
  echo
  echo "Los límites son los propuestos: valen cuando se acepten en D08."
} > "$carpeta/acta.md"
echo "Abierto. Acta en $carpeta/acta.md"
