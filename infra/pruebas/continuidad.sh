# shellcheck shell=bash
# Desde el equipo, con conexiones nuevas y el certificado local de ensayo.
muestrear() {
  local ruta=$1 tope=$2 pausa=$3 inicio respuesta estado
  local lista='^[[:space:]]*[{][[:space:]]*"estado"[[:space:]]*:[[:space:]]*"listo"[[:space:]]*[}][[:space:]]*$'
  while [ ! -f "$muestras/fin" ]; do
    inicio=${EPOCHREALTIME:-$(date +%s)}
    estado=1
    if respuesta=$(curl -skf --noproxy '*' -m "$tope" --resolve "inmorural.localhost:$INMORURAL_PUERTO_HTTPS:127.0.0.1" \
      -w '\n%{http_code}' "https://inmorural.localhost:$INMORURAL_PUERTO_HTTPS$ruta"); then
      if [[ $respuesta == *$'\n200' ]]; then
        case "$ruta" in
          /) if [[ $respuesta == *'En venta ahora'* ]]; then estado=0; fi ;;
          /salud/listo) if [[ ${respuesta%$'\n200'} =~ $lista ]]; then estado=0; fi ;;
        esac
      fi
    fi
    printf '%s %s\n' "$inicio" "$estado"
    sleep "$pausa"
  done
}

resumir() {
  # El mismo intervalo inclusivo del ensayo anterior. También registrar la
  # separación máxima entre pedidos para interpretar un resultado de cero.
  LC_ALL=C awk -v nombre="$1" '
    { gsub(",", ".", $1) }
    NR > 1 && $1 - previo > mayor { mayor=$1 - previo }
    { previo=$1 }
    $2 != 0 { if (!fallos++) inicio=int($1); fin=int($1) }
    END {
      printf "  %s: %d muestras, %d fallos, corte medido %d s, separación máxima %.2f s\n", nombre, NR, fallos, fallos ? fin-inicio+1 : 0, mayor
      if (NR < 2 || fallos) exit 1
    }' "$2"
}

entrega_medida() (
  set -eu
  local muestras api portada conexiones pico desde=$SECONDS resultado=0
  muestras=$(mktemp -d) || exit 1
  trap 'touch "$muestras/fin"; wait || true; rm -f "$muestras"/{api,portada,conexiones,fin,entrega}; rmdir "$muestras"' EXIT
  muestrear /salud/listo 1 0.3 > "$muestras/api" & api=$!
  muestrear / 4 1 > "$muestras/portada" & portada=$!
  # Un único psql conectado durante el relevo, sin arrancar Compose por muestra.
  (while [ ! -f "$muestras/fin" ]; do
    echo "SELECT count(*) FROM pg_stat_activity WHERE backend_type = 'client backend';"
    sleep 0.3
  done | docker exec -i "$id_base" psql -qtAX -v ON_ERROR_STOP=1 -U inmorural -d inmorural) > "$muestras/conexiones" & conexiones=$!
  # No volcar las salidas de preparación o migración en el registro del trabajo.
  if ! bash infra/entregar.sh "$1" > "$muestras/entrega" 2>&1; then
    grep -E '^[0-9]{4}-.* (rechazada|falló|pendiente de normalizar)' "$muestras/entrega" >&2 || true
    resultado=1
  fi
  touch "$muestras/fin"
  wait "$api" && wait "$portada" && wait "$conexiones" || resultado=1
  pico=$(sort -n "$muestras/conexiones" | tail -n 1)
  echo "  $2 ($((SECONDS-desde)) s), pico de conexiones incluida la medición: $pico"
  [[ $pico =~ ^[1-9][0-9]*$ ]] || resultado=1
  resumir "$2 API" "$muestras/api" || resultado=1
  resumir "$2 portada" "$muestras/portada" || resultado=1
  exit "$resultado"
)
