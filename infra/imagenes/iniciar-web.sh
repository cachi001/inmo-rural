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
exec node apps/web/server.js
