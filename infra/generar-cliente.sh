#!/bin/sh
# Regenera packages/cliente/src/contrato.ts desde el contrato vigente. Desde la raíz.
set -eu
docker build --quiet -f infra/imagenes/web.Dockerfile --target codigo -t coevo-generador . > /dev/null
MSYS_NO_PATHCONV=1 docker run --rm -i coevo-generador sh -c \
  'mkdir -p Definitiva/anexos && cat > Definitiva/anexos/openapi.json && pnpm --filter @coevo/cliente generar >&2 && cat packages/cliente/src/contrato.ts' \
  < Definitiva/anexos/openapi.json > contrato.tmp
mv contrato.tmp packages/cliente/src/contrato.ts
