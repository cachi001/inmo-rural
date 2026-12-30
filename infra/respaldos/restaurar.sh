#!/usr/bin/env bash
# Restaura base, fotos y permisos en un proyecto aparte, sin puertos públicos ni trabajador.
# Desde la raíz:
#   bash infra/respaldos/restaurar.sh <destino> <claves> [momento | ultimo]
# Sin el tercer argumento vuelve al último momento con las fotos completas.
# El entorno queda en marcha para revisarlo. Se borra con:
#   docker compose -p inmorural-restauracion -f infra/compose.yml -f infra/respaldos/restauracion.yml down -v
set -euo pipefail
export MSYS_NO_PATHCONV=1
uso="Uso: bash infra/respaldos/restaurar.sh <destino> <claves> [momento | ultimo]"
destino=${1:?$uso}
claves=${2:?$uso}
momento=${3:-}
proyecto=${INMORURAL_PROYECTO:-inmorural-restauracion}
[ -f "$destino" ] && [ -f "$claves" ] || { echo "$uso" >&2; exit 2; }

archivos=(-f infra/compose.yml -f infra/respaldos/restauracion.yml)
# El ensayo suma la red de su destino.
[ -z "${INMORURAL_RESTAURACION_EXTRA:-}" ] || archivos+=(-f "$INMORURAL_RESTAURACION_EXTRA")
c() { docker compose -p "$proyecto" "${archivos[@]}" "$@"; }
paso() { echo "== $* (${SECONDS} s)"; }

# Nunca sobre un entorno que ya tiene datos.
if docker volume inspect "${proyecto}_datos" > /dev/null 2>&1; then
  echo "El proyecto $proyecto ya tiene datos. Borralo antes, o usá otro con INMORURAL_PROYECTO." >&2
  exit 1
fi

paso "Imágenes y claves del entorno nuevo"
for servicio in preparacion base api; do c build -q "$servicio" > /dev/null; done
c run --rm -T preparacion > /dev/null
cat "$claves" "$destino" | c run --rm --no-deps -T claves-respaldo cargar

paso "Base"
c run --rm --no-deps -T restaurar-base ${momento:+"$momento"}
c up -d --no-deps base > /dev/null 2>&1
recuperada=''
for _ in $(seq 600); do
  recuperada=$(c exec -T base psql -qtAX -U inmorural -d inmorural -c 'SELECT NOT pg_is_in_recovery()' 2> /dev/null || true)
  [ "$recuperada" = t ] && break
  # Si la recuperación no puede llegar al momento pedido, PostgreSQL termina.
  grep -q 'recovery ended before configured recovery target' <<< "$(c logs base 2> /dev/null)" && break
  sleep 1
done
[ "$recuperada" = t ] || { c logs --tail 20 base >&2; echo "La base no terminó de recuperarse" >&2; exit 1; }

paso "Permisos"
# La base restaurada trae las claves del servidor perdido: se cambian por las de este entorno.
# shellcheck disable=SC2016 # la clave se lee dentro del contenedor
c exec -T base sh -c 'echo "ALTER ROLE inmorural PASSWORD :'\''c'\'';" | psql -qX -v ON_ERROR_STOP=1 -U inmorural -d inmorural -v c="$(cat /run/secrets/base_clave)"'
c run --rm --no-deps -T usuarios > /dev/null
c run --rm --no-deps -T migraciones > /dev/null

paso "Fotos"
c up -d --wait --no-deps almacen > /dev/null 2>&1
c run --rm --no-deps -T almacen-preparacion > /dev/null
c run --rm --no-deps -T restaurar-fotos

paso "Comprobación"
c run --rm --no-deps -T -e FOTOS_FALTANTES="${INMORURAL_FOTOS_FALTANTES:-}" comprobar
# La API arranca con lo público cerrado: la copia puede ser anterior a una baja.
c run --rm --no-deps -T recuperacion cerrar
c up -d --wait --no-deps api > /dev/null 2>&1 || { c logs --tail 20 api >&2; echo "La API no quedó lista" >&2; exit 1; }
paso "Restauración correcta. Sin acceso público: antes de reabrir hay que conciliar las bajas posteriores (infra/recuperacion/)"
