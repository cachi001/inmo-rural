#!/usr/bin/env bash
# Primer paso: restaura todo con lo público cerrado y escribe las listas para conciliar.
#   bash infra/recuperacion/recuperar.sh <destino> <claves> <carpeta nueva> [hora de la falla]
# La hora va como «2026-12-30 14:00:00-03». Las listas tienen nombres de personas: la carpeta va
# fuera del repositorio y solo la lee quien opera. Pasos completos en infra/recuperacion/README.md
set -euo pipefail
uso="Uso: bash infra/recuperacion/recuperar.sh <destino> <claves> <carpeta nueva> [hora de la falla]"
# shellcheck source=infra/recuperacion/comun.sh
. infra/recuperacion/comun.sh
destino=${1:?$uso}
claves=${2:?$uso}
carpeta=${3:?$uso}
detectado=$(date -u -d "${4:-now}" +%s) || fin "No se entiende la hora de la falla"
[ ! -e "$carpeta" ] || fin "$carpeta ya existe: elegí una carpeta nueva"
case "$(cd "$(dirname "$carpeta")" && pwd)/" in "$PWD"/*) fin "La carpeta tiene que estar fuera del repositorio" ;; esac
(umask 077 && mkdir "$carpeta" && : > "$carpeta/tiempos.txt")
umask 077
anotar detectado "$detectado"

# Hasta lo último archivado: son menos bajas para reconstruir. Si falta una foto reciente se avisa,
# y no se puede reabrir mientras esté a la vista.
INMORURAL_PROYECTO=$proyecto INMORURAL_FOTOS_FALTANTES=informar \
  bash infra/respaldos/restaurar.sh "$destino" "$claves" "${INMORURAL_MOMENTO:-ultimo}"
c run --rm --no-deps -T claves-respaldo soltar
anotar recuperado "$(ahora)"
anotar ultimo "$(recuperacion ultimo | tr -d '\r')"

# Para que abrir el panel no espere: en un servidor nuevo todavía no están.
for servicio in web worker; do c build -q "$servicio" > /dev/null; done

recuperacion inmobiliarias > "$carpeta/_inmobiliarias.csv"
while IFS= read -r slug; do
  recuperacion lista "$slug" > "$carpeta/$slug.csv" < /dev/null
done < <(tail -n +2 "$carpeta/_inmobiliarias.csv" | cut -d';' -f1)

echo "Listas en $carpeta: $(find "$carpeta" -name '*.csv' | wc -l | tr -d ' ')"
echo "Último cambio recuperado: $(fecha "$(tiempo ultimo)"). Lo que se hizo después no está"
echo "Sigue: que cada encargado marque su lista, cargar un destino de respaldo nuevo y panel.sh"
