#!/usr/bin/env bash
# Cambia de versión sin exponer una defectuosa. Desde la raíz:
#   bash infra/entregar.sh <version>
# Las imágenes tienen que existir con esa etiqueta. Para volver atrás, se usa con la versión anterior.
set -euo pipefail
export MSYS_NO_PATHCONV=1
version=${1:?Uso: bash infra/entregar.sh <version>}
historial=${INMORURAL_HISTORIAL:-infra/entregas.log}
candidatas=()
entrada=''
relevo=0
prefijo="ir-relevo-$$-$RANDOM"

c() { INMORURAL_VERSION=$version docker compose -f infra/compose.yml "$@"; }
anotar() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $1 version=$version anterior=${anterior:-ninguna}" | tee -a "$historial"; }
destinos() {
  docker exec -i "$entrada" sh -s -- "$1" "$prefijo-api" "$prefijo-web" < infra/entrada/relevo.sh
}
limpiar() {
  if [ "$relevo" = 1 ]; then
    if ! destinos volver; then
      trap - EXIT
      anotar "pendiente de normalizar la entrada"
      echo "Revisar la entrada $entrada. Se mantienen las candidatas de $prefijo para no cortar el servicio." >&2
      return 1
    fi
    relevo=0
  fi
  [ ${#candidatas[@]} -eq 0 ] || docker rm -f "${candidatas[@]}" > /dev/null
  candidatas=()
}
rechazar() { anotar "rechazada ($1)"; exit 1; }
trap limpiar EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

actual=$(c ps -q api)
anterior=$([ -z "$actual" ] || docker inspect -f '{{.Config.Image}}' "$actual" | sed 's/.*://')
docker image inspect "inmorural-api:$version" "inmorural-web:$version" "inmorural-worker:$version" > /dev/null ||
  rechazar "faltan imágenes de la aplicación"
imagen=$(docker image inspect -f '{{.Id}}' "inmorural-entrada:$version") || rechazar "falta la imagen inmorural-entrada"
# La de la base no sigue a la versión: solo cambia cuando cambia infra/respaldos/base.Dockerfile.
docker image inspect inmorural-base:18-pgbackrest-2.60 > /dev/null 2>&1 ||
  rechazar "falta la imagen de la base: docker compose -f infra/compose.yml build base"

# Crea las claves que sume la versión nueva; las existentes se conservan.
c run --rm --no-deps -T preparacion || rechazar "falló el paso preparacion"
# La versión en uso sigue atendiendo: las migraciones tienen que ser compatibles con ella.
c up --wait --no-build --no-deps base almacen > /dev/null 2>&1 || rechazar "la base o el almacén no están listos"
for paso in usuarios migraciones almacen-preparacion; do
  c run --rm --no-deps -T "$paso" || rechazar "falló el paso $paso"
done

# Sin los alias de servicio. La web candidata sigue consultando su propia API
# aunque se esté reemplazando el contenedor de Compose llamado "api".
for servicio in api worker web; do
  opciones=(--name "$prefijo-$servicio")
  case "$servicio" in
    worker) opciones+=(-e INMORURAL_TRABAJADOR_SIN_TAREAS=1) ;;
    web) opciones+=(-e "INMORURAL_API_URL=http://$prefijo-api:8000") ;;
  esac
  id=$(c run -d --no-deps "${opciones[@]}" "$servicio") || rechazar "no arrancó la candidata $servicio"
  candidatas+=("$id")
done
listas=0
for ((intento=0; intento<60; intento++)); do
  estados=$(docker inspect -f '{{.State.Status}} {{.State.Health.Status}}' "${candidatas[@]}") || break
  listas=0
  while IFS= read -r estado; do
    case "$estado" in
      "running healthy") ((listas+=1)) ;;
      "running starting") ;;
      *) break 2 ;;
    esac
  done <<< "$estados"
  [ "$listas" -eq 3 ] && break
  sleep 1
done
[ "$listas" -eq 3 ] || rechazar "una candidata no quedó lista"

# Una etiqueta distinta no obliga a cerrar los puertos. Comparar la imagen real
# y la configuración deseada calculada con la etiqueta de la entrada en uso.
misma_entrada() {
  local datos referencia actual_id huella deseada
  [ -n "$anterior" ] || return 1
  entrada=$(c ps -q entrada) || return 1
  [ -n "$entrada" ] || return 1
  datos=$(docker inspect -f '{{.Config.Image}} {{.Image}} {{index .Config.Labels "com.docker.compose.config-hash"}}' "$entrada") || return 1
  read -r referencia actual_id huella <<< "$datos"
  [[ $referencia == inmorural-entrada:* && $actual_id == "$imagen" && -n $huella ]] || return 1
  deseada=$(version=${referencia##*:} c config --hash entrada) || return 1
  [ "$deseada" = "entrada $huella" ]
}
servicios=(api worker web)
if misma_entrada; then
  relevo=1
  destinos subir || rechazar "no se pudo preparar el relevo"
else
  servicios+=(entrada)
fi
# Sin dependencias: los pasos previos ya corrieron y repetirlos alargaría el corte.
if c up --wait --no-build --no-deps "${servicios[@]}" > /dev/null 2>&1; then
  limpiar
  anotar entregada
  c up -d --no-build --no-deps respaldo > /dev/null 2>&1 ||
    echo "Aviso: la versión está en marcha, pero los respaldos no arrancaron" >&2
  # Al final y sin rechazar: un problema al guardar registros no impide entregar.
  c up -d --no-build --no-deps --force-recreate collector jaeger loki prometheus alertmanager avisos > /dev/null 2>&1 ||
    echo "Aviso: la versión está en marcha, pero falló el reinicio de la telemetría o de las alertas" >&2
else
  anotar "falló al reemplazar"
  if [ -n "$anterior" ] && ! version=$anterior c up --wait --no-build --no-deps "${servicios[@]}"; then
    if [ "$relevo" = 1 ]; then
      trap - EXIT
      echo "Falló la vuelta. Siguen atendiendo $prefijo-api y $prefijo-web. Revisar la entrada $entrada." >&2
    fi
    anotar "falló la vuelta"
  fi
  exit 1
fi
