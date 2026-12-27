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
version_c="ensayo-$$-c" # la API no arranca
version_d="ensayo-$$-d" # la migración falla
export COEVO_VERSION="$version_a"
imagenes=(api worker web entrada)
export COEVO_HISTORIAL=/dev/null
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
  for v in "$version_d" "$version_c" "$version_b" "$version_a"; do
    for i in "${imagenes[@]}" datos; do docker image rm "coevo-$i:$v" > /dev/null 2>&1 || true; done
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
c --profile ensayo build --quiet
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
# shellcheck disable=SC2016 # la variable es del contenedor
leer_claves() { c run --rm --no-deps -T --entrypoint sh preparacion -c 'for u in base migraciones api trabajador; do cat /claves/$u/base_clave; done'; }
clave=$(c exec -T base cat /run/secrets/base_clave)
mapfile -t claves < <(leer_claves)
igual "hay una clave distinta por usuario" "$(printf '%s\n' "${claves[@]}" | sort -u | grep -c .)" 4
igual "la primera es la del superusuario" "${claves[0]}" "$clave"
patrones=(); for k in "${claves[@]}"; do patrones+=(-e "$k"); done
buscar_clave() { # en los archivos, la configuración y el historial de una imagen
  docker run --rm --network none --user root --entrypoint grep "$1" -rlsF --exclude-dir=proc --exclude-dir=sys "${patrones[@]}" / || true
  (docker inspect "$1"; docker history --no-trunc "$1") | grep -F "${patrones[@]}" || true
}
hallazgos=$(for i in "${imagenes[@]}"; do buscar_clave "coevo-$i:$version_a" & done; wait)
igual "ninguna imagen contiene una clave" "$hallazgos" ""
igual "los registros no contienen claves" "$(c logs 2>&1 | grep -cF "${patrones[@]}" || true)" 0
ajenas() { # servicio, posición de su propia clave
  local otras=() n; for n in 0 1 2 3; do [ "$n" = "$2" ] || otras+=(-e "${claves[$n]}"); done
  c exec -T "$1" sh -c 'grep -rlsF --exclude-dir=proc --exclude-dir=sys "$@" /; tr "\0" "\n" < /proc/1/environ | grep -F "$@"' sh "${otras[@]}" || true
}
igual "la API no tiene claves ajenas" "$(ajenas api 2)" ""
igual "el trabajador no tiene claves ajenas" "$(ajenas worker 3)" ""
c run --rm --no-deps preparacion > /dev/null 2>&1
igual "repetir la preparación conserva las claves" "$(leer_claves)" "$(printf '%s\n' "${claves[@]}")"
otra=$(docker run --rm --user root --entrypoint sh --tmpfs /claves/base --tmpfs /claves/entrada -e COEVO_NOMBRE=coevo.localhost "coevo-entrada:$version_a" -c 'preparar-claves > /dev/null && cat /claves/base/base_clave')
[ -n "$otra" ] && [ "$otra" != "$clave" ] && ok "otra instalación obtiene otra clave" || falla "las claves se repiten"
sin_secreto=$(docker run --rm -e COEVO_BASE_USUARIO=coevo_api "coevo-api:$version_a" 2>&1 && echo ARRANCO || true)
contiene "sin secreto, la API lo nombra" "$sin_secreto" "base_clave"
no_contiene "sin secreto, la API no arranca" "$sin_secreto" "ARRANCO"

huellas() { find "$@" -name '*.py' -exec sha256sum {} + | sed 's/ .*//' | sort; }
for par in api:apps/api/coevo_api worker:apps/worker/coevo_worker; do
  imagen=${par%%:*} carpeta=${par#*:}
  igual "la imagen $imagen lleva el código actual" "$(docker run --rm --network none --entrypoint sh "coevo-$imagen:$version_a" -c "cd /venv/lib/python3.*/site-packages && $(declare -f huellas); huellas coevo_$imagen coevo_comun")" "$(huellas "$carpeta" packages/comun/coevo_comun)"
done

echo "5. Pruebas con PostGIS real (${SECONDS} s)"
docker build --quiet -f infra/imagenes/python.Dockerfile --target dependencias-controles -t coevo-pruebas . > /dev/null
docker run --rm --network "${COMPOSE_PROJECT_NAME}_datos" -e COEVO_BASE_USUARIO=coevo \
  -v "${COMPOSE_PROJECT_NAME}_claves_base:/run/secrets:ro" -v "${COMPOSE_PROJECT_NAME}_claves_migraciones:/run/claves/migraciones:ro" \
  -v "${COMPOSE_PROJECT_NAME}_claves_api:/run/claves/api:ro" -v "${COMPOSE_PROJECT_NAME}_claves_trabajador:/run/claves/trabajador:ro" \
  coevo-pruebas pytest -q -m integracion -p no:cacheprovider

echo "   Datos sintéticos (${SECONDS} s)"
contiene "se cargan" "$(c run --rm -T datos 2>&1)" "filas nuevas"
contiene "repetir la carga no agrega nada" "$(c run --rm -T datos 2>&1)" "listos: 0 filas nuevas"
buscar_datos() { docker run --rm --network none --user root --entrypoint grep "coevo-$1:$version_a" -rlsF --exclude-dir=proc --exclude-dir=sys 'Agencia de ensayo' / || true; }
contiene "la búsqueda los encuentra en su imagen" "$(buscar_datos datos)" "juego.py"
igual "ninguna imagen desplegada los incluye" "$(for i in "${imagenes[@]}"; do buscar_datos "$i" & done; wait)" ""
rutas_de_muestra() { echo "$(codigo "$sitio/romero/lote") $(codigo "$sitio/romero/muestra")"; }
igual "las rutas de muestra no existen" "$(rutas_de_muestra)" "404 404"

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
igual "tampoco existen con la base caída" "$(rutas_de_muestra)" "404 404"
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

echo "9. Entrega, versiones defectuosas y reversión (${SECONDS} s)"
paquete=/venv/lib/python3.14/site-packages/coevo_api
version() { docker build --quiet -t "$1" - > /dev/null; } # recibe el Dockerfile por la entrada
for v in "$version_b" "$version_c" "$version_d"; do
  for i in worker web entrada; do echo "FROM coevo-$i:$version_a" | version "coevo-$i:$v"; done
done
# B agrega una migración. C y D parten de B y fallan, cada una en un punto distinto.
version "coevo-api:$version_b" << FIN
FROM coevo-api:$version_a
COPY <<PY $paquete/db/migraciones/versions/v0003_ensayo.py
from alembic import op
revision = "0003"
down_revision = "0002"
def upgrade():
    op.execute("ALTER TABLE oferta ADD COLUMN ensayo text NOT NULL DEFAULT 'b'")
PY
FIN
version "coevo-api:$version_c" << FIN
FROM coevo-api:$version_b
COPY <<PY $paquete/roto/__init__.py
PY
COPY <<PY $paquete/roto/rutas.py
router = None
PY
FIN
version "coevo-api:$version_d" << FIN
FROM coevo-api:$version_b
COPY <<PY $paquete/db/migraciones/versions/v0004_rota.py
from alembic import op
revision = "0004"
down_revision = "0003"
def upgrade():
    op.execute("ALTER TABLE oferta DROP COLUMN no_existe")
PY
FIN
en_marcha() { docker inspect -f '{{.Config.Image}} {{.State.StartedAt}}' "$(c ps -q "$1")"; }
norte=$(sql "SELECT id FROM agencia WHERE slug = 'ensayo-norte'")
escribir_y_leer() { # código del inmueble; entra con el usuario de la API
  c exec -T -e AGENCIA="$norte" -e CODIGO="$1" api python - << 'PY'
import os
from uuid import UUID, uuid4
from sqlalchemy import text
from coevo_api.db.grupos import Grupos
grupos, agencia = Grupos.abrir(), UUID(os.environ["AGENCIA"])
valores = {"a": agencia, "i": uuid4(), "o": uuid4(), "c": os.environ["CODIGO"]}
with grupos.escritura.transaccion(agencia=agencia) as conexion:
    conexion.execute(text("INSERT INTO inmueble (agencia_id, id, tipo, codigo, fuente) VALUES (:a, :i, 'casa', :c, 'ensayo')"), valores)
    conexion.execute(text("INSERT INTO oferta (agencia_id, id, inmueble_id, referencia, operacion, visibilidad, disponibilidad) VALUES (:a, :o, :i, lower(:c), 'venta', 'borrador', 'disponible')"), valores)
with grupos.lectura.transaccion(agencia=agencia) as conexion:
    print(conexion.scalar(text("SELECT count(*) FROM oferta")))
grupos.cerrar()
PY
}
medir() { while true; do sql "SELECT count(*) FROM pg_stat_activity WHERE backend_type = 'client backend'" 2> /dev/null || true; sleep 0.3; done; }
igual "la versión A escribe y lee" "$(escribir_y_leer ENSAYO-A)" 3
# Desde afuera, porque la entrada también se reemplaza. Anota el momento de cada pedido sin respuesta.
responde() { curl -skf -m 1 --resolve "coevo.localhost:$COEVO_PUERTO_HTTPS:127.0.0.1" "https://coevo.localhost:$COEVO_PUERTO_HTTPS/salud/listo" > /dev/null; }
interrupciones() { while true; do responde || date +%s; sleep 0.3; done; }
responde || falla "el servicio no responde desde el equipo antes de la entrega"
exec 4< <(interrupciones); vigia=$!
exec 3< <(medir); medidor=$!
bash infra/entregar.sh "$version_b" > /dev/null 2>&1 || falla "la versión B no se entregó"
kill "$vigia" "$medidor" 2> /dev/null; wait "$medidor" 2> /dev/null || true
pico=$(sort -n <&3 | tail -n 1)
echo "  pico de conexiones durante la entrega, con la medición incluida: $pico"
echo "  corte medido: $(awk 'NR == 1 { a = $1 } { b = $1 } END { print NR ? b - a + 1 : 0 }' <&4) s"
contiene "versión B en marcha" "$(en_marcha api)" "coevo-api:$version_b"
igual "la base está en la migración de B" "$(sql 'SELECT version_num FROM alembic_version')" 0003
igual "la versión B escribe y lee" "$(escribir_y_leer ENSAYO-B)" 4
sana=$(en_marcha api)
rechazo=$(bash infra/entregar.sh "$version_c" 2>&1 && echo ENTREGADA || true)
contiene "una API defectuosa se rechaza" "$rechazo" "una candidata no quedó lista"
rechazo=$(bash infra/entregar.sh "$version_d" 2>&1 && echo ENTREGADA || true)
contiene "una migración defectuosa se nombra" "$rechazo" "0004"
contiene "y se rechaza" "$rechazo" "falló el paso migraciones"
igual "la versión sana nunca dejó de atender" "$(en_marcha api) $(codigo "$sitio/salud/listo")" "$sana 200"
igual "no quedan candidatas" "$(docker ps -q --filter "label=com.docker.compose.project=$COMPOSE_PROJECT_NAME" --filter label=com.docker.compose.oneoff=True)" ""
bash infra/entregar.sh "$version_a" > /dev/null 2>&1 || falla "la versión A no volvió"
for i in "${imagenes[@]}"; do contiene "versión A de vuelta en $i" "$(en_marcha "$i")" "coevo-$i:$version_a"; done
igual "la base conserva la migración de B" "$(sql 'SELECT version_num FROM alembic_version')" 0003
igual "la versión A escribe y lee con ese esquema" "$(escribir_y_leer ENSAYO-A2)" 5
igual "los datos se conservan" "$(sql 'SELECT dato FROM ensayo_persistencia')" "se conserva"
esperar "la web funciona tras volver atrás" "El servicio está funcionando" titulo_visible
