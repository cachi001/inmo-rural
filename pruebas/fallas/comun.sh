# shellcheck shell=bash
# Lo común a los ensayos: un entorno de Compose propio, con dos inmobiliarias inventadas.
# No toca los datos de desarrollo. Con FALLAS_CONSERVAR=1 el entorno queda en pie al terminar,
# y con FALLAS_PROYECTO se reutiliza uno ya levantado.
# shellcheck disable=SC2015 # `ok` no falla y `falla` termina el script
export MSYS_NO_PATHCONV=1 # Git Bash no debe traducir las rutas de los contenedores

export COMPOSE_PROJECT_NAME="${FALLAS_PROYECTO:-inmorural-fallas-$$}"
export INMORURAL_VERSION="${FALLAS_PROYECTO:-fallas-$$}"
export INMORURAL_PUERTO_HTTP="${FALLAS_PUERTO_HTTP:-18080}" INMORURAL_PUERTO_HTTPS="${FALLAS_PUERTO_HTTPS:-18443}"
export INMORURAL_HISTORIAL=/dev/null
sitio=https://inmorural.localhost:8443

c() { docker compose -f infra/compose.yml "$@"; }
ok() { echo "  ok: $*"; }
falla() { echo "  FALLA: $*" >&2; exit 1; }
igual() { [ "$2" = "$3" ] && ok "$1" || falla "$1 (esperado «$3», obtenido «$2»)"; }
contiene() { case "$2" in *"$3"*) ok "$1" ;; *) falla "$1 (falta «$3» en: ${2:0:300})" ;; esac; }
no_contiene() { case "$2" in *"$3"*) falla "$1 (aparece «$3»)" ;; *) ok "$1" ;; esac; }

# Desde el contenedor de entrada, verificando el certificado.
pedir() { c exec -T entrada curl -sS --max-time 15 --cacert /run/claves/certificado.pem --resolve inmorural.localhost:8443:127.0.0.1 "$@"; }
codigo() { pedir -o /dev/null -w '%{http_code}' "$@"; }
sql() { c exec -T base psql -qtAX -v ON_ERROR_STOP=1 -U inmorural -d inmorural -c "$1"; }
ahora() { date -u +%Y-%m-%dT%H:%M:%SZ; }
esperar() { # descripción, valor esperado, comando...
  local texto=$1 esperado=$2 obtenido=''
  shift 2
  for _ in $(seq 1 "${intentos:-60}"); do
    obtenido=$("$@" 2> /dev/null || true)
    [ "$obtenido" = "$esperado" ] && { ok "$texto"; return; }
    sleep 0.5
  done
  falla "$texto (esperado «$esperado», obtenido «$obtenido»)"
}

# Firma como Clerk, con la clave de ensayo que solo existe en este entorno.
firmar() { # sujeto [segundos de vigencia]
  docker run --rm -i --network none --user root -v "${COMPOSE_PROJECT_NAME}_claves_clerk_ensayo:/ensayo:ro" \
    "inmorural-api:$INMORURAL_VERSION" python - "$1" "https://inmorural.localhost:$INMORURAL_PUERTO_HTTPS" "${2:-300}" << 'PY'
import sys
import time

import jwt

sujeto, origen, vigencia = sys.argv[1], sys.argv[2], int(sys.argv[3])
ahora = int(time.time())
datos = {"iss": "https://identidad.ensayo.invalid", "sub": sujeto, "azp": origen}
with open("/ensayo/clerk_clave_privada") as clave:
    print(jwt.encode(datos | {"iat": ahora - 600, "nbf": ahora - 600, "exp": ahora + vigencia}, clave.read(), algorithm="RS256"))
PY
}

levantar() {
  [ -n "${FALLAS_PROYECTO:-}" ] || c --profile ensayo build --quiet
  c up --wait > /dev/null 2>&1 || falla "los servicios no quedaron listos"
  c run --rm -T datos > /dev/null 2>&1 || falla "no se cargaron los datos de ensayo"
}

bajar() {
  [ -n "${FALLAS_CONSERVAR:-}" ] && { echo "El entorno «$COMPOSE_PROJECT_NAME» queda en pie"; return; }
  c down -v --remove-orphans > /dev/null 2>&1 || true
  for i in api worker web entrada datos; do docker image rm "inmorural-$i:$INMORURAL_VERSION" > /dev/null 2>&1 || true; done
}
