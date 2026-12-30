#!/usr/bin/env bash
# Respaldos del entorno en marcha. Desde la raíz:
#   bash infra/respaldos/configurar.sh destino <archivo>   carga a dónde se copia
#   bash infra/respaldos/configurar.sh claves <archivo>    exporta las claves de cifrado
# Los dos archivos van fuera del proyecto. Su contenido pasa directo entre Docker y el archivo.
set -euo pipefail
export MSYS_NO_PATHCONV=1
uso="Uso: bash infra/respaldos/configurar.sh destino|claves <archivo>"
accion=${1:?$uso}
archivo=${2:?$uso}
c() { docker compose -f infra/compose.yml "$@"; }
case "$accion" in
  destino)
    [ -f "$archivo" ] || { echo "No existe $archivo" >&2; exit 1; }
    c run --rm --build -T claves-respaldo cargar < "$archivo"
    # El servicio lee el destino al arrancar; la base, en cada archivo.
    [ -z "$(c ps -q respaldo)" ] || c restart respaldo
    ;;
  claves)
    [ ! -e "$archivo" ] || { echo "$archivo ya existe: no se pisa" >&2; exit 1; }
    (umask 077 && c run --rm --build -T claves-respaldo exportar > "$archivo")
    echo "Claves exportadas a $archivo. Guardalas fuera del servidor: sin ellas las copias no se leen."
    ;;
  *) echo "$uso" >&2; exit 2 ;;
esac
