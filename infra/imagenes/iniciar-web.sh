#!/bin/sh
# Clerk lee sus claves del entorno: se toman de los archivos recién al arrancar, así no quedan
# en la imagen ni en la configuración del contenedor.
set -eu

leer() {
  archivo="${INMORURAL_SECRETOS:-/run/secrets}/$1"
  if [ ! -s "$archivo" ]; then
    echo "Falta el secreto obligatorio «$1»" >&2
    exit 1
  fi
  cat "$archivo"
}

CLERK_PUBLISHABLE_KEY=$(leer clerk_clave_publicable)
CLERK_SECRET_KEY=$(leer clerk_clave_secreta)
export CLERK_PUBLISHABLE_KEY CLERK_SECRET_KEY
# Opcional: sin ella, el recorrido 3D usa fuentes de imagen abiertas.
archivo_del_mapa="${INMORURAL_SECRETOS:-/run/secrets}/esri_api_key"
if [ -s "$archivo_del_mapa" ]; then
  ESRI_API_KEY=$(cat "$archivo_del_mapa")
  export ESRI_API_KEY
fi
exec node apps/web/server.js
