# shellcheck shell=bash
# La migración ya terminó al arrancar el entorno. No volver a ejecutarla por cada carga.
comprobar_carga() {
  local fase=$1 salida estado linea filas='' coincidencias=0
  local patron='^INFO inmorural\.datos Datos de ensayo listos: ([0-9]+) filas nuevas$'
  salida=$(c run --rm --no-deps -T datos 2>&1) || {
    estado=$?
    echo "Carga $fase: el proceso terminó con código $estado" >&2
    return "$estado"
  }
  # No volcar mensajes del motor ni del contenedor. Exigir una única confirmación completa.
  while IFS= read -r linea; do
    if [[ ${linea%$'\r'} =~ $patron ]]; then
      filas=${BASH_REMATCH[1]}
      ((coincidencias += 1))
    fi
  done <<< "$salida"
  if [[ $coincidencias != 1 ]]; then
    echo "Carga $fase: salida 0, confirmaciones válidas $coincidencias" >&2
    return 1
  fi
  echo "  Carga $fase: salida 0, $filas filas nuevas"
  [[ ($fase == inicial && $filas =~ ^[1-9][0-9]*$) || ($fase == repetida && $filas == 0) ]]
}
