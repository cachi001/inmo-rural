#!/usr/bin/env bash
# Verifica el entorno completo en un proyecto de Compose temporal, que se borra al terminar.
# No toca los datos de desarrollo. Desde la raíz: bash infra/pruebas/integral.sh
# shellcheck disable=SC2015 # `ok` no falla y `falla` termina el script
set -euo pipefail
export MSYS_NO_PATHCONV=1 # Git Bash no debe traducir las rutas de los contenedores

export COMPOSE_PROJECT_NAME="coevo-ensayo-$$"
export COEVO_PUERTO_HTTP="${ENSAYO_PUERTO_HTTP:-18080}" COEVO_PUERTO_HTTPS="${ENSAYO_PUERTO_HTTPS:-18443}"
version_a="ensayo-$$-a"
version_b="ensayo-$$-b"
export COEVO_VERSION="$version_a"
imagenes=(api worker web entrada)
sitio=https://coevo.localhost:8443

c() { docker compose -f infra/compose.yml "$@"; }
ok() { echo "  ok: $*"; }
falla() { echo "  FALLA: $*" >&2; exit 1; }
igual() { [ "$2" = "$3" ] && ok "$1" || falla "$1 (esperado «$3», obtenido «$2»)"; }
contiene() { case "$2" in *"$3"*) ok "$1" ;; *) falla "$1 (falta «$3»)" ;; esac; }
no_contiene() { case "$2" in *"$3"*) falla "$1 (aparece «$3»)" ;; *) ok "$1" ;; esac; }

terminar() {
  resultado=$?
  if [ "$resultado" -ne 0 ]; then c ps -a || true; c logs --tail 30 || true; fi
  c down -v --remove-orphans > /dev/null 2>&1 || true
  for i in "${imagenes[@]}"; do
    docker image rm "coevo-$i:$version_b" "coevo-$i:$version_a" > /dev/null 2>&1 || true
  done
  [ "$resultado" -eq 0 ] && echo "Verificación integral: correcta (${SECONDS} s)" || echo "Verificación integral: con fallas"
}
trap terminar EXIT

# Desde el contenedor de entrada, verificando el certificado.
pedir() { c exec -T entrada curl -sS --max-time 10 --cacert /run/claves/certificado.pem --resolve coevo.localhost:8443:127.0.0.1 "$@"; }
codigo() { pedir -o /dev/null -w '%{http_code}' "$@"; }
sql() { c exec -T base psql -qtAX -v ON_ERROR_STOP=1 -U coevo -d coevo -c "$1"; }
esperar() { # descripción, valor esperado, comando...
  local texto=$1 esperado=$2 obtenido=''
  shift 2
  for _ in $(seq 1 40); do
    obtenido=$("$@" 2> /dev/null || true)
    [ "$obtenido" = "$esperado" ] && { ok "$texto"; return; }
    sleep 0.5
  done
  falla "$texto (esperado «$esperado», obtenido «$obtenido»)"
}
titulo_visible() { pedir "$sitio/" | grep -oE 'El servicio está funcionando|No pudimos conectarnos' | head -n 1; }

echo "1. Arranque limpio (${SECONDS} s)"
c build --quiet
c up --wait > /dev/null 2>&1 || falla "los servicios no quedaron listos"
ok "todos los servicios quedaron listos"
contiene "extensión espacial disponible" "$(sql 'SELECT postgis_lib_version()')" "3.6"
igual "la API está lista" "$(codigo "$sitio/salud/listo")" 200

echo "2. Red (${SECONDS} s)"
publicados=$(docker ps --filter "label=com.docker.compose.project=$COMPOSE_PROJECT_NAME" --format '{{.Label "com.docker.compose.service"}} {{.Ports}}' | grep -- '->' | cut -d' ' -f1 | sort -u)
igual "solo la entrada publica puertos" "$publicados" entrada
c exec -T web node -e "require('node:net').connect(5432,'base').on('connect',()=>process.exit(0)).on('error',()=>process.exit(3));setTimeout(()=>process.exit(3),3000)" \
  && falla "la web llegó a la base" || ok "la web no llega a la base"
no_contiene "la web no recibe datos de la base" "$(c exec -T web env)" "BASE"

echo "3. Transporte (${SECONDS} s)"
redireccion=$(c exec -T entrada curl -sS -o /dev/null -w '%{http_code} %{redirect_url}' -H 'Host: coevo.localhost' 'http://127.0.0.1:8080/a?b=1')
igual "HTTP redirige a la misma ruta" "$redireccion" "308 https://coevo.localhost:$COEVO_PUERTO_HTTPS/a?b=1"
cabeceras=$(pedir -D - -o /dev/null "$sitio/" | tr -d '\r' | tr '[:upper:]' '[:lower:]')
contiene "HSTS" "$cabeceras" "strict-transport-security: max-age=31536000"
no_contiene "HSTS limitado al nombre" "$cabeceras" "includesubdomains"
contiene "política de contenido" "$cabeceras" "script-src 'self' 'nonce-"
contiene "no se carga en sitios ajenos" "$cabeceras" "frame-ancestors 'none'"
ajeno=$(pedir -D - -o /dev/null -H 'Origin: https://ajeno.example' "$sitio/salud/vivo" | tr '[:upper:]' '[:lower:]')
no_contiene "origen ajeno sin autorización" "$ajeno" "access-control-allow-origin"
igual "nombre desconocido rechazado" "$(c exec -T entrada curl -sk -o /dev/null -w '%{http_code}' https://127.0.0.1:8443/)" 421
contiene "error con el formato del contrato" "$(pedir "$sitio/api/v1/no-existe")" '"code":"no_encontrado"'

echo "4. Secretos (${SECONDS} s)"
clave=$(c exec -T base cat /run/secrets/base_clave)
buscar_clave() { # en los archivos, la configuración y el historial de una imagen
  docker run --rm --network none --user root --entrypoint grep "$1" -rlsF --exclude-dir=proc --exclude-dir=sys "$clave" / || true
  (docker inspect "$1"; docker history --no-trunc "$1") | grep -F "$clave" || true
}
hallazgos=$(for i in "${imagenes[@]}"; do buscar_clave "coevo-$i:$version_a" & done; wait)
igual "ninguna imagen contiene la clave" "$hallazgos" ""
no_contiene "los registros no contienen la clave" "$(c logs 2>&1)" "$clave"
c run --rm --no-deps preparacion > /dev/null 2>&1
igual "repetir la preparación conserva la clave" "$(c exec -T base cat /run/secrets/base_clave)" "$clave"
otra=$(docker run --rm --user root --entrypoint sh --tmpfs /claves/base --tmpfs /claves/entrada -e COEVO_NOMBRE=coevo.localhost "coevo-entrada:$version_a" -c 'preparar-claves > /dev/null && cat /claves/base/base_clave')
[ -n "$otra" ] && [ "$otra" != "$clave" ] && ok "otra instalación obtiene otra clave" || falla "las claves se repiten"
sin_secreto=$(docker run --rm "coevo-api:$version_a" 2>&1 && echo ARRANCO || true)
contiene "sin secreto, la API lo nombra" "$sin_secreto" "base_clave"
no_contiene "sin secreto, la API no arranca" "$sin_secreto" "ARRANCO"

echo "5. Pruebas con PostGIS real (${SECONDS} s)"
docker build --quiet -f infra/imagenes/python.Dockerfile --target dependencias-controles -t coevo-pruebas . > /dev/null
docker run --rm --network "${COMPOSE_PROJECT_NAME}_datos" -v "${COMPOSE_PROJECT_NAME}_claves_base:/run/secrets:ro" coevo-pruebas pytest -q -m integracion -p no:cacheprovider

echo "6. Persistencia (${SECONDS} s)"
sql "CREATE TABLE ensayo_persistencia (dato text); INSERT INTO ensayo_persistencia VALUES ('se conserva')"
c up --wait --force-recreate --no-deps api > /dev/null 2>&1
igual "el dato sigue al recrear la API" "$(sql 'SELECT dato FROM ensayo_persistencia')" "se conserva"
c up --wait --force-recreate --no-deps base > /dev/null 2>&1
igual "el dato sigue al recrear la base" "$(sql 'SELECT dato FROM ensayo_persistencia')" "se conserva"

echo "7. Base caída y recuperada (${SECONDS} s)"
esperar "la API está lista antes de la caída" 200 codigo "$sitio/salud/listo"
arranque=$(docker inspect -f '{{.State.StartedAt}}' "$(c ps -q api)")
c stop base > /dev/null 2>&1
esperar "la API deja de estar lista" 503 codigo "$sitio/salud/listo"
igual "la API sigue viva" "$(codigo "$sitio/salud/vivo")" 200
no_contiene "no revela detalles" "$(pedir "$sitio/salud/listo")" "base:5432"
c up --wait --no-deps base > /dev/null 2>&1
esperar "la API se recupera" 200 codigo "$sitio/salud/listo"
igual "sin reiniciar la API" "$(docker inspect -f '{{.State.StartedAt}}' "$(c ps -q api)")" "$arranque"

echo "8. API caída y recuperada (${SECONDS} s)"
esperar "la web informa que funciona" "El servicio está funcionando" titulo_visible
c stop api > /dev/null 2>&1
esperar "la web informa que no pudo conectarse" "No pudimos conectarnos" titulo_visible
contiene "la entrada responde con el formato del contrato" "$(pedir "$sitio/api/v1/me")" '"code":"no_disponible"'
c up --wait --no-deps api > /dev/null 2>&1
esperar "la web se recupera" "El servicio está funcionando" titulo_visible

echo "9. Reversión (${SECONDS} s)"
for i in "${imagenes[@]}"; do
  printf 'FROM coevo-%s:%s\nLABEL coevo.ensayo=b\n' "$i" "$version_a" | docker build --quiet -t "coevo-$i:$version_b" - > /dev/null
done
en_marcha() { docker inspect -f '{{.Config.Image}}' "$(c ps -q "$1")"; }
COEVO_VERSION=$version_b c up --wait --no-build > /dev/null 2>&1 || falla "la versión B no arrancó"
igual "versión B en marcha" "$(en_marcha api)" "coevo-api:$version_b"
sql "INSERT INTO ensayo_persistencia VALUES ('escrito en B')"
c up --wait --no-build > /dev/null 2>&1 || falla "la versión A no volvió"
for i in "${imagenes[@]}"; do igual "versión A de vuelta en $i" "$(en_marcha "$i")" "coevo-$i:$version_a"; done
igual "los datos se conservan" "$(sql "SELECT string_agg(dato, ', ' ORDER BY dato) FROM ensayo_persistencia")" "escrito en B, se conserva"
esperar "la web funciona tras volver atrás" "El servicio está funcionando" titulo_visible
