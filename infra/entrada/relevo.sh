#!/bin/sh
# Se ejecuta por stdin en la entrada Compose existente, sin tocar su imagen.
# Solo se admiten los dos destinos de la plantilla instalada.
set -eu
rutas=/tmp/rutas.inc
carpeta=/tmp/relevo
plantilla=/etc/nginx/templates/rutas.inc.template
variables='$INMORURAL_API_DESTINO $INMORURAL_WEB_DESTINO'

# La portada devuelve 200 incluso cuando solo muestra el aviso de desconexión.
# Comprobar el mismo contenido que el ensayo de continuidad, sin imprimirlo.
comprobar_destinos() (
  cuerpo=$(mktemp) || exit 1
  trap 'rm -f "$cuerpo"' EXIT
  codigo=$(curl -fsS --retry 2 --retry-connrefused -m 5 -o "$cuerpo" -w '%{http_code}' "http://$1/salud/listo")
  [ "$codigo" = 200 ] || exit 1
  tr '\n' ' ' < "$cuerpo" | grep -Eq '^[[:space:]]*[{][[:space:]]*"estado"[[:space:]]*:[[:space:]]*"listo"[[:space:]]*[}][[:space:]]*$' || exit 1
  codigo=$(curl -fsS --retry 2 --retry-connrefused -m 10 -o "$cuerpo" -w '%{http_code}' "http://$2/")
  [ "$codigo" = 200 ] && grep -Fq 'En venta ahora' "$cuerpo" || exit 1
)

case "$1" in
  subir)
    # No sobrescribir una personalización ni un relevo pendiente.
    envsubst "$variables" < "$plantilla" | cmp -s - "$rutas"
    for destino in "$2" "$3"; do
      case "$destino" in ''|*[!a-z0-9-]*) exit 1 ;; esac
    done
    # La salud local de cada contenedor no garantiza que sea accesible desde aquí.
    comprobar_destinos "$2:8000" "$3:3000"
    mkdir "$carpeta"
    echo "$2" > "$carpeta/titular"
    cp "$rutas" "$carpeta/original"
    INMORURAL_API_DESTINO="$2:8000" INMORURAL_WEB_DESTINO="$3:3000" \
      envsubst "$variables" < "$plantilla" > "$carpeta/nuevas"
    ;;
  volver)
    # Un fallo anterior al cambio o una segunda entrega no deben desviar el tráfico.
    [ -f "$carpeta/titular" ] && [ "$(cat "$carpeta/titular")" = "$2" ] || exit 0
    # El chequeo de la web solo abre el puerto. Antes de soltar a las
    # candidatas, exigir también respuestas HTTP de los servicios estables.
    comprobar_destinos "$INMORURAL_API_DESTINO" "$INMORURAL_WEB_DESTINO"
    cp "$carpeta/original" "$carpeta/nuevas"
    ;;
  *) exit 2 ;;
esac

# Cambio atómico en el mismo tmpfs. NGINX mantiene los procesos anteriores
# hasta terminar sus pedidos. No retirar su destino mientras sigan atendiendo.
maestro=$(cat /tmp/nginx.pid)
anteriores=$(cat "/proc/$maestro/task/$maestro/children")
[ -n "$anteriores" ]
mv "$carpeta/nuevas" "$rutas"
nginx -t -q
nginx -s reload
intentos=0
for pid in $anteriores; do
  while [ -d "/proc/$pid" ]; do
    intentos=$((intentos + 1))
    [ "$intentos" -le 350 ] || exit 1
    sleep 0.1
  done
done
[ -n "$(cat "/proc/$maestro/task/$maestro/children")" ]
if [ "$1" = volver ]; then
  rm "$carpeta/original" "$carpeta/titular"
  rmdir "$carpeta"
fi
