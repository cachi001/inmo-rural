#!/bin/sh
# Carga o exporta el destino y las claves de cifrado. Corre en el servicio `claves-respaldo`.
#   claves.sh cargar    lee NOMBRE=valor por la entrada estándar
#   claves.sh exportar  escribe las claves de cifrado, para guardarlas fuera del servidor
#   claves.sh soltar    olvida el destino, después de restaurar desde él
set -eu
destino=/destino
claves=/claves
nombres="BASE_CLAVE:respaldo_base_clave FOTOS_CLAVE:respaldo_fotos_clave FOTOS_SAL:respaldo_fotos_sal"

# Identifica un destino sin guardar sus claves. Una barra final o las mayúsculas no lo cambian.
huella() { printf '%s|%s' "$(printf '%s' "${1%/}" | tr '[:upper:]' '[:lower:]')" "$2" | sha256sum | cut -d' ' -f1; }

guardar() { # archivo, contenido
  printf '%s' "$2" > "$1.nuevo"
  chmod 400 "$1.nuevo"
  mv -f "$1.nuevo" "$1"
}

case "${1:-}" in
  exportar)
    for par in $nombres; do
      printf '%s=%s\n' "${par%:*}" "$(cat "$claves/${par#*:}")"
    done
    ;;
  soltar)
    # Una base restaurada que escribiera en el destino del que salió mezclaría dos historias.
    [ -s "$destino/destino.env" ] || { echo "No hay destino cargado"; exit 0; }
    de() { sed -n "s/^$1=//p" "$destino/destino.env" | tail -n 1; }
    guardar "$destino/anterior" "$(huella "$(de URL)" "$(de CUBETA)")"
    rm -f "$destino/destino.env" "$destino/ca.pem"
    echo "Destino anterior: suelto. Hay que cargar uno nuevo"
    ;;
  cargar)
    entrada=$(tr -d '\r')
    leer() { printf '%s\n' "$entrada" | sed -n "s/^$1=//p" | tail -n 1; }
    for par in $nombres; do
      v=$(leer "${par%:*}")
      [ -z "$v" ] || { guardar "$claves/${par#*:}" "$v"; echo "Clave ${par%:*}: cargada"; }
    done
    if [ -n "$(leer URL)" ]; then
      case "$(leer URL)" in https://*) ;; *) echo "URL tiene que empezar con https://" >&2; exit 1 ;; esac
      if [ -s "$destino/anterior" ] && [ "$(cat "$destino/anterior")" = "$(huella "$(leer URL)" "$(leer CUBETA)")" ]; then
        echo "Ese destino es el de la instalación que se perdió: usá otra cubeta" >&2
        exit 1
      fi
      contenido=''
      for n in URL REGION CUBETA CLAVE_ID CLAVE_SECRETA; do
        [ -n "$(leer $n)" ] || { echo "Falta $n en el destino" >&2; exit 1; }
        contenido="$contenido$n=$(leer $n)
"
      done
      ca=$(leer CA_BASE64)
      rm -f "$destino/ca.pem"
      [ -z "$ca" ] || guardar "$destino/ca.pem" "$(printf '%s' "$ca" | base64 -d | tr -d '\r')
"
      guardar "$destino/destino.env" "$contenido"
      echo "Destino: cargado"
    fi
    ;;
  *) echo "Uso: claves.sh cargar | exportar | soltar" >&2; exit 2 ;;
esac
