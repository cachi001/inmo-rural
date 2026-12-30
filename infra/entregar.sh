#!/usr/bin/env bash
# Cambia de versión sin exponer una defectuosa. Desde la raíz:
#   bash infra/entregar.sh <version>
# Las imágenes tienen que existir con esa etiqueta. Para volver atrás, se usa con la versión anterior.
set -euo pipefail
export MSYS_NO_PATHCONV=1
version=${1:?Uso: bash infra/entregar.sh <version>}
historial=${INMORURAL_HISTORIAL:-infra/entregas.log}
candidatas=()

c() { INMORURAL_VERSION=$version docker compose -f infra/compose.yml "$@"; }
anotar() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $1 version=$version anterior=${anterior:-ninguna}" | tee -a "$historial"; }
limpiar() { [ ${#candidatas[@]} -eq 0 ] || docker rm -f "${candidatas[@]}" > /dev/null; candidatas=(); }
rechazar() { anotar "rechazada ($1)"; exit 1; }
trap limpiar EXIT

actual=$(c ps -q api)
anterior=$([ -z "$actual" ] || docker inspect -f '{{.Config.Image}}' "$actual" | sed 's/.*://')
for i in api worker web entrada; do
  docker image inspect "inmorural-$i:$version" > /dev/null 2>&1 || rechazar "falta la imagen inmorural-$i"
done
# La de la base no sigue a la versión: solo cambia cuando cambia infra/respaldos/base.Dockerfile.
docker image inspect inmorural-base:18-pgbackrest-2.60 > /dev/null 2>&1 ||
  rechazar "falta la imagen de la base: docker compose -f infra/compose.yml build base"

# Crea las claves que sume la versión nueva; las existentes se conservan.
c run --rm --no-deps -T preparacion || rechazar "falló el paso preparacion"
# La versión en uso sigue atendiendo: las migraciones tienen que ser compatibles con ella.
c up --wait --no-build base almacen > /dev/null 2>&1 || rechazar "la base o el almacén no están listos"
for paso in usuarios migraciones almacen-preparacion; do
  c run --rm --no-deps -T "$paso" || rechazar "falló el paso $paso"
done

# Las candidatas corren sin nombre en la red: NGINX no puede enviarles pedidos.
for servicio in api worker web; do candidatas+=("$(c run -d --no-deps -e INMORURAL_TRABAJADOR_SIN_TAREAS=1 "$servicio")"); done
for id in "${candidatas[@]}"; do
  for _ in $(seq 60); do
    estado=$(docker inspect -f '{{.State.Status}} {{.State.Health.Status}}' "$id" 2> /dev/null || echo ausente)
    case "$estado" in "running healthy") continue 2 ;; "running starting") sleep 1 ;; *) break ;; esac
  done
  docker logs --tail 5 "$id" >&2 || true
  rechazar "una candidata no quedó lista"
done
limpiar

servicios=(api worker web entrada)
# Sin dependencias: los pasos previos ya corrieron y repetirlos alargaría el corte.
if c up --wait --no-build --no-deps "${servicios[@]}" > /dev/null 2>&1; then
  anotar entregada
  c up -d --no-build --no-deps respaldo > /dev/null 2>&1 ||
    echo "Aviso: la versión está en marcha, pero los respaldos no arrancaron" >&2
  # Al final y sin rechazar: un problema al guardar registros no impide entregar.
  c up -d --no-build --no-deps --force-recreate collector jaeger loki prometheus alertmanager avisos > /dev/null 2>&1 ||
    echo "Aviso: la versión está en marcha, pero falló el reinicio de la telemetría o de las alertas" >&2
else
  anotar "falló al reemplazar"
  [ -n "$anterior" ] && INMORURAL_VERSION=$anterior docker compose -f infra/compose.yml up --wait --no-build --no-deps "${servicios[@]}"
  exit 1
fi
