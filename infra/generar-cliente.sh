#!/bin/sh
# Regenera packages/cliente/src/contrato.ts desde el contrato vigente. Desde la raíz.
set -eu
docker build --quiet -f infra/imagenes/web.Dockerfile --target codigo -t inmorural-generador . > /dev/null
MSYS_NO_PATHCONV=1 docker run --rm -i inmorural-generador sh -c \
  'mkdir -p Definitiva/anexos && cat > Definitiva/anexos/openapi.json && pnpm --filter @inmorural/cliente generar >&2 && cat packages/cliente/src/contrato.ts' \
  < Definitiva/anexos/openapi.json > contrato.tmp
mv contrato.tmp packages/cliente/src/contrato.ts
