#!/usr/bin/env bash
# Ejecutar las comprobaciones reales en una carpeta aislada. No enviar señales a NGINX.
set -euo pipefail
ensayo=$(mktemp -d)
trap 'rm -f "$ensayo"/{rutas.inc,rutas.inc.template,antes.sh,relevo/titular,relevo/original,relevo/nuevas}; rmdir "$ensayo/relevo" "$ensayo"' EXIT
cp infra/entrada/rutas.inc.template "$ensayo/"
grep -q '^maestro=' infra/entrada/relevo.sh
sed -e 's|/tmp/|./|g' -e 's|/etc/nginx/templates/|./|g' -e '/^maestro=/,$d' infra/entrada/relevo.sh > "$ensayo/antes.sh"
export INMORURAL_API_DESTINO=api:8000 INMORURAL_WEB_DESTINO=web:3000
cd "$ensayo"
# API, portada y plantilla controladas. El código 200 por sí solo no acredita el catálogo.
envsubst() {
  sed -e 's/${INMORURAL_API_DESTINO}/api:8000/g' -e 's/${INMORURAL_WEB_DESTINO}/web:3000/g'
}
curl() {
  local salida=/dev/stdout codigo=200 cuerpo='{"estado":"listo"}' formato=''
  while [ "$#" -gt 0 ]; do
    case "$1" in
      -o) shift; salida=$1 ;;
      -w) shift; formato=$1 ;;
      */salud/listo)
        case "$escenario" in
          api) cuerpo='{"estado":"vivo"}' ;;
          invalida) cuerpo='{"estado":"li sto"}' ;;
        esac ;;
      *:3000/) cuerpo='<h2>En venta ahora</h2>'
        case "$escenario" in
          portada) cuerpo='<h2>No pudimos conectarnos</h2>' ;;
          redireccion) codigo=302 ;;
        esac ;;
    esac
    shift
  done
  printf '%s' "$cuerpo" > "$salida"
  if [ -n "$formato" ]; then printf '%s' "$codigo"; fi
}
export -f curl envsubst
envsubst < rutas.inc.template > rutas.inc
mkdir relevo
echo temporal-api > relevo/titular
cp rutas.inc relevo/original
for accion in volver subir; do
  if [ "$accion" = subir ]; then
    rm -f relevo/titular relevo/original relevo/nuevas
    rmdir relevo
  fi
  for caso in portada api invalida redireccion normal; do
    resultado=0
    escenario=$caso bash antes.sh "$accion" temporal-api temporal-web || resultado=$?
    if [[ ($caso == normal && $resultado != 0) || ($caso != normal && $resultado == 0) ]]; then
      echo "Validación incorrecta de $accion con $caso" >&2
      exit 1
    fi
  done
done
echo "  ok: relevo y retorno rechazan redirecciones, API no lista y portada degradada"
