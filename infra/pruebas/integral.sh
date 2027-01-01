#!/usr/bin/env bash
# Verifica el entorno completo en un proyecto de Compose temporal, que se borra al terminar.
# No toca los datos de desarrollo. Desde la raíz: bash infra/pruebas/integral.sh
# Sin argumentos corre todo. La integración lo parte en dos grupos que van a la vez:
#   pruebas    secciones 1 a 5 y 10, y el enlace y el QR de una baja
#   servicios  secciones 1 y 6 a 9, más el ingreso y las fotos, que la 9 necesita
# shellcheck disable=SC2015 # `ok` no falla y `falla` termina el script
set -euo pipefail
export MSYS_NO_PATHCONV=1 # Git Bash no debe traducir las rutas de los contenedores
# shellcheck source=infra/pruebas/plazos.sh
. infra/pruebas/plazos.sh
# shellcheck source=infra/pruebas/carga.sh
. infra/pruebas/carga.sh
# shellcheck source=infra/pruebas/continuidad.sh
. infra/pruebas/continuidad.sh

grupo=${1:-todo}
case "$grupo" in todo | pruebas | servicios) ;; *) echo "Uso: bash infra/pruebas/integral.sh [pruebas | servicios]" >&2; exit 2 ;; esac
en() { [ "$grupo" = todo ] || [ "$grupo" = "$1" ]; }
export COMPOSE_PROJECT_NAME="inmorural-ensayo-$$"
export COMPOSE_DISABLE_ENV_FILE=1
# Solo el trabajador del ensayo. Las pruebas de PostgreSQL cubren ambos modos.
export INMORURAL_REVALIDAR_ACCESO=activa
export INMORURAL_PUERTO_HTTP="${ENSAYO_PUERTO_HTTP:-18080}" INMORURAL_PUERTO_HTTPS="${ENSAYO_PUERTO_HTTPS:-18443}"
version_a="ensayo-$$-a"
version_b="ensayo-$$-b"
version_c="ensayo-$$-c" # la API no arranca
version_d="ensayo-$$-d" # la migración falla
export INMORURAL_VERSION="$version_a"
imagenes=(api worker web entrada)
export INMORURAL_HISTORIAL=/dev/null
sitio=https://inmorural.localhost:8443

c() { docker compose -f infra/compose.yml "$@"; }
ok() { echo "  ok: $*"; }
falla() { echo "  FALLA: $*" >&2; exit 1; }
igual() { [ "$2" = "$3" ] && ok "$1" || falla "$1 (esperado «$3», obtenido «$2»)"; }
contiene() { case "$2" in *"$3"*) ok "$1" ;; *) falla "$1 (falta «$3»)" ;; esac; }
no_contiene() { case "$2" in *"$3"*) falla "$1 (aparece «$3»)" ;; *) ok "$1" ;; esac; }

terminar() {
  resultado=$?
  if [ -n "$pendiente" ]; then wait "$pendiente" || resultado=1; fi
  # Compose no retira los contenedores de "run" que siguen en ejecución.
  if [ -n "${lector:-}" ]; then docker stop -t 2 "$lector" > /dev/null || resultado=1; fi
  if [ "$resultado" -ne 0 ]; then c ps -a || true; c logs --tail 30 || true; fi
  c down -v --remove-orphans > /dev/null 2>&1 || resultado=1
  local etiquetas=() v i
  if en pruebas; then etiquetas+=("inmorural-pruebas:$version_a"); fi
  for v in "$version_d" "$version_c" "$version_b" "$version_a"; do
    for i in "${imagenes[@]}" datos; do etiquetas+=("inmorural-$i:$v"); done
  done
  docker image rm "${etiquetas[@]}" > /dev/null 2>&1 || true
  [ "$resultado" -eq 0 ] && echo "Verificación integral: correcta (${SECONDS} s)" || echo "Verificación integral: con fallas"
  exit "$resultado"
}
pendiente=""
lector=""
trap terminar EXIT

# Desde el contenedor de entrada, verificando el certificado.
pedir() { docker exec -i "$id_entrada" curl -sS --max-time 10 --cacert /run/claves/certificado.pem --resolve inmorural.localhost:8443:127.0.0.1 "$@"; }
codigo() { pedir -o /dev/null -w '%{http_code}' "$@"; }
sql() { docker exec "$id_base" psql -qtAX -v ON_ERROR_STOP=1 -U inmorural -d inmorural -c "$1"; }
esperar() { # descripción, valor esperado, comando...
  local texto=$1 esperado=$2 obtenido=''
  shift 2
  for _ in $(seq 1 "${intentos:-40}"); do
    obtenido=$("$@" 2> /dev/null || true)
    [ "$obtenido" = "$esperado" ] && { ok "$texto"; return; }
    sleep 0.5
  done
  falla "$texto (esperado «$esperado», obtenido «$obtenido»)"
}
juntos() { # cuántos, ruta: los códigos distintos de esos pedidos a la vez
  # shellcheck disable=SC2016 # las variables son del contenedor
  c exec -T entrada sh -c 'n=$1; shift; url=$1; shift; set --; while [ "$n" -gt 0 ]; do set -- "$@" -o /dev/null "$url"; n=$((n - 1)); done
    curl -sS -Z --parallel-immediate --parallel-max 100 --max-time 15 --cacert /run/claves/certificado.pem --resolve inmorural.localhost:8443:127.0.0.1 -w "%{http_code}\n" "$@"' sh "$1" "$sitio$2" | sort -u | paste -sd' ' -
}
titulo_visible() { pedir "$sitio/" | grep -oE 'En venta ahora|No pudimos conectarnos' | head -n 1; }

# Consulta los almacenes desde su red. El código llega por la entrada estándar.
consultar() { docker exec -i "$lector" node --input-type=module - "$@" 2> /dev/null; }
buscar() {
  if [ -n "${lector:-}" ]; then docker exec "$lector" node /etc/buscar.mjs "$1"
  else c run --rm -T buscar "$1"
  fi 2> /dev/null || true
}
esperar_registro() { # descripción, trace_id, texto
  local hallado=''
  for _ in $(seq 1 15); do
    hallado=$(buscar "$2")
    case "$hallado" in *"$3"*) ok "$1"; return ;; esac
    sleep 1
  done
  falla "$1 (falta «$3» en: $hallado)"
}

comprobar_imagenes_de_muestra() {
  buscar_datos() { docker run --rm --network none --user root --entrypoint grep "inmorural-$1:$version_a" -rlsF --exclude-dir=proc --exclude-dir=sys 'Inmobiliaria Los Algarrobos' / || true; }
  contiene "la búsqueda los encuentra en su imagen" "$(buscar_datos datos)" "juego.py"
  igual "ninguna imagen desplegada los incluye" "$(for i in "${imagenes[@]}"; do buscar_datos "$i" & done; wait)" ""
}

echo "1. Arranque limpio (${SECONDS} s)"
c --profile ensayo build --quiet
# El entorno de pytest no necesita servicios para construirse.
if en pruebas; then
  docker build --quiet -f infra/imagenes/python.Dockerfile --target dependencias-controles -t "inmorural-pruebas:$version_a" . > /dev/null & pendiente=$!
fi
salida=$(c up --wait 2>&1) || { echo "$salida" | tail -n 15; falla "los servicios no quedaron listos"; }
ok "todos los servicios quedaron listos"
# Resolver una vez por instancia, sin volver a interpretar Compose en cada sondeo.
id_entrada=$(c ps -q entrada)
id_base=$(c ps -q base)
contiene "extensión espacial disponible" "$(sql 'SELECT postgis_lib_version()')" "3.6"
igual "la API está lista" "$(codigo "$sitio/salud/listo")" 200

if en pruebas; then
echo "2. Red (${SECONDS} s)"
publicados=$(docker ps --filter "label=com.docker.compose.project=$COMPOSE_PROJECT_NAME" --format '{{.Label "com.docker.compose.service"}} {{.Ports}}' | grep -- '->' | cut -d' ' -f1 | sort -u)
igual "solo la entrada publica puertos" "$publicados" entrada
c exec -T web node -e "require('node:net').connect(5432,'base').on('connect',()=>process.exit(0)).on('error',()=>process.exit(3));setTimeout(()=>process.exit(3),3000)" \
  && falla "la web llegó a la base" || ok "la web no llega a la base"
no_contiene "la web no recibe datos de la base" "$(c exec -T web env)" "BASE"

echo "3. Transporte (${SECONDS} s)"
redireccion=$(c exec -T entrada curl -sS -o /dev/null -w '%{http_code} %{redirect_url}' -H 'Host: inmorural.localhost' 'http://127.0.0.1:8080/a?b=1')
igual "HTTP redirige a la misma ruta" "$redireccion" "308 https://inmorural.localhost:$INMORURAL_PUERTO_HTTPS/a?b=1"
cabeceras=$(pedir -D - -o /dev/null "$sitio/" | tr -d '\r' | tr '[:upper:]' '[:lower:]')
contiene "HSTS" "$cabeceras" "strict-transport-security: max-age=31536000"
no_contiene "HSTS limitado al nombre" "$cabeceras" "includesubdomains"
contiene "política de contenido" "$cabeceras" "script-src 'self' 'nonce-"
contiene "no se carga en sitios ajenos" "$cabeceras" "frame-ancestors 'none'"
ajeno=$(pedir -D - -o /dev/null -H 'Origin: https://ajeno.example' "$sitio/salud/vivo" | tr '[:upper:]' '[:lower:]')
no_contiene "origen ajeno sin autorización" "$ajeno" "access-control-allow-origin"
igual "nombre desconocido rechazado" "$(c exec -T entrada curl -sk -o /dev/null -w '%{http_code}' https://127.0.0.1:8443/)" 421
contiene "error con el formato del contrato" "$(pedir "$sitio/api/v1/no-existe")" '"code":"no_encontrado"'
# Cien envíos sin terminar ocupan el límite de la dirección; el siguiente se rechaza.
igual "treinta pedidos juntos, como una galería, pasan" "$(juntos 30 /salud/vivo)" 200
# shellcheck disable=SC2016 # las variables son de Node
exceso=$(c exec -T web node -e '
const abrir = (texto) => new Promise((listo, falla) => {
  const s = require("node:tls").connect({ host: "entrada", port: 8443, servername: "inmorural.localhost", rejectUnauthorized: false }, () => s.write(texto, () => listo(s)));
  s.on("error", falla);
});
const pedido = (metodo, cabecera) => `${metodo} /api/v1/no-existe HTTP/1.1\r\nHost: inmorural.localhost\r\n${cabecera}\r\n\r\n`;
const respuesta = async () => { let todo = ""; for await (const parte of await abrir(pedido("GET", "Connection: close"))) todo += parte; return todo; };
(async () => {
  const abiertos = await Promise.all(Array.from({ length: 100 }, () => abrir(pedido("POST", "Content-Length: 10"))));
  await new Promise((r) => setTimeout(r, 1000));
  console.log(await respuesta());
  for (const s of abiertos) s.destroy();
  await new Promise((r) => setTimeout(r, 1000));
  console.log("después", (await respuesta()).split(" ")[1]);
})().catch((e) => { console.log("sin respuesta", e.code); process.exit(1); });
' | tr -d '\r' || true)
contiene "el exceso de una dirección recibe un 429" "$exceso" " 429"
contiene "con el formato del contrato" "$exceso" '"code":"demasiados_pedidos"'
contiene "y cuándo volver a intentar" "$(echo "$exceso" | tr '[:upper:]' '[:lower:]')" "retry-after: 1"
contiene "al terminar esos pedidos vuelve a entrar" "$exceso" "después 404"

echo "4. Secretos (${SECONDS} s)"
# shellcheck disable=SC2016 # la variable es del contenedor
leer_claves() { c run --rm --no-deps -T --entrypoint sh preparacion -c 'for u in base migraciones api trabajador plataforma; do cat /claves/$u/base_clave; done'; }
clave=$(c exec -T base cat /run/secrets/base_clave)
mapfile -t claves < <(leer_claves)
igual "hay una clave distinta por usuario" "$(printf '%s\n' "${claves[@]}" | sort -u | grep -c .)" 5
igual "la primera es la del superusuario" "${claves[0]}" "$clave"
patrones=(); for k in "${claves[@]}"; do patrones+=(-e "$k"); done
# Sin claves reales, el entorno usa las de ensayo: se buscan igual que las de la base.
secreta_de_clerk=$(c exec -T web cat /run/secrets/clerk_clave_secreta)
privada_de_ensayo=$(c run --rm --no-deps -T --entrypoint sh preparacion -c 'sed -n 5p /claves/clerk_ensayo/clerk_clave_privada' 2> /dev/null)
patrones+=(-e "$secreta_de_clerk" -e "$privada_de_ensayo")
# shellcheck disable=SC2016 # las rutas son del contenedor
mapfile -t del_almacen < <(c run --rm --no-deps -T --entrypoint sh preparacion -c 'for f in almacen/rpc_secret almacen/admin_token almacen_api/almacen_clave_secreta almacen_trabajador/almacen_clave_secreta; do cat /claves/$f; echo; done' | grep .)
igual "el almacén tiene sus cuatro claves distintas" "$(printf '%s\n' "${del_almacen[@]}" | sort -u | grep -c .)" 4
for k in "${del_almacen[@]}"; do patrones+=(-e "$k"); done
buscar_clave() { # en los archivos, la configuración y el historial de una imagen
  docker run --rm --network none --user root --entrypoint grep "$1" -rlsF --exclude-dir=proc --exclude-dir=sys "${patrones[@]}" / || true
  (docker inspect "$1"; docker history --no-trunc "$1") | grep -F "${patrones[@]}" || true
}
igual "los registros no contienen claves" "$(c logs 2>&1 | grep -cF "${patrones[@]}" || true)" 0
ajenas() { # servicio, posiciones de sus propias claves
  local servicio=$1 otras=() n; shift
  for n in 0 1 2 3 4; do [[ " $* " = *" $n "* ]] || otras+=(-e "${claves[$n]}"); done
  c exec -T "$servicio" sh -c 'grep -rlsF --exclude-dir=proc --exclude-dir=sys "$@" /; tr "\0" "\n" < /proc/1/environ | grep -F "$@"' sh "${otras[@]}" || true
}
igual "la API no tiene claves ajenas" "$(ajenas api 2 4)" ""
igual "el trabajador no tiene claves ajenas" "$(ajenas worker 3)" ""
igual "la web arranca con sus dos claves de Clerk" "$(c exec -T web sh -c 'tr "\0" "\n" < /proc/1/environ | grep -c "^CLERK_.*_KEY=."')" 2
no_contiene "que no quedan en la configuración del contenedor" "$(docker inspect "$(c ps -q web)")" "$secreta_de_clerk"
donde_esta() { c exec -T "$1" sh -c 'grep -rlsF --exclude-dir=proc --exclude-dir=sys -e "$1" /' sh "$secreta_de_clerk" || true; }
igual "el trabajador no tiene la clave secreta de Clerk" "$(donde_esta worker)" ""
# shellcheck disable=SC2016 # la variable es del contenedor
del_almacen_en() { c exec -T "$1" sh -c 'grep -rlsF --exclude-dir=proc --exclude-dir=sys -e "$1" -e "$2" /' sh "$2" "$3" || true; }
igual "la API tiene solo su clave del almacén" "$(del_almacen_en api "${del_almacen[3]}" "${del_almacen[1]}")" ""
igual "el trabajador tiene solo la suya" "$(del_almacen_en worker "${del_almacen[2]}" "${del_almacen[1]}")" ""
igual "la API la tiene solo en su volumen" "$(donde_esta api)" /run/clerk-gestion/clerk_clave_secreta
c run --rm --no-deps preparacion > /dev/null 2>&1
igual "repetir la preparación conserva las claves" "$(leer_claves)" "$(printf '%s\n' "${claves[@]}")"
otra=$(docker run --rm --user root --entrypoint sh --tmpfs /claves/base --tmpfs /claves/entrada -e INMORURAL_NOMBRE=inmorural.localhost "inmorural-entrada:$version_a" -c 'preparar-claves > /dev/null && cat /claves/base/base_clave')
[ -n "$otra" ] && [ "$otra" != "$clave" ] && ok "otra instalación obtiene otra clave" || falla "las claves se repiten"
sin_secreto=$(docker run --rm -e INMORURAL_BASE_USUARIO=inmorural_api "inmorural-api:$version_a" 2>&1 && echo ARRANCO || true)
contiene "sin secreto, la API lo nombra" "$sin_secreto" "base_clave"
no_contiene "sin secreto, la API no arranca" "$sin_secreto" "ARRANCO"

# shellcheck source=infra/pruebas/versiones.sh
. infra/pruebas/versiones.sh
# Solo imágenes y archivos locales en paralelo. No comparten conexiones, no
# cambian la base ni sus claves. El grupo debe terminar bien antes de seguir.
comprobar_imagenes() {
  hallazgos=$(for i in "${imagenes[@]}"; do buscar_clave "inmorural-$i:$version_a" & done; wait)
  igual "ninguna imagen contiene una clave" "$hallazgos" ""
  huellas() { find "$@" -name '*.py' -exec sha256sum {} + | sed 's/ .*//' | sort; }
  for par in api:apps/api/inmorural_api worker:apps/worker/inmorural_worker; do
    imagen=${par%%:*} carpeta=${par#*:}
    igual "la imagen $imagen lleva el código actual" "$(docker run --rm --network none --entrypoint sh "inmorural-$imagen:$version_a" -c "cd /venv/lib/python3.*/site-packages && $(declare -f huellas); huellas inmorural_$imagen inmorural_comun")" "$(huellas "$carpeta" packages/comun/inmorural_comun)"
  done
  comprobar_imagenes_de_muestra
  preparar_versiones
}
wait "$pendiente" || falla "no se pudo construir el entorno de pytest"
pendiente=''
echo "5. Pruebas con PostGIS real (${SECONDS} s)"
# Las pruebas de la cola usan las dos conexiones que admite el usuario del trabajador.
c stop worker > /dev/null 2>&1
comprobar_imagenes & pendiente=$!
docker run --rm --network "${COMPOSE_PROJECT_NAME}_datos" -e INMORURAL_BASE_USUARIO=inmorural \
  -v "${COMPOSE_PROJECT_NAME}_claves_base:/run/secrets:ro" -v "${COMPOSE_PROJECT_NAME}_claves_migraciones:/run/claves/migraciones:ro" \
  -v "${COMPOSE_PROJECT_NAME}_claves_api:/run/claves/api:ro" -v "${COMPOSE_PROJECT_NAME}_claves_trabajador:/run/claves/trabajador:ro" \
  -v "${COMPOSE_PROJECT_NAME}_claves_plataforma:/run/claves/plataforma:ro" \
  -v "${COMPOSE_PROJECT_NAME}_claves_almacen_api:/run/almacen:ro" \
  "inmorural-pruebas:$version_a" pytest -q -m integracion -p no:cacheprovider
wait "$pendiente" || falla "verificación de imágenes o preparación de versiones"
pendiente=''
c up --wait --no-deps worker > /dev/null 2>&1

fi # pruebas

echo "   Datos sintéticos (${SECONDS} s)"
bash infra/pruebas/prueba-carga.sh
comprobar_carga inicial || falla "la carga inicial debe insertar filas"
comprobar_carga repetida || falla "la segunda carga debe insertar cero filas"
if ! en pruebas; then comprobar_imagenes_de_muestra; fi
rutas_de_muestra() { echo "$(codigo "$sitio/ensayo/lote") $(codigo "$sitio/ensayo/lote/qr")"; }
igual "las rutas de muestra no existen" "$(rutas_de_muestra)" "404 404"
contiene "una ficha inexistente avisa en español" "$(pedir "$sitio/ensayo/lote")" "No encontramos esta página"
igual "el enlace de las fichas apunta a este sitio" "$(c exec -T api python -c 'from inmorural_api.revision.rutas import sitio; print(sitio())')" "https://inmorural.localhost:$INMORURAL_PUERTO_HTTPS"

if en pruebas; then
echo "   Enlace y QR de una baja (${SECONDS} s)"
# La misma referencia en las dos agencias: se retira la de Sur y se abren las direcciones repartidas.
de_sur="$sitio/ensayo-sur/campo-1" de_norte="$sitio/ensayo-norte/campo-1" dibujo="Código QR de esta propiedad"
contiene "antes de la baja, el QR se muestra" "$(pedir "$de_sur/qr")" "$dibujo"
publicada=$(pedir "$de_sur")
for dato in "Campo agrícola" "Villa Mercedes" "2657"; do contiene "y la ficha dice «$dato»" "$publicada" "$dato"; done
sql "UPDATE oferta SET visibilidad = 'retirada' WHERE referencia = 'campo-1' AND agencia_id = (SELECT id FROM agencia WHERE slug = 'ensayo-sur')"
igual "la API informa la baja" "$(codigo "$sitio/api/v1/publico/ensayo-sur/ofertas/campo-1")" 410
for ruta in "$de_sur" "$de_sur/qr"; do
  de_baja=$(pedir "$ruta")
  contiene "${ruta#"$sitio"} avisa la baja" "$de_baja" "ya no está publicada"
  for dato in "$dibujo" "Campo agrícola" "Villa Mercedes" "2657"; do no_contiene "sin «$dato»" "$de_baja" "$dato"; done
done
contiene "la otra agencia conserva su QR" "$(pedir "$de_norte/qr")" "$dibujo"
contiene "y su ficha" "$(pedir "$de_norte")" "Pergamino"
fi # pruebas

if en servicios; then
echo "   Ingreso y permisos (${SECONDS} s)"
origen="https://inmorural.localhost:$INMORURAL_PUERTO_HTTPS"
# Firma como Clerk, con la clave de ensayo que solo existe en este entorno.
firmar() { # sujeto [origen] [segundos de vigencia]
  docker run --rm -i --network none --user root -v "${COMPOSE_PROJECT_NAME}_claves_clerk_ensayo:/ensayo:ro" \
    "inmorural-api:$version_a" python - "$1" "${2:-$origen}" "${3:-300}" << 'PY'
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
mi_sesion() { pedir -H "Authorization: Bearer $1" "$sitio/api/v1/me"; }
estado_de_sesion() { codigo -H "Authorization: Bearer $1" "$sitio/api/v1/me"; }
igual "sin sesión no hay datos" "$(codigo "$sitio/api/v1/me")" 401
token=$(firmar vendedor-norte)
sesion=$(mi_sesion "$token")
contiene "una persona ve su agencia y su perfil" "$sesion" '"perfil":"vendedor"'
contiene "en Norte" "$sesion" '"slug":"ensayo-norte"'
no_contiene "y no la otra" "$sesion" 'ensayo-sur'
sesion=$(mi_sesion "$(firmar persona-compartida)")
contiene "quien está en dos agencias ve las dos" "$sesion" 'ensayo-norte'
contiene "cada una con su perfil" "$sesion" 'ensayo-sur'
igual "una identidad desconocida no tiene permiso" "$(estado_de_sesion "$(firmar nadie)")" 403
igual "una sesión de otro sitio se rechaza" "$(estado_de_sesion "$(firmar vendedor-norte https://ajeno.example)")" 401
igual "una sesión vencida se rechaza" "$(estado_de_sesion "$(firmar vendedor-norte "$origen" -60)")" 401
vinculacion=$(c run --rm --no-deps -T datos python -m datos_sinteticos.vincular user_ensayoIntegral encargado-sur 2>&1) || falla "vinculación de ensayo (código $?)"
contiene "se vincula un usuario de Clerk" "$vinculacion" "vinculado"
vinculado=$(firmar user_ensayoIntegral)
contiene "y entra como la persona inventada" "$(mi_sesion "$vinculado")" '"perfil":"encargado"'
de_ese_usuario="persona_id = (SELECT id FROM persona WHERE sujeto = 'user_ensayoIntegral')"
sql "UPDATE membresia SET estado = 'revocada' WHERE $de_ese_usuario" > /dev/null
contiene "la baja rige en el pedido siguiente" "$(mi_sesion "$vinculado")" '"accesos":[]'
sql "UPDATE membresia SET estado = 'activa' WHERE $de_ese_usuario" > /dev/null
ingreso=$(pedir -D - -o /dev/null "$sitio/ingresar" | tr -d '\r')
contiene "la pantalla de ingreso responde" "$ingreso" " 200"
contiene "y solo ella admite a Clerk" "$ingreso" "https://identidad.ensayo.invalid"
no_contiene "la portada no lo admite" "$(pedir -D - -o /dev/null "$sitio/")" "identidad.ensayo.invalid"
no_contiene "el panel sin sesión no se muestra" "$(codigo "$sitio/panel")" 200
no_contiene "los registros no guardan el token" "$(c logs 2>&1)" "$token"

echo "   Fotos privadas (${SECONDS} s)"
marca=METADATO-DE-ENSAYO
foto() { # bytes de un JPEG inventado con la marca en EXIF; el tamaño, en megapíxeles
  c exec -T api python - "$marca" "${1:-1}" << 'PY'
import sys
from io import BytesIO
from PIL import Image
lado = int((float(sys.argv[2]) * 1e6) ** 0.5)
exif = Image.Exif()
exif[0x010E] = sys.argv[1]
salida = BytesIO()
Image.effect_noise((lado, lado), 40).convert("RGB").save(salida, "JPEG", quality=95, exif=exif)
sys.stdout.buffer.write(salida.getvalue())
PY
}
norte=$(sql "SELECT id FROM agencia WHERE slug = 'ensayo-norte'")
borrador=$(sql "SELECT id FROM revision WHERE agencia_id = '$norte' AND estado = 'borrador' LIMIT 1")
de_fotos="$sitio/api/v1/agencias/$norte/archivos"
# En el contenedor: Git Bash no tiene /proc/sys/kernel/random/uuid.
nueva_clave() { c exec -T api python -c 'import uuid; print(uuid.uuid4())'; }
subir() { pedir -X POST -H "Authorization: Bearer $token" -H "Idempotency-Key: $1" -H "X-Revision-Id: $borrador" -H 'Content-Type: image/jpeg' --data-binary @- -w '\n%{http_code}' "$de_fotos"; }
# Antes de la tubería: adentro, el comando consumiría la foto.
clave_1=$(nueva_clave)
clave_2=$(nueva_clave)
subida=$(foto 8 | subir "$clave_1")
igual "una foto de 8 MP entra por la entrada" "$(echo "$subida" | tail -n 1)" 201
archivo=$(echo "$subida" | head -n 1 | grep -oE '"id":"[^"]+"' | cut -d'"' -f4)
esperar "el trabajador deja la copia lista" listo sql "SELECT estado FROM archivo WHERE id = '$archivo'"
contiene "y mide cuánto tardó" "$(c logs --no-log-prefix worker)" '"mensaje": "Copia preparada"'
copia=$(pedir -H "Authorization: Bearer $token" -D - -o /dev/null "$de_fotos/$archivo/contenido" | tr -d '\r' | tr '[:upper:]' '[:lower:]')
contiene "la copia se ve" "$copia" " 200"
contiene "como JPEG" "$copia" "content-type: image/jpeg"
contiene "sin guardarse en el camino" "$copia" "cache-control: no-store"
no_contiene "y sin la marca del original" "$(pedir -H "Authorization: Bearer $token" "$de_fotos/$archivo/contenido" | tr -d '\0')" "$marca"
original=$(sql "SELECT clave FROM archivo WHERE id = '$archivo'")
sin_firma() { c exec -T api python -c "import sys, urllib.request, urllib.error
try:
    urllib.request.urlopen(sys.argv[1], timeout=5)
    print(200)
except urllib.error.HTTPError as error:
    print(error.code)" "$1"; }
igual "el original no se lee sin firma" "$(sin_firma "http://almacen:3900/inmorural-fotos/$original")" 403
igual "la cubeta no se lista sin firma" "$(sin_firma "http://almacen:3900/inmorural-fotos")" 403
igual "la administración del almacén pide su token" "$(sin_firma "http://almacen:3903/v2/GetClusterStatus")" 403
c exec -T web node -e "require('node:net').connect(3900,'almacen').on('connect',()=>process.exit(0)).on('error',()=>process.exit(3));setTimeout(()=>process.exit(3),3000)" \
  && falla "la web llegó al almacén" || ok "la web no llega al almacén"
# La entrada puede cortar el envío al ver el tamaño: curl avisa, y alcanza con la respuesta.
enorme=$(head -c 12000000 /dev/zero | subir "$clave_2" 2> /dev/null || true)
igual "más de 10 MiB se rechaza en la entrada" "$(echo "$enorme" | tail -n 1)" 413
contiene "con el formato del contrato" "$enorme" '"code":"demasiado_grande"'

echo "   Almacén caído y recuperado (${SECONDS} s)"
# La foto llega con el trabajador detenido, y el almacén cae antes de que la tome.
c stop worker > /dev/null 2>&1
clave_3=$(nueva_clave)
subida=$(foto 1 | subir "$clave_3")
archivo_2=$(echo "$subida" | head -n 1 | grep -oE '"id":"[^"]+"' | cut -d'"' -f4)
c stop almacen > /dev/null 2>&1
# Con `start`, Compose también arrancaría el almacén.
c up -d --no-deps worker > /dev/null 2>&1
igual "el almacén está detenido" "$(c ps --status running --services | grep -cx almacen || true)" 0
de_la_foto="FROM trabajo WHERE recurso_id = '$archivo_2'"
esperar "sin almacén, la tarea falla y espera" "pendiente 1" sql "SELECT estado || ' ' || intentos $de_la_foto"
igual "y la foto sigue pendiente" "$(sql "SELECT estado FROM archivo WHERE id = '$archivo_2'")" pendiente
c up --wait --no-deps almacen > /dev/null 2>&1
sql "UPDATE trabajo SET disponible_en = now() WHERE recurso_id = '$archivo_2'" > /dev/null
esperar "al volver, el trabajador la completa" "completo 2" sql "SELECT estado || ' ' || intentos $de_la_foto"
igual "y la foto queda lista" "$(sql "SELECT estado FROM archivo WHERE id = '$archivo_2'")" listo
recuperar() { c exec -T worker python -m inmorural_worker.recuperacion "$@" 2>&1 || true; }
sql "UPDATE trabajo SET estado = 'revision' WHERE recurso_id = '$archivo_2'" > /dev/null
contiene "el comando lista lo que quedó en revisión" "$(recuperar tareas "$norte")" "recurso $archivo_2"
contiene "y lo devuelve a la cola" "$(recuperar reintentar "$norte" "$(sql "SELECT id $de_la_foto")")" "La tarea volvió a la cola"
esperar "que lo atiende sin cambiar la foto" "completo 3 listo" sql "SELECT t.estado || ' ' || t.intentos || ' ' || a.estado FROM trabajo t JOIN archivo a ON a.id = t.recurso_id WHERE a.id = '$archivo_2'"
contiene "y lista las fotos a medias" "$(recuperar fotos "$norte")" "Fallidas: 0"

echo "6. Persistencia (${SECONDS} s)"
sql "CREATE TABLE ensayo_persistencia (dato text); INSERT INTO ensayo_persistencia VALUES ('se conserva')"
c up --wait --force-recreate --no-deps api > /dev/null 2>&1
igual "el dato sigue al recrear la API" "$(sql 'SELECT dato FROM ensayo_persistencia')" "se conserva"
c up --wait --force-recreate --no-deps base > /dev/null 2>&1
id_base=$(c ps -q base)
igual "el dato sigue al recrear la base" "$(sql 'SELECT dato FROM ensayo_persistencia')" "se conserva"
c up --wait --force-recreate --no-deps almacen > /dev/null 2>&1
token=$(firmar vendedor-norte)
igual "la foto sigue al recrear el almacén" "$(codigo -H "Authorization: Bearer $token" "$de_fotos/$archivo/contenido")" 200

echo "7. Base caída y recuperada (${SECONDS} s)"
esperar "la API está lista antes de la caída" 200 codigo "$sitio/salud/listo"
arranque=$(docker inspect -f '{{.State.StartedAt}}' "$(c ps -q api)")
c stop base > /dev/null 2>&1
esperar "la API deja de estar lista" 503 codigo "$sitio/salud/listo"
# Desde C-09 esas rutas son fichas públicas: sin base la API no puede confirmarlas, y la web responde
# «no disponible» en lugar de mostrar una muestra, dar 500 o darlas por inexistentes.
igual "con la base caída, la ficha pública responde no disponible" "$(rutas_de_muestra)" "503 503"
igual "la API sigue viva" "$(codigo "$sitio/salud/vivo")" 200
no_contiene "no revela detalles" "$(pedir "$sitio/salud/listo")" "base:5432"
c up --wait --no-deps base > /dev/null 2>&1
esperar "la API se recupera" 200 codigo "$sitio/salud/listo"
igual "sin reiniciar la API" "$(docker inspect -f '{{.State.StartedAt}}' "$(c ps -q api)")" "$arranque"

echo "8. API caída y recuperada (${SECONDS} s)"
esperar "la web informa que funciona" "En venta ahora" titulo_visible
c stop api > /dev/null 2>&1
esperar "la web informa que no pudo conectarse" "No pudimos conectarnos" titulo_visible
contiene "la entrada responde con el formato del contrato" "$(pedir "$sitio/api/v1/me")" '"code":"no_disponible"'
c up --wait --no-deps api > /dev/null 2>&1
esperar "la web se recupera" "En venta ahora" titulo_visible

echo "9. Registros y trazas (${SECONDS} s)"
# Un solo contenedor en la red de almacenes. Cada consulta conserva su propio proceso.
lector=$(c run -d --rm --no-deps --entrypoint sleep buscar infinity)
senuelo=3515550199
en_python=$(c exec -T api python -c 'from inmorural_comun.telemetria import PERMITIDOS; print(*sorted(PERMITIDOS))')
en_collector=$(grep -oE '(span|log)\.attributes, \[.*\]' infra/telemetria/collector.yaml |
  while read -r lista; do echo "$lista" | grep -oE '"[^"]+"' | tr -d '"' | LC_ALL=C sort | paste -sd' '; done)
igual "la lista de datos permitidos es la misma en el Collector" "$en_collector" "$en_python"$'\n'"$en_python"
sql "CREATE TABLE ensayo_senuelo (dato text UNIQUE); INSERT INTO ensayo_senuelo VALUES ('$senuelo')"
sql "INSERT INTO ensayo_senuelo VALUES ('$senuelo')" > /dev/null 2>&1 && falla "se aceptó un dato repetido" || ok "la base rechaza un dato repetido"
igual "la web no llega a los almacenes" "$(c exec -T web node -e "fetch('http://loki:3100/ready').then(()=>console.log('llega'),()=>console.log('no llega'))")" "no llega"
igual "ni a las alertas" "$(c exec -T web node -e "Promise.allSettled(['prometheus:9090','alertmanager:9093','avisos:8080'].map((d)=>fetch('http://'+d))).then((r)=>console.log(r.filter((x)=>x.status==='fulfilled').length))")" 0
igual "los almacenes no llegan a la base" "$(consultar <<< "import{connect}from'node:net';const s=connect(5432,'base');s.on('connect',()=>{console.log('llega');process.exit()}).on('error',()=>{console.log('no llega');process.exit()})")" "no llega"
cuerpo=$(pedir -A "$senuelo" -H "Cookie: s=$senuelo" -H "Authorization: Bearer $senuelo" -H "traceparent: 00-0123456789abcdef0123456789abcdef-0123456789abcdef-01" "$sitio/api/v1/$senuelo?tel=$senuelo")
traza=$(echo "$cuerpo" | grep -oE '[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}')
no_contiene "el visitante no elige el identificador" "$traza" "01234567-89ab"
contiene "la entrada anota el mismo identificador" "$(c logs --no-log-prefix entrada)" "$(echo "$traza" | tr -d -)"
esperar_registro "el identificador de un error encuentra su registro" "$traza" "Pedido atendido"
contiene "y su traza" "$(buscar "$traza")" "inmorural-api GET"
pedir -A "$senuelo" "$sitio/?tel=$senuelo" > /dev/null
pagina=$(c logs --no-log-prefix entrada | grep 'GET 200' | tail -n 1 | sed 's/.* //')
esperar_registro "la página y la API comparten la traza" "$pagina" "inmorural-api GET /salud/listo"
contiene "con la etapa de la base" "$(buscar "$pagina")" "base.control"
# Un envío directo, sin el filtro de los servicios.
# shellcheck disable=SC2016 # las variables son de JavaScript
c exec -T web node -e '
const N = process.argv[1], dato = (key, v) => ({ key, value: { stringValue: v } });
const t = `${Date.now()}000000`, atributos = [dato("http.route", "/directo"), dato("telefono", N)];
const recurso = (n) => ({ attributes: [dato("service.name", n), dato("host.name", N)] });
const base = (id) => ({ traceId: id.repeat(32), spanId: id.repeat(16), attributes: atributos });
const enviar = (que, cuerpo) => fetch(`http://collector:4318/v1/${que}`, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(cuerpo) });
for (const [nombre, id] of [["inmorural-api", "e"], ["ajeno", "f"]]) {
  enviar("traces", { resourceSpans: [{ resource: recurso(nombre), scopeSpans: [{ spans: [{ ...base(id), name: "directo", kind: 1, startTimeUnixNano: t, endTimeUnixNano: t, events: [{ name: "e", timeUnixNano: t, attributes: atributos }], status: { code: 2, message: N } }] }] }] });
  enviar("logs", { resourceLogs: [{ resource: recurso(nombre), scopeLogs: [{ logRecords: [{ ...base(id), timeUnixNano: t, severityText: "info", body: { stringValue: "directo" } }] }] }] });
}' "$senuelo"
esperar_registro "el Collector guarda lo permitido de un envío directo" "$(printf 'e%.0s' {1..32})" "info directo http_route=/directo"
contiene "y descarta un servicio desconocido" "$(buscar "$(printf 'f%.0s' {1..32})")" "Registros: 0"
# Un catálogo pedido muchas veces a la vez: la API rechaza el exceso y el rechazo se cuenta.
rechazos=''
for _ in $(seq 1 10); do
  # Directo a la API: la entrada deja pasar menos de un origen que lo que la API reparte.
  rechazos=$(c exec -T web node -e "Promise.all(Array.from({ length: 90 }, () => fetch('http://api:8000/api/v1/publico/ensayo-saturada/ofertas').then((r) => r.status))).then((c) => console.log([...new Set(c)].sort().join(' ')))")
  case "$rechazos" in *429*) break ;; esac
done
contiene "el exceso de una inmobiliaria recibe un 429" "$rechazos" 429
rechazados=$(consultar <<'JS'
const url = "http://prometheus:9090/api/v1/series?match[]=inmorural_cupos_rechazados_total";
let series = [];
for (let i = 0; i < 45 && !series.length; i++) {
  series = (await (await fetch(url)).json()).data;
  await new Promise((r) => setTimeout(r, 1000));
}
console.log(series.map((s) => `${s.cupo} ${s.exported_job} ${Object.keys(s).filter((k) => !["__name__", "job", "instance"].includes(k)).sort()}`).join());
JS
)
igual "y se cuenta por tipo, sin decir de quién" "$rechazados" "catalogo inmorural-api cupo,exported_job"
guardado=$(consultar "$senuelo" <<'JS'
const leer = async (url) => (await fetch(url)).text();
const desde = new URLSearchParams({ query: '{service_name=~".+"}', since: "24h", limit: "5000" });
let todo = await leer(`http://loki:3100/loki/api/v1/query_range?${desde}`);
const ahora = Date.now();
const jaeger = "http://jaeger:16686/api/v3";
const { services } = JSON.parse(await leer(`${jaeger}/services`));
for (const servicio of services)
  todo += await leer(`${jaeger}/traces?${new URLSearchParams({
    "query.service_name": servicio,
    "query.start_time_min": new Date(ahora - 864e5).toISOString(),
    "query.start_time_max": new Date(ahora).toISOString(),
    "query.num_traces": "1000",
  })}`);
const prometheus = "http://prometheus:9090/api/v1/series?match[]=";
let metricas = "";
// Se calculan cada 15 s y se leen cada 15 s.
for (let i = 0; i < 45 && !metricas.includes("base.control"); i++) {
  metricas = await leer(prometheus + encodeURIComponent('{__name__=~".+"}'));
  await new Promise((r) => setTimeout(r, 1000));
}
todo += metricas + (await leer("http://alertmanager:9093/api/v2/alerts"));
console.log(services.sort().join(), metricas.includes('"http_route":"/salud/listo"'), todo.includes("Pedido atendido"), todo.includes('"resourceSpans"'), todo.includes(process.argv[2]));
JS
)
# Desde C-11a el trabajador atiende fotos y también deja trazas.
igual "hay métricas, registros y trazas guardados, y ningún dato señuelo" "$guardado" "inmorural-api,inmorural-trabajador,inmorural-web true true true false"
no_contiene "tampoco en la salida de los servicios" "$(c logs)" "$senuelo"
contiene "los registros se guardan 14 días" "$(consultar <<< "console.log(await(await fetch('http://loki:3100/config')).text())" | tr -d '\n')" "retention_period: 2w"
contiene "con el borrado activo" "$(consultar <<< "console.log(await(await fetch('http://loki:3100/config')).text())")" "retention_enabled: true"

echo "   Tarea en segundo plano (${SECONDS} s)"
# La tarea de ensayo no tiene foto: el trabajador en marcha no la toma mientras dura la prueba.
export INMORURAL_TRABAJADOR_SIN_TAREAS=1
c up --wait --no-deps --force-recreate worker > /dev/null 2>&1
comando=$(sql "INSERT INTO comando (agencia_id, id, persona_id, clave, operacion, firma, estado)
  SELECT agencia_id, gen_random_uuid(), persona_id, gen_random_uuid(), 'E02_01', 'ensayo', 'pendiente' FROM membresia
  WHERE agencia_id = (SELECT id FROM agencia WHERE slug = 'ensayo-norte') LIMIT 1 RETURNING id")
agencia=$(sql "SELECT agencia_id FROM comando WHERE id = '$comando'")
tarea=$(c exec -T api python - "$agencia" "$comando" << 'PY' | tail -n 1
import sys
from uuid import UUID, uuid4
from sqlalchemy import text
from inmorural_api.db.grupos import Grupos
from inmorural_api.trabajos import encolar
from inmorural_comun.telemetria import iniciar, tramo_de_pedido
telemetria, grupos = iniciar("inmorural-api"), Grupos.abrir()
agencia, comando, recurso = UUID(sys.argv[1]), UUID(sys.argv[2]), uuid4()
with tramo_de_pedido("POST", None), grupos.escritura.transaccion(agencia=agencia) as conexion:
    encolar(conexion, agencia=agencia, comando=comando, tipo="preparar_copia", recurso=recurso)
    tarea = conexion.scalar(text("SELECT id FROM trabajo WHERE recurso_id = :r"), {"r": recurso})
telemetria.cerrar()
grupos.cerrar()
print(tarea)
PY
)
c exec -T worker python - > /dev/null << 'PY'
from inmorural_comun.base import Grupo, crear_motor
from inmorural_comun.telemetria import iniciar
from inmorural_worker.cola import atender_la_siguiente
class Ensayo:
    def preparar(self, trabajo): ...
    def confirmar(self, conexion, trabajo, resultado): ...
telemetria, motor = iniciar("inmorural-trabajador"), crear_motor()
grupo = Grupo(motor, conexiones=1, cola=0, solo_lectura=False)
assert atender_la_siguiente(grupo, {"preparar_copia": Ensayo()})
telemetria.cerrar()
motor.dispose()
PY
igual "el trabajador completa una tarea de la API" "$(sql "SELECT estado || ' ' || intentos FROM trabajo WHERE id = '$tarea'")" "completo 1"
esperar_registro "su comando encuentra la tarea" "$comando" "inmorural-trabajador info Tarea completa"
contiene "y el pedido que la creó" "$(buscar "$comando")" "inmorural-api info Tarea pedida"
contiene "con las trazas de los dos" "$(buscar "$comando")" "inmorural-trabajador tarea"

# El trabajador cae con la tarea tomada: al vencer el plazo, otro la retoma.
sql "UPDATE trabajo SET estado = 'pendiente', intentos = 0, disponible_en = now() WHERE id = '$tarea'" > /dev/null
c exec -T worker python - > /dev/null 2>&1 << 'PY' &
import time
from inmorural_comun.base import Grupo, crear_motor
from inmorural_worker.cola import atender_la_siguiente
class Trabada:
    def preparar(self, trabajo): time.sleep(600)
    def confirmar(self, conexion, trabajo, resultado): ...
atender_la_siguiente(Grupo(crear_motor(), conexiones=1, cola=0, solo_lectura=False), {"preparar_copia": Trabada()})
PY
esperar "el trabajador toma la tarea" "procesando 1" sql "SELECT estado || ' ' || intentos FROM trabajo WHERE id = '$tarea'"
c kill worker > /dev/null 2>&1
wait || true
igual "la tarea sigue tomada tras el corte" "$(sql "SELECT estado || ' ' || intentos FROM trabajo WHERE id = '$tarea'")" "procesando 1"
sql "UPDATE trabajo SET disponible_en = now() WHERE id = '$tarea'" > /dev/null
c up --wait --no-deps worker > /dev/null 2>&1
c exec -T worker python - > /dev/null << 'PY'
from inmorural_comun.base import Grupo, crear_motor
from inmorural_worker.cola import atender_la_siguiente
class Ensayo:
    def preparar(self, trabajo): ...
    def confirmar(self, conexion, trabajo, resultado): ...
assert atender_la_siguiente(Grupo(crear_motor(), conexiones=1, cola=0, solo_lectura=False), {"preparar_copia": Ensayo()})
PY
igual "y la retoma en un segundo intento" "$(sql "SELECT estado || ' ' || intentos FROM trabajo WHERE id = '$tarea'")" "completo 2"
unset INMORURAL_TRABAJADOR_SIN_TAREAS
c up --wait --no-deps --force-recreate worker > /dev/null 2>&1

echo "   Demora real y su aviso (${SECONDS} s)"
plazos=$(mktemp -d)
plazos_docker=$(if command -v cygpath > /dev/null; then cygpath -m "$plazos"; else echo "$plazos"; fi)
acortar_plazos "$plazos" "$plazos_docker"
docker compose -f infra/compose.yml -f "$plazos_docker/rapido.yml" up -d --no-deps --force-recreate collector prometheus alertmanager > /dev/null 2>&1
aviso() { c logs --no-log-prefix avisos | grep "\"alerta\":\"LecturasLentas\".*\"estado\":\"$1\"" | tail -n 1 | grep -oE '"estado":"[a-z]+"'; }
# Con la tabla tomada 1,2 s por vez, las lecturas esperan sin llegar al límite de la consulta.
# Los dos bucles corren dentro de los contenedores: entrar en cada vuelta demora más que el bloqueo.
# shellcheck disable=SC2016 # las variables son del contenedor
c exec -T base sh -c 'n=0; while [ ! -e /tmp/basta ] && [ $((n += 1)) -le 200 ]; do
  psql -qtAX -U inmorural -d inmorural -c "BEGIN; LOCK TABLE oferta IN ACCESS EXCLUSIVE MODE; SELECT pg_sleep(1.2); COMMIT"
done' > /dev/null 2>&1 < /dev/null &
# shellcheck disable=SC2016
c exec -T entrada sh -c 'n=0; while [ ! -e /tmp/basta ] && [ $((n += 1)) -le 400 ]; do
  curl -sS --max-time 10 --cacert /run/claves/certificado.pem --resolve inmorural.localhost:8443:127.0.0.1 \
    --parallel -o /dev/null -o /dev/null -o /dev/null -o /dev/null -o /dev/null "$1?a=1" "$1?a=2" "$1?a=3" "$1?a=4" "$1?a=5"
  sleep 0.1
done' sh "$sitio/api/v1/publico/ensayo-norte/ofertas/no-existe" > /dev/null 2>&1 < /dev/null &
intentos=100 esperar "una demora en la base avisa" '"estado":"activa"' aviso activa
for servicio in base entrada; do c exec -T "$servicio" touch /tmp/basta; done
intentos=100 esperar "y se normaliza al quitarla" '"estado":"normalizada"' aviso normalizada
wait || true
rm -rf "${plazos:?}"
c up -d --no-deps --force-recreate collector prometheus alertmanager > /dev/null 2>&1

echo "   Recolección caída y recuperada (${SECONDS} s)"
c stop -t 5 collector > /dev/null 2>&1
# Se mide adentro: entrar al contenedor por cada pedido puede demorar más que el pedido.
pedidos=(); for _ in $(seq 20); do pedidos+=(-o /dev/null "$sitio/salud/listo"); done
atendidos=$(pedir -w '%{http_code} %{time_total}\n' "${pedidos[@]}" || true)
igual "sin el Collector no falla ningún pedido" "$(grep -c '^200 ' <<< "$atendidos" || true)" 20
total=$(awk '{ t += $2 } END { printf "%.1f", t }' <<< "$atendidos")
awk -v t="$total" 'BEGIN { exit !(t < 20) }' && ok "y se atiende igual ($total s los 20)" || falla "sin el Collector se demora ($total s)"
# Si alguno se traba, Docker lo corta a los 18 s y sale con 137.
c stop -t 18 api worker web > /dev/null 2>&1
salidas=$(for servicio in api worker web; do docker inspect -f '{{.State.ExitCode}}' "$(c ps -aq "$servicio")"; done | paste -sd' ')
no_contiene "sin el Collector, el apagado no se traba (salidas: $salidas)" "$salidas" 137
# Sin el Collector, comprobar cada tramo del arranque. No abrir la portada
# mientras se restablecen la API y su nombre en la red.
c start api worker > /dev/null 2>&1
esperar "la API reinicia sin el Collector" 200 codigo "$sitio/salud/listo"
api_reiniciada=$(c ps -q api)
desde_reinicio=$(docker inspect -f '{{.State.StartedAt}}' "$api_reiniciada")
c start web > /dev/null 2>&1
esperar "y los servicios arrancan" "En venta ahora" titulo_visible
# El tiempo de arranque de la web no debe recortar la ventana de observación.
avisos_desde_reinicio() {
  sleep 3
  docker logs --since "$desde_reinicio" "$api_reiniciada" 2>&1 | grep -c "Envío de registros interrumpido"
}
esperar "la API avisa el corte una sola vez" 1 avisos_desde_reinicio
c start collector > /dev/null 2>&1
sleep 2
traza=$(pedir "$sitio/api/v1/vuelve" | grep -oE '[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}')
esperar_registro "al volver, el envío se reanuda solo" "$traza" "Pedido atendido"
docker stop -t 2 "$lector" > /dev/null
unset lector

fi # servicios

if en pruebas; then
# La tabla que la sección 10 comprueba la crea la 6, que acá no corre.
[ "$grupo" = todo ] || sql "CREATE TABLE ensayo_persistencia (dato text); INSERT INTO ensayo_persistencia VALUES ('se conserva')"
echo "10. Entrega, versiones defectuosas y reversión (${SECONDS} s)"
en_marcha() { docker inspect -f '{{.Config.Image}} {{.State.StartedAt}}' "$(c ps -q "$1")"; }
norte=$(sql "SELECT id FROM agencia WHERE slug = 'ensayo-norte'")
escribir_y_leer() { # código del inmueble; entra con el usuario de la API
  c exec -T -e AGENCIA="$norte" -e CODIGO="$1" api python - << 'PY'
import os
from uuid import UUID, uuid4
from sqlalchemy import text
from inmorural_api.db.grupos import Grupos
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
igual "la versión A escribe y lee" "$(escribir_y_leer ENSAYO-A)" 3
bash infra/pruebas/prueba-entrega.sh
bash infra/pruebas/prueba-destinos.sh
rutas_iniciales=$(docker exec "$id_entrada" sha256sum /tmp/rutas.inc) || falla "no se pudo leer la entrada inicial"
comprobar_relevo() {
  igual "se conserva la entrada durante $1" "$(c ps -q entrada)" "$id_entrada"
  docker exec "$id_entrada" test ! -d /tmp/relevo || falla "quedó un relevo pendiente"
  igual "se restauran las rutas originales después de $1" "$(docker exec "$id_entrada" sha256sum /tmp/rutas.inc)" "$rutas_iniciales"
  igual "sin candidatas después de $1" "$(docker ps -aq --filter "label=com.docker.compose.project=$COMPOSE_PROJECT_NAME" --filter label=com.docker.compose.oneoff=True)" ""
}
entrega_medida "$version_b" A-B || falla "la entrega de B o su continuidad"
comprobar_relevo A-B
contiene "versión B en marcha" "$(en_marcha api)" "inmorural-api:$version_b"
igual "la base está en la migración de B" "$(sql 'SELECT version_num FROM alembic_version')" "$rev_b"
igual "la versión B escribe y lee" "$(escribir_y_leer ENSAYO-B)" 4
traza=$(pedir "$sitio/api/v1/entregada" | grep -oE '[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}')
esperar_registro "la versión B envía sus registros" "$traza" "Pedido atendido"
sana=$(en_marcha api)
rechazo=$(bash infra/entregar.sh "$version_c" 2>&1 && echo ENTREGADA || true)
contiene "una API defectuosa se rechaza" "$rechazo" "una candidata no quedó lista"
rechazo=$(bash infra/entregar.sh "$version_d" 2>&1 && echo ENTREGADA || true)
contiene "una migración defectuosa se nombra" "$rechazo" "$rev_d"
contiene "y se rechaza" "$rechazo" "falló el paso migraciones"
igual "la versión sana nunca dejó de atender" "$(en_marcha api) $(codigo "$sitio/salud/listo")" "$sana 200"
igual "no quedan candidatas" "$(docker ps -q --filter "label=com.docker.compose.project=$COMPOSE_PROJECT_NAME" --filter label=com.docker.compose.oneoff=True)" ""
entrega_medida "$version_a" B-A || falla "la vuelta de A o su continuidad"
comprobar_relevo B-A
for i in "${imagenes[@]}"; do contiene "versión A de vuelta en $i" "$(en_marcha "$i")" "inmorural-$i:$version_a"; done
igual "la base conserva la migración de B" "$(sql 'SELECT version_num FROM alembic_version')" "$rev_b"
igual "la versión A escribe y lee con ese esquema" "$(escribir_y_leer ENSAYO-A2)" 5
igual "los datos se conservan" "$(sql 'SELECT dato FROM ensayo_persistencia')" "se conserva"
esperar "la web funciona tras volver atrás" "En venta ahora" titulo_visible
fi # pruebas
