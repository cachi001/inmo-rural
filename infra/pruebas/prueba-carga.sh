#!/usr/bin/env bash
# La base real se comprueba en integral.sh. Aquí se simula la salida del proceso externo.
set -euo pipefail
. infra/pruebas/carga.sh

c() { printf '%s\n' "$mensaje" >&2; return "$codigo"; }
probar() {
  local fase=$1 codigo=$2 mensaje=$3 esperado=$4 salida estado=0
  salida=$(comprobar_carga "$fase" 2>&1) || estado=$?
  if [[ $estado != "$esperado" || "$salida" == *"DATO-PRIVADO"* ]]; then
    echo "Fallo del control de carga ($fase, proceso $codigo, resultado $estado)" >&2
    exit 1
  fi
}
texto='INFO inmorural.datos Datos de ensayo listos:'
probar inicial 0 "$texto 24 filas nuevas" 0
probar repetida 0 "$texto 0 filas nuevas" 0
probar inicial 0 "$texto 0 filas nuevas" 1
probar repetida 0 "$texto 24 filas nuevas" 1
probar repetida 0 "DATO-PRIVADO" 1
probar repetida 17 "$texto 0 filas nuevas" 17
probar inicial 137 "DATO-PRIVADO" 137
probar repetida 0 "$texto 0 filas nuevas adicionales" 1
probar inicial 0 "$texto 24 filas nuevas"$'\n'"$texto 0 filas nuevas" 1
echo "Control de la carga de ensayo correcto"
