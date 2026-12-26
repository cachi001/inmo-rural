#!/bin/sh
set -eu
cd /memoria
tar -xzf /ensayo/dependencias.tgz
cp /ensayo/prueba.mjs .
exec node prueba.mjs "$@"
