#!/bin/sh
# Comprueba una restauración: aislamiento entre agencias y cada foto que la base nombra.
set -eu
# shellcheck source=infra/respaldos/guiones/comun.sh
. /opt/respaldos/comun.sh
configurar_almacen
export RCLONE_CONFIG=/dev/null RCLONE_LOG_LEVEL=ERROR
PGPASSWORD=$(cat /run/secrets/base_clave)
export PGPASSWORD
sql() { psql -h base -U inmorural -d inmorural -qtAX -v ON_ERROR_STOP=1 "$@"; }
fallas=0
falla() { echo "  FALLA: $*" >&2; fallas=$((fallas + 1)); }

echo "Migración restaurada: $(sql -c 'SELECT version_num FROM alembic_version')"
sql -c "SELECT '  ' || relname || ': ' || (xpath('/row/c/text()', query_to_xml(format('SELECT count(*) AS c FROM %I', relname), false, true, '')))[1]::text
        FROM pg_class WHERE relnamespace = 'public'::regnamespace AND relkind = 'r' AND relname <> 'spatial_ref_sys' ORDER BY relname"

sin_proteccion=$(sql -c "SELECT string_agg(c.relname, ' ') FROM pg_class c JOIN pg_attribute a ON a.attrelid = c.oid AND a.attname = 'agencia_id' AND NOT a.attisdropped
  WHERE c.relnamespace = 'public'::regnamespace AND c.relkind = 'r' AND NOT (c.relrowsecurity AND c.relforcerowsecurity)")
[ -z "$sin_proteccion" ] || falla "tablas sin seguridad por fila forzada: $sin_proteccion"

# Con el rol de la API: sin agencia no se ve nada, y con una no se ve ninguna otra.
[ "$(sql -c 'SET ROLE inmorural_api' -c 'SELECT count(*) FROM oferta')" = 0 ] || falla "sin agencia se ven ofertas"
for agencia in $(sql -c 'SELECT DISTINCT agencia_id FROM oferta'); do
  ajenas=$(sql -c 'SET ROLE inmorural_api' -c "SELECT set_config('inmorural.agencia', '$agencia', false)" \
    -c "SELECT count(*) FROM oferta WHERE agencia_id <> '$agencia'" | tail -n 1)
  [ "$ajenas" = 0 ] || falla "una agencia ve ofertas de otra"
done

rclone lsf -R --files-only --format ps --separator '|' "almacen:$CUBETA_DE_FOTOS" > /tmp/objetos
total=0
for fila in $(sql -F '|' -c "SELECT clave, bytes FROM archivo UNION ALL SELECT copia, NULL FROM archivo WHERE copia IS NOT NULL"); do
  clave=${fila%%|*}
  bytes=${fila#*|}
  total=$((total + 1))
  tamano=$(awk -F'|' -v k="$clave" '$1 == k { print $2 }' /tmp/objetos)
  if [ -z "$tamano" ]; then
    # En una recuperación real se prefiere no perder bajas: la foto se nombra y se sigue.
    if [ "${FOTOS_FALTANTES:-}" = informar ]; then echo "AVISO: falta la foto $clave"; else falla "falta la foto $clave"; fi
  elif [ -n "$bytes" ] && [ "$tamano" != "$bytes" ]; then
    falla "la foto $clave mide $tamano y la base anota $bytes"
  fi
done
echo "Fotos comprobadas: $total"
[ "$fallas" -eq 0 ] || { echo "Restauración con $fallas fallas" >&2; exit 1; }
echo "Restauración comprobada"
