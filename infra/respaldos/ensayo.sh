#!/usr/bin/env bash
# Ensayo completo de respaldo y restauración, en proyectos temporales que se borran al terminar.
# Carga datos, los copia a un destino aparte, destruye el origen, restaura y mide la pérdida y el
# tiempo contra los límites propuestos (15 minutos y 4 horas). Desde la raíz:
#   bash infra/respaldos/ensayo.sh
# ENSAYO_DURACION: segundos escribiendo datos antes de destruir el origen (420 por defecto, más
# que el intervalo de copia de 5 minutos).
# shellcheck disable=SC2015 # `ok` no falla y `falla` termina el script
set -euo pipefail
export MSYS_NO_PATHCONV=1
duracion=${ENSAYO_DURACION:-420}
limite_perdida=900
limite_recuperacion=14400

raiz() { if command -v cygpath > /dev/null; then cygpath -m "$1"; else echo "$1"; fi; }
temporal=$(mktemp -d)
export ENSAYO_CARPETA ENSAYO_RED
ENSAYO_CARPETA=$(raiz "$temporal")
ENSAYO_RED="inmorural-destino-$$"
export INMORURAL_VERSION="respaldo-$$"
origen="inmorural-origen-$$"
restaurado="inmorural-restaurado-$$"
externo="inmorural-externo-$$"
extra=infra/respaldos/ensayo/red.yml

o() { docker compose -p "$origen" -f infra/compose.yml -f "$extra" "$@"; }
r() { docker compose -p "$restaurado" -f infra/compose.yml -f infra/respaldos/restauracion.yml -f "$extra" "$@"; }
e() { docker compose -p "$externo" -f infra/respaldos/ensayo/externo.yml "$@"; }
ok() { echo "  ok: $*"; }
falla() { echo "  FALLA: $*" >&2; exit 1; }
sql() { o exec -T base psql -qtAX -v ON_ERROR_STOP=1 -U inmorural -d inmorural -c "$1"; }
sqlr() { r exec -T base psql -qtAX -v ON_ERROR_STOP=1 -U inmorural -d inmorural -c "$1"; }
borrar_proyecto() {
  docker compose -p "$1" -f infra/compose.yml -f infra/respaldos/restauracion.yml -f "$extra" --profile herramientas --profile ensayo --profile restauracion down -v --remove-orphans > /dev/null 2>&1 || true
}
terminar() {
  resultado=$?
  if [ "$resultado" -ne 0 ]; then
    o logs --tail 20 respaldo base 2> /dev/null || true
    r logs --tail 20 base 2> /dev/null || true
  fi
  for p in "$origen" "$restaurado" "$restaurado-mal"; do borrar_proyecto "$p"; done
  e down -v --remove-orphans > /dev/null 2>&1 || true
  for i in api entrada datos; do docker image rm "inmorural-$i:$INMORURAL_VERSION" > /dev/null 2>&1 || true; done
  rm -rf "${temporal:?}"
  [ "$resultado" -eq 0 ] && echo "Ensayo de respaldo: correcto (${SECONDS} s)" || echo "Ensayo de respaldo: con fallas"
}
trap terminar EXIT

echo "1. Destino externo (${SECONDS} s)"
mkdir -p "$temporal/garage" "$temporal/clave" "$temporal/tls"
chmod 755 "$temporal" "$temporal"/*
openssl rand -hex 32 > "$temporal/garage/rpc_secret"
openssl rand -hex 32 > "$temporal/garage/admin_token"
clave_id="GK$(openssl rand -hex 12)"
clave_secreta=$(openssl rand -hex 32)
printf '%s' "$clave_id" > "$temporal/clave/almacen_clave_id"
printf '%s' "$clave_secreta" > "$temporal/clave/almacen_clave_secreta"
MSYS_NO_PATHCONV=0 MSYS2_ARG_CONV_EXCL='/CN=;subjectAltName' openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -days 2 \
  -subj "/CN=externo.ensayo" -addext "subjectAltName=DNS:externo.ensayo" \
  -keyout "$(raiz "$temporal")/tls/certificado.clave" -out "$(raiz "$temporal")/tls/certificado.pem" 2> /dev/null
chmod 644 "$temporal"/garage/* "$temporal"/clave/* "$temporal"/tls/*
e up -d tls > /dev/null 2>&1 || falla "el destino no arrancó"
e run --rm preparar > /dev/null || falla "no se pudo preparar el destino"
cat > "$temporal/destino" <<FIN
URL=https://externo.ensayo:9443
REGION=garage
CUBETA=respaldos
CLAVE_ID=$clave_id
CLAVE_SECRETA=$clave_secreta
CA_BASE64=$(base64 < "$temporal/tls/certificado.pem" | tr -d '\n')
FIN
ok "destino aparte, con TLS"

echo "2. Origen, primero sin destino (${SECONDS} s)"
for servicio in preparacion base api datos; do o --profile ensayo build -q "$servicio" > /dev/null; done
o run --rm -T migraciones > /dev/null 2>&1 || falla "no se pudo migrar"
o up -d --wait almacen respaldo > /dev/null 2>&1 || falla "el entorno no arrancó sin destino"
o up -d --no-deps collector > /dev/null 2>&1
grep -q 'SIN RESPALDOS' <<< "$(o logs respaldo 2>&1)" && ok "sin destino atiende y avisa que no hay respaldos" || falla "no avisa que no hay respaldos"
o run --rm -T datos > /dev/null 2>&1 || falla "no se cargaron los datos inventados"
sql 'CREATE TABLE ensayo_latido (en timestamptz PRIMARY KEY DEFAULT clock_timestamp())'

foto() { # sube un objeto y lo anota, como la API: primero el archivo
  local fila agencia id revision actor clave bytes=2048
  fila=$(sql "SELECT concat_ws(' ', r.agencia_id, gen_random_uuid(), r.id, m.id) FROM revision r JOIN membresia m USING (agencia_id) ORDER BY random() LIMIT 1")
  read -r agencia id revision actor <<< "$fila"
  clave="$agencia/$id/$revision/original"
  head -c "$bytes" /dev/urandom | o run --rm --no-deps -T subir rcat "almacen:inmorural-fotos/$clave" > /dev/null
  sql "INSERT INTO archivo (agencia_id, id, revision_origen_id, clave, tipo, bytes, actor_id) VALUES ('$agencia', '$id', '$revision', '$clave', 'image/jpeg', $bytes, '$actor')"
  echo "$clave"
}
primera=$(foto)

echo "3. Se carga el destino (${SECONDS} s)"
o run --rm --no-deps -T claves-respaldo cargar < "$temporal/destino" > /dev/null
o run --rm --no-deps -T claves-respaldo exportar > "$temporal/claves"
[ "$(grep -c . "$temporal/claves")" = 3 ] && ok "las tres claves de cifrado se pueden custodiar" || falla "no se exportaron las claves"
marca() { o exec -T respaldo sh -c '. /opt/respaldos/comun.sh; configurar_fotos; rclone cat cifrado:marca' 2> /dev/null || true; }
for _ in $(seq 180); do [ -n "$(marca)" ] && break; sleep 2; done
[ -n "$(marca)" ] && ok "primera copia completa y fotos en el destino" || falla "no salió la primera copia"

# Sin leer las claves nada se entiende: ni los nombres de las fotos.
crudo=$(o exec -T respaldo sh -c '. /opt/respaldos/comun.sh; configurar_fotos; rclone lsf -R "externo:respaldos"')
case "$crudo" in *"${primera%%/*}"*) falla "el destino muestra nombres de agencia" ;; *) ok "en el destino, las fotos van cifradas y con nombres cifrados" ;; esac
secretos=$(cut -d= -f2 "$temporal/claves"; echo "$clave_secreta")
[ "$(o logs 2>&1 | grep -cF "$secretos" || true)" = 0 ] && ok "los registros no contienen claves" || falla "hay claves en los registros"

echo "4. El destino deja de responder (${SECONDS} s)"
atraso() { o exec -T respaldo sh -c 'curl -sS http://collector:8889/metrics' | sed -nE 's/^inmorural_respaldo_atraso_seconds\{.*parte="base".*\} ([0-9]+).*/\1/p'; }
e stop tls > /dev/null 2>&1
sql 'INSERT INTO ensayo_latido DEFAULT VALUES'
sql 'SELECT pg_switch_wal()' > /dev/null
for _ in $(seq 60); do v=$(atraso); [ "${v:-0}" -ge 30 ] && break; sleep 3; done
[ "${v:-0}" -ge 30 ] && ok "el atraso del WAL llega a las métricas (${v} s)" || falla "el atraso no se informa"
e start tls > /dev/null 2>&1
for _ in $(seq 100); do v=$(atraso); [ "${v:-1}" = 0 ] && break; sleep 3; done
[ "${v:-1}" = 0 ] && ok "al volver, el WAL pendiente sale solo" || falla "quedó WAL sin salir ($v s)"

echo "5. Datos mientras se copia, ${duracion} s (${SECONDS} s)"
o run --rm --no-deps -T subir deletefile "almacen:inmorural-fotos/$primera" > /dev/null
borrada=$primera
fin=$((SECONDS + duracion)); proxima=0
while [ $SECONDS -lt $fin ]; do
  sql 'INSERT INTO ensayo_latido DEFAULT VALUES'
  if [ $SECONDS -ge $proxima ]; then foto > /dev/null; proxima=$((SECONDS + 60)); fi
  sleep 10
done
# La foto borrada en origen sigue anotada: su copia del destino tiene que alcanzar para restaurar.

[ "$(docker inspect -f '{{.RestartCount}}' "$(o ps -q respaldo)")" = 0 ] && ok "el servicio de respaldo no se cayó" || falla "el servicio de respaldo se cayó y volvió a arrancar"

echo "6. Se pierde el servidor (${SECONDS} s)"
perdida_en=$(sql 'SELECT extract(epoch FROM clock_timestamp())::bigint')
o kill > /dev/null 2>&1
borrar_proyecto "$origen"
desde=$SECONDS
INMORURAL_PROYECTO="$restaurado" INMORURAL_RESTAURACION_EXTRA=$extra \
  bash infra/respaldos/restaurar.sh "$temporal/destino" "$temporal/claves" || falla "la restauración falló"
recuperacion=$((SECONDS - desde))
ultimo=$(sqlr 'SELECT extract(epoch FROM max(en))::bigint FROM ensayo_latido')
ultima_foto=$(sqlr 'SELECT extract(epoch FROM max(creado_en))::bigint FROM archivo')
perdida=$((perdida_en - ultimo))
perdida_fotos=$((perdida_en - ultima_foto))
echo "  MEDIDA pérdida de datos: ${perdida} s; de fotos: ${perdida_fotos} s (límite ${limite_perdida} s)"
echo "  MEDIDA recuperación: ${recuperacion} s (límite ${limite_recuperacion} s)"
[ "$perdida" -le "$limite_perdida" ] && [ "$perdida_fotos" -le "$limite_perdida" ] && ok "pérdida dentro del límite" || falla "se pierde más de lo permitido"
[ "$recuperacion" -le "$limite_recuperacion" ] && ok "recuperación dentro del límite" || falla "tarda más de lo permitido"
[ -n "$(r run --rm --no-deps -T subir lsf "almacen:inmorural-fotos/$borrada")" ] && ok "lo borrado en origen se conservó" || falla "se perdió la foto borrada en origen"
publicados=$(docker ps --filter "label=com.docker.compose.project=$restaurado" --format '{{.Ports}}' | grep -c -- '->' || true)
corriendo=$(r ps --services --status running | sort | tr '\n' ' ')
[ "$publicados" = 0 ] && [ "$corriendo" = "almacen api base " ] && ok "sin puertos, sin trabajador ni web" || falla "quedó expuesto: $corriendo, $publicados puertos"
[ "$(sqlr 'SHOW archive_mode')" = off ] && ok "la restaurada no escribe en el destino" || falla "la restaurada archiva"
r exec -T api sh -c '[ ! -e /run/respaldo-claves ] && [ ! -e /run/respaldo ]' && ok "la API no tiene las claves de los respaldos" || falla "la API ve las claves"

echo "7. Lo que tiene que fallar (${SECONDS} s)"
r run --rm --no-deps -T subir deletefile "almacen:inmorural-fotos/$borrada" > /dev/null
salida=$(r run --rm --no-deps -T comprobar 2>&1) && falla "no notó una foto que falta"
case "$salida" in *"falta la foto $borrada"*) ok "una foto que falta hace fallar y la nombra" ;; *) falla "falló sin nombrar la foto" ;; esac
mal() { # descripción, claves, momento, motivo esperado
  if INMORURAL_PROYECTO="$restaurado-mal" INMORURAL_RESTAURACION_EXTRA=$extra \
    bash infra/respaldos/restaurar.sh "$temporal/destino" "$2" ${3:+"$3"} > "$temporal/mal.log" 2>&1; then
    falla "$1"
  fi
  grep -q "$4" "$temporal/mal.log" || { tail -n 15 "$temporal/mal.log" >&2; falla "$1: falló por otro motivo"; }
  echo "    $(grep -m 1 "$4" "$temporal/mal.log" | cut -c1-140)"
  borrar_proyecto "$restaurado-mal"
}
# Con otra clave pgBackRest descifra basura: según caiga, falla el cifrado o el formato.
for n in BASE_CLAVE FOTOS_CLAVE FOTOS_SAL; do echo "$n=$(openssl rand -hex 32)"; done > "$temporal/otras"
mal "restauró con otras claves" "$temporal/otras" '' 'No se pudo leer la marca'
ok "con otra clave falla (marca de las fotos)"
mal "restauró la base con otra clave" "$temporal/otras" ultimo 'CryptoError\|FormatError'
ok "con otra clave falla (base)"
# shellcheck disable=SC2016 # se expande dentro del contenedor
r run --rm --no-deps -T --entrypoint sh restaurar-fotos -c '. /opt/respaldos/comun.sh; configurar_fotos
  f=$(rclone lsf -R --files-only externo:respaldos/base/backup/inmorural | grep "F/pg_data/global/pg_control" | head -n 1)
  [ -n "$f" ] && head -c 4096 /dev/urandom | rclone rcat "externo:respaldos/base/backup/inmorural/$f"' || falla "no se pudo dañar la copia"
mal "restauró una copia dañada" "$temporal/claves" ultimo 'ERROR: \['
ok "con la copia dañada falla"
