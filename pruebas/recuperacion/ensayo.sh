#!/usr/bin/env bash
# Recuperación integral, de punta a punta, en proyectos temporales que se borran al terminar.
# Publica en dos inmobiliarias, corta el respaldo, da de baja, destruye el servidor, recupera,
# concilia y reabre. Mide contra los límites propuestos en D08. Desde la raíz:
#   bash pruebas/recuperacion/ensayo.sh
# Tarda unos 10 minutos y no toca tus datos. Necesita Python en el equipo.
# shellcheck disable=SC2015 # `ok` no falla y `falla` termina el script
set -euo pipefail
export MSYS_NO_PATHCONV=1

raiz() { if command -v cygpath > /dev/null; then cygpath -m "$1"; else echo "$1"; fi; }
temporal=$(mktemp -d)
export ENSAYO_CARPETA ENSAYO_RED
ENSAYO_CARPETA=$(raiz "$temporal")
ENSAYO_RED="inmorural-destino-$$"
export INMORURAL_VERSION="recuperacion-$$"
export INMORURAL_PUERTO_HTTP="${ENSAYO_PUERTO_HTTP:-18085}" INMORURAL_PUERTO_HTTPS="${ENSAYO_PUERTO_HTTPS:-18445}"
export INMORURAL_RESTAURACION_EXTRA=pruebas/recuperacion/red.yml
origen="inmorural-origen-$$"
recuperado="inmorural-recuperado-$$"
externo="inmorural-externo-$$"
export INMORURAL_PROYECTO=$recuperado
listas="$temporal/listas"
sitio=https://inmorural.localhost:8443
personas="https://inmorural.localhost:$INMORURAL_PUERTO_HTTPS"

o() { docker compose -p "$origen" -f infra/compose.yml -f "$INMORURAL_RESTAURACION_EXTRA" "$@"; }
r() { docker compose -p "$recuperado" -f infra/compose.yml -f "$INMORURAL_RESTAURACION_EXTRA" "$@"; }
e() { docker compose -p "$externo" -f infra/respaldos/ensayo/externo.yml "$@"; }
ok() { echo "  ok: $*"; }
falla() { echo "  FALLA: $*" >&2; exit 1; }
sql() { o exec -T base psql -qtAX -v ON_ERROR_STOP=1 -U inmorural -d inmorural -c "$1"; }
sqlr() { r exec -T base psql -qtAX -v ON_ERROR_STOP=1 -U inmorural -d inmorural -c "$1"; }
codigo() { r exec -T entrada curl -sS --max-time 15 --cacert /run/claves/certificado.pem --resolve inmorural.localhost:8443:127.0.0.1 -o /dev/null -w '%{http_code}' "$sitio$1"; }
pagina() { r exec -T entrada curl -sS --max-time 15 --cacert /run/claves/certificado.pem --resolve inmorural.localhost:8443:127.0.0.1 "$sitio$1"; }
rechaza() { # descripción, motivo esperado, comando...
  local texto=$1 motivo=$2 salida
  shift 2
  if salida=$("$@" 2>&1); then falla "$texto: no se rechazó"; fi
  case "$salida" in *"$motivo"*) ok "$texto" ;; *) echo "$salida" | tail -n 8 >&2; falla "$texto: se rechazó por otro motivo" ;; esac
}
personas_en() { # proyecto, paso; el estado del ensayo va por la entrada y la salida
  docker run --rm -i --user root --network "$1_entrada" -v "$1_claves_clerk_ensayo:/ensayo:ro" \
    -v "$(raiz "$PWD")/pruebas/recuperacion/circuito.py:/circuito.py:ro" \
    "inmorural-api:$INMORURAL_VERSION" python /circuito.py "$2" "$personas" < "$temporal/estado" > "$temporal/estado.nuevo" ||
    falla "$2"
  mv "$temporal/estado.nuevo" "$temporal/estado"
}
borrar() { docker compose -p "$1" -f infra/compose.yml -f infra/respaldos/restauracion.yml -f "$INMORURAL_RESTAURACION_EXTRA" --profile herramientas --profile ensayo --profile restauracion down -v --remove-orphans > /dev/null 2>&1 || true; }
terminar() {
  resultado=$?
  if [ "$resultado" -ne 0 ]; then
    r ps -a 2> /dev/null || true
    r logs --tail 15 base api respaldo 2> /dev/null || true
  fi
  borrar "$origen"
  borrar "$recuperado"
  e down -v --remove-orphans > /dev/null 2>&1 || true
  for i in api worker web entrada datos; do docker image rm "inmorural-$i:$INMORURAL_VERSION" > /dev/null 2>&1 || true; done
  rm -rf "${temporal:?}"
  [ "$resultado" -eq 0 ] && echo "Ensayo de recuperación: correcto (${SECONDS} s)" || echo "Ensayo de recuperación: con fallas"
}
trap terminar EXIT

echo "1. Destinos externos (${SECONDS} s)"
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
for cubeta in respaldos nuevos; do
  e run --rm -e ALMACEN_CUBETA=$cubeta preparar > /dev/null || falla "no se pudo preparar la cubeta $cubeta"
  cat > "$temporal/$cubeta" << FIN
URL=https://externo.ensayo:9443
REGION=garage
CUBETA=$cubeta
CLAVE_ID=$clave_id
CLAVE_SECRETA=$clave_secreta
CA_BASE64=$(base64 < "$temporal/tls/certificado.pem" | tr -d '\n')
FIN
done
ok "una cubeta para el servidor que se pierde y otra para el nuevo"

echo "2. El servidor, con dos inmobiliarias (${SECONDS} s)"
for servicio in preparacion base api worker web datos; do o --profile ensayo build -q "$servicio" > /dev/null; done
o up -d --wait base almacen api worker respaldo > /dev/null 2>&1 || falla "el origen no arrancó"
o run --rm -T datos > /dev/null 2>&1 || falla "no se cargaron los datos inventados"
o run --rm --no-deps -T claves-respaldo cargar < "$temporal/respaldos" > /dev/null
o run --rm --no-deps -T claves-respaldo exportar > "$temporal/claves"
echo '{}' > "$temporal/estado"
personas_en "$origen" preparar
publicado=$(sql "SELECT to_char(clock_timestamp() AT TIME ZONE 'UTC', 'YYYY-MM-DD HH24:MI:SS.US')")
marca() { o exec -T respaldo sh -c '. /opt/respaldos/comun.sh; configurar_fotos; rclone cat cifrado:marca' 2> /dev/null || true; }
for _ in $(seq 150); do [[ "$(marca)" > "$publicado" ]] && break; sleep 2; done
[[ "$(marca)" > "$publicado" ]] && ok "publicado y copiado afuera, fotos incluidas" || falla "no salió la copia"
personas_en "$origen" respuestas
segmento=$(sql 'SELECT pg_walfile_name(pg_switch_wal())')
for _ in $(seq 60); do [ "$(sql "SELECT last_archived_wal >= '$segmento' FROM pg_stat_archiver")" = t ] && break; sleep 1; done
[ "$(sql "SELECT last_archived_wal >= '$segmento' FROM pg_stat_archiver")" = t ] && ok "una respuesta preparada y otra ya copiada, también archivadas" || falla "no se archivó"

echo "3. Se corta el respaldo, siguen las bajas y se pierde el servidor (${SECONDS} s)"
e stop tls > /dev/null 2>&1
personas_en "$origen" bajas
ok "retiros en las dos, una reserva, una foto revocada y un acceso quitado, sin copia"
detectado=$(date -u +'%Y-%m-%d %H:%M:%S')
o kill > /dev/null 2>&1
borrar "$origen"
e start tls > /dev/null 2>&1

echo "4. Recuperar (${SECONDS} s)"
bash infra/recuperacion/recuperar.sh "$temporal/respaldos" "$temporal/claves" "$listas" "$detectado+00" > "$temporal/salida" 2>&1 || { tail -n 20 "$temporal/salida" >&2; falla "no se recuperó"; }
[ "$(docker ps --filter "label=com.docker.compose.project=$recuperado" --format '{{.Ports}}' | grep -c -- '->' || true)" = 0 ] && ok "restaurado, sin puertos publicados" || falla "quedó expuesto"
[ "$(r ps --services --status running | sort | tr '\n' ' ')" = "almacen api base " ] && ok "sin web ni trabajador" || falla "hay de más en marcha"
[ -f "$listas/ensayo-norte.csv" ] && [ -f "$listas/ensayo-sur.csv" ] && ok "una lista por inmobiliaria" || falla "faltan listas"
! grep -q 'ensayo-sur' "$listas/ensayo-norte.csv" && ok "sin cruzarse" || falla "la lista de Norte nombra a Sur"
rechaza "no se abre el panel sin un destino de respaldo nuevo" "Falta el destino de respaldo nuevo" bash infra/recuperacion/panel.sh "$listas"
rechaza "ni se acepta el del servidor perdido" "es el de la instalación que se perdió" r run --rm --no-deps -T claves-respaldo cargar < "$temporal/respaldos"
sed 's|^URL=.*|&/|' "$temporal/respaldos" > "$temporal/con-barra"
rechaza "aunque se escriba distinto" "es el de la instalación que se perdió" r run --rm --no-deps -T claves-respaldo cargar < "$temporal/con-barra"
r run --rm --no-deps -T claves-respaldo cargar < "$temporal/nuevos" > /dev/null
rechaza "ni con las listas sin completar" "falta decidir" bash infra/recuperacion/panel.sh "$listas"
rechaza "no se reabre sin pasar por el panel" "Primero hay que abrir el panel" bash infra/recuperacion/reabrir.sh "$listas"

echo "5. Panel abierto, público cerrado (${SECONDS} s)"
python pruebas/recuperacion/marcar.py "$(raiz "$listas")" "$(raiz "$temporal")/estado" && ok "las listas nombran cada baja perdida" || falla "falta una baja en las listas"
bash infra/recuperacion/panel.sh "$listas" > "$temporal/salida" 2>&1 || { tail -n 20 "$temporal/salida" >&2; falla "no se abrió el panel"; }
grep -q 'Suspendidas: 0 inmobiliarias y 1 accesos' "$temporal/salida" && ok "el acceso quitado se suspendió antes de abrir" || falla "no se suspendió el acceso"
personas_en "$recuperado" cerrado
ok "la API no muestra ni copia nada, y quien no tenía acceso no entra"
for ruta in /ensayo-norte /ensayo-norte/r-sigue /ensayo-norte/r-sigue/qr /ensayo-norte/r-sigue/recorrido /propiedades; do
  [ "$(codigo "$ruta")" = 503 ] && ok "$ruta avisa que no hay servicio" || falla "$ruta no está cerrada"
done
portada=$(pagina /)
case "$portada" in *"Campo del ensayo"* | *"Campo agrícola"*) falla "la portada muestra propiedades" ;; *"</html>"*) ok "la portada abre y no muestra ninguna" ;; *) falla "la portada no abre" ;; esac
[ "$(codigo /ingresar)" = 200 ] && ok "y se puede ingresar" || falla "no se puede ingresar"
r up -d --wait --no-build --force-recreate --no-deps api > /dev/null 2>&1
[ "$(codigo /ensayo-norte)" = 503 ] && ok "volver a levantar la API no lo abre" || falla "se abrió al recrear la API"

echo "6. Lo que no deja reabrir (${SECONDS} s)"
completa() { r exec -T respaldo sh -c '. /opt/respaldos/comun.sh; configurar_base; pgbackrest info --output=json | jq -e "[.[0].backup // [] | .[] | select(.type == \"full\")] | length > 0"' > /dev/null 2>&1; }
for _ in $(seq 100); do completa && break; sleep 2; done
completa || falla "no salió la copia completa al destino nuevo"
# Como si la restauración fuera posterior a esa copia: no sirve de respaldo de este entorno.
cp "$listas/tiempos.txt" "$temporal/tiempos"
echo "recuperado=$(($(date -u +%s) + 3600))" >> "$listas/tiempos.txt"
rechaza "sin una copia completa propia" "Todavía no hay una copia completa" bash infra/recuperacion/reabrir.sh "$listas"
cp "$temporal/tiempos" "$listas/tiempos.txt"
rechaza "con las bajas anotadas y sin cargar" "se anotó como baja y todavía no se cargó" bash infra/recuperacion/reabrir.sh "$listas"
personas_en "$recuperado" conciliar
ok "cada encargado cargó las suyas, con el panel de siempre"
copia=$(sqlr "SELECT a.copia FROM archivo a JOIN foto_revision f ON f.agencia_id = a.agencia_id AND f.archivo_id = a.id JOIN oferta x ON x.agencia_id = f.agencia_id AND x.revision_publica_id = f.revision_id WHERE x.referencia = 'r-sigue' AND a.estado = 'autorizado' LIMIT 1")
r run --rm --no-deps -T subir copyto "almacen:inmorural-fotos/$copia" "almacen:inmorural-fotos/aparte" > /dev/null
r run --rm --no-deps -T subir deletefile "almacen:inmorural-fotos/$copia" > /dev/null
rechaza "con una foto a la vista que no está" "falta en el almacén la foto" bash infra/recuperacion/reabrir.sh "$listas"
r run --rm --no-deps -T subir moveto "almacen:inmorural-fotos/aparte" "almacen:inmorural-fotos/$copia" > /dev/null
r stop almacen > /dev/null 2>&1
rechaza "con el almacén caído" "El almacén no responde" bash infra/recuperacion/reabrir.sh "$listas"
r start almacen > /dev/null 2>&1
for _ in $(seq 40); do [ "$(docker inspect -f '{{.State.Health.Status}}' "$(r ps -q almacen)")" = healthy ] && break; sleep 1; done
rechaza "con otra versión en marcha" "no está en marcha con la versión" env INMORURAL_VERSION=otra bash infra/recuperacion/reabrir.sh "$listas"
[ "$(codigo /ensayo-norte)" = 503 ] && ok "y sigue cerrado" || falla "se abrió en un intento rechazado"

echo "7. Reapertura (${SECONDS} s)"
echo "manual=$(($(date -u -d "$detectado+00" +%s) + 600))" >> "$listas/tiempos.txt"
bash infra/recuperacion/reabrir.sh "$listas" > "$temporal/salida" 2>&1 || { tail -n 20 "$temporal/salida" >&2; falla "no reabrió"; }
personas_en "$recuperado" abierto
ok "nada de lo dado de baja volvió, en ninguna de las dos"
ok "las respuestas anteriores a la baja no se pueden copiar"
ok "la cola terminó lo pendiente y no revivió la foto revocada"
[ "$(sqlr "SELECT count(*) FROM trabajo WHERE estado <> 'completo'")" = 0 ] && ok "sin tareas perdidas ni trabadas" || falla "quedaron tareas"
case "$(pagina /)" in *"Campo del ensayo"*) ok "la portada vuelve a mostrar lo confirmado" ;; *) falla "la portada no muestra lo confirmado" ;; esac
[ "$(codigo /ensayo-norte/r-sigue)" = 200 ] && ok "lo confirmado se ve" || falla "lo confirmado no se ve"
[ "$(sqlr 'SHOW archive_mode')" = on ] && ok "el recuperado ya se respalda solo" || falla "no archiva"
[ "$(r logs 2>&1 | grep -cE 'Martín Sosa|Lucía Ferreyra|Diego Peralta' || true)" = 0 ] && ok "los registros no nombran a nadie" || falla "hay nombres en los registros"
! grep -qE 'Martín|Lucía|r-retirada|R-RETIRADA' "$listas/acta.md" && ok "el acta no tiene nombres ni propiedades" || falla "el acta tiene datos de más"
grep '^|' "$listas/acta.md" | sed 's/^/  /'
grep -q 'Fuera' "$listas/acta.md" && falla "una medida supera su límite" || ok "dentro de los límites propuestos; D08 los tiene que aceptar"
