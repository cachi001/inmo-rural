# shellcheck shell=bash
# Lo común a los pasos de la recuperación. El entorno es un proyecto de Compose propio: en un
# servidor nuevo conviene `INMORURAL_PROYECTO=inmorural`, el nombre de siempre.
export MSYS_NO_PATHCONV=1 # Git Bash no debe traducir las rutas de los contenedores
proyecto=${INMORURAL_PROYECTO:-inmorural-restauracion}
export COMPOSE_PROJECT_NAME="$proyecto"

archivos=(-f infra/compose.yml)
# El ensayo suma la red de su destino.
[ -z "${INMORURAL_RESTAURACION_EXTRA:-}" ] || archivos+=(-f "$INMORURAL_RESTAURACION_EXTRA")
c() { docker compose "${archivos[@]}" "$@"; }
recuperacion() { c run --rm --no-deps -T recuperacion "$@"; }

ahora() { date -u +%s; }
fecha() { [ -n "$1" ] && date -u -d "@$1" +'%Y-%m-%d %H:%M UTC' || echo "sin anotar"; }
fin() { echo "$*" >&2; exit 1; }

# Horas del incidente, en segundos desde 1970. Solo números: el archivo no se ejecuta.
tiempo() { sed -n "s/^$1=\([0-9][0-9]*\)$/\1/p" "$carpeta/tiempos.txt" | tail -n 1; }
anotar() { echo "$1=$2" >> "$carpeta/tiempos.txt"; }

abrir_carpeta() { # carpeta con las listas, fuera del repositorio
  carpeta=${1:?$uso}
  [ -f "$carpeta/tiempos.txt" ] || fin "$carpeta no es la carpeta de una recuperación"
}
listas() { cat "$carpeta"/*.csv; }
