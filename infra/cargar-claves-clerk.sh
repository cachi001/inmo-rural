#!/usr/bin/env bash
# Carga las claves de Clerk en los volúmenes de Docker. Desde la raíz:
#   bash infra/cargar-claves-clerk.sh [archivo]
# El archivo lleva NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY y CLERK_SECRET_KEY, y va fuera del proyecto.
# Su contenido pasa directo al contenedor: este script no lo lee ni lo muestra.
set -euo pipefail
export MSYS_NO_PATHCONV=1

archivo=${1:-$HOME/.inmorural/clerk/.env}
[ -f "$archivo" ] || { echo "No existe $archivo" >&2; exit 1; }

docker compose -f infra/compose.yml run --rm --build -T claves-clerk < "$archivo"
echo "Para que las tomen: docker compose -f infra/compose.yml up --build --wait --force-recreate api web"
