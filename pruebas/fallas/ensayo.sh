#!/usr/bin/env bash
# Corta una parte por vez y comprueba que el resto siga. Desde la raíz:
#   bash pruebas/fallas/ensayo.sh [todo | origen | cupos | api | escritura | telemetria | ingreso | mapa]
# shellcheck disable=SC2015 # `ok` no falla y `falla` termina el script
set -euo pipefail
# shellcheck source=pruebas/fallas/comun.sh
. pruebas/fallas/comun.sh

parte=${1:-todo}
case "$parte" in todo | origen | cupos | api | escritura | telemetria | ingreso | mapa) ;; *) echo "Uso: bash pruebas/fallas/ensayo.sh [todo | origen | cupos | api | escritura | telemetria | ingreso | mapa]" >&2; exit 2 ;; esac
en() { [ "$parte" = todo ] || [ "$parte" = "$1" ]; }

intermediario="$COMPOSE_PROJECT_NAME-intermediario"
terminar() {
  resultado=$?
  docker rm -f "$intermediario" > /dev/null 2>&1 || true
  [ "$resultado" -ne 0 ] && c ps -a || true
  bajar
  [ "$resultado" -eq 0 ] && echo "Ensayo de fallas: correcto (${SECONDS} s)" || echo "Ensayo de fallas: con fallas"
}
trap terminar EXIT

echo "Arranque (${SECONDS} s)"
levantar

desde_un_origen() { c exec -T web node - "$@" < pruebas/fallas/origen.cjs; }
# Detiene un momento las lecturas de inmobiliarias: lo que llegue mientras tanto ocupa su lugar.
trabar_catalogo() { sql "BEGIN; LOCK TABLE agencia IN ACCESS EXCLUSIVE MODE; SELECT pg_sleep($1); COMMIT" > /dev/null; }

con_un_origen_insistiendo() { # descripción, rutas inventadas...
  local texto=$1 traba inundacion salida
  shift
  salida=$(mktemp)
  trabar_catalogo 1.5 &
  traba=$!
  sleep 0.3
  desde_un_origen 90 "$@" > "$salida" &
  inundacion=$!
  sleep 0.5
  igual "$texto: otro origen ve un catálogo real" "$(codigo "$sitio/api/v1/publico/ensayo-norte/ofertas")" 200
  wait "$traba" "$inundacion"
  contiene "$texto: el exceso del que insiste recibe 429" "$(cat "$salida")" "429:"
  rm -f "$salida"
}

if en origen; then
echo "Un origen no llena el catálogo de todas (${SECONDS} s)"
con_un_origen_insistiendo "por la API" /api/v1/publico/inventada-a/ofertas /api/v1/publico/inventada-b/ofertas
con_un_origen_insistiendo "por las páginas" /inventada-a /inventada-b
igual "20 visitas juntas desde un origen pasan" "$(desde_un_origen 20 /api/v1/publico/ensayo-norte/ofertas)" "200:20"
igual "y 20 páginas" "$(desde_un_origen 20 /ensayo-norte/campo-1)" "200:20"
igual "30 fotos juntas no las corta la entrada" "$(desde_un_origen 30 /api/v1/publico/ensayo-norte/ofertas/campo-1/imagenes/00000000-0000-4000-8000-000000000000)" "404:30"
fi

if en cupos; then
echo "La respuesta con los cupos agotados, con la API y la base reales (${SECONDS} s)"
docker build --quiet -f infra/imagenes/python.Dockerfile --target dependencias-controles -t inmorural-pruebas . > /dev/null
de_claves() { echo "${COMPOSE_PROJECT_NAME}_claves_$1"; }
aqui=$(if command -v cygpath > /dev/null; then cygpath -m "$PWD"; else pwd; fi)
docker run --rm --network "${COMPOSE_PROJECT_NAME}_datos" -e INMORURAL_BASE_USUARIO=inmorural \
  -v "$(de_claves base):/run/secrets:ro" -v "$(de_claves migraciones):/run/claves/migraciones:ro" \
  -v "$(de_claves api):/run/claves/api:ro" -v "$(de_claves trabajador):/run/claves/trabajador:ro" \
  -v "$(de_claves plataforma):/run/claves/plataforma:ro" -v "$(de_claves almacen_api):/run/almacen:ro" \
  -v "$aqui/pruebas/fallas:/codigo/apps/api/pruebas/fallas:ro" \
  inmorural-pruebas pytest -q -s -m integracion -p no:cacheprovider apps/api/pruebas/fallas
fi

# Para las escrituras: la oferta `campo-1` de la primera inmobiliaria y su encargada.
norte=$(sql "SELECT id FROM agencia WHERE slug = 'ensayo-norte'")
sur=$(sql "SELECT id FROM agencia WHERE slug = 'ensayo-sur'")
oferta=$(sql "SELECT id FROM oferta WHERE agencia_id = '$norte' AND referencia = 'campo-1'")
de_la_oferta="FROM reserva WHERE oferta_id = '$oferta'"
version() { sql "SELECT version FROM oferta WHERE id = '$oferta'"; }
activas() { sql "SELECT count(*) $de_la_oferta AND estado = 'activa'"; }
nueva_clave() { c exec -T api python -c 'import uuid; print(uuid.uuid4())'; }
reservar() { # base de la API, token, clave, versión: imprime el código, o 000 si no hubo respuesta
  c exec -T entrada curl -s -o /dev/null -w '%{http_code}' --max-time 15 --cacert /run/claves/certificado.pem \
    --resolve inmorural.localhost:8443:127.0.0.1 -H "Authorization: Bearer $2" -H "Idempotency-Key: $3" \
    -H "X-Version-Esperada: $4" -H 'Content-Type: application/json' -d '{"confirmado": true}' \
    "$1/api/v1/agencias/$norte/ofertas/$oferta/reservas" || true
}
consultar_clave() { # token, clave
  pedir -H "Authorization: Bearer $1" -w ' %{http_code}' "$sitio/api/v1/agencias/$norte/comandos/$2"
}
liberar() { # token
  local reserva
  reserva=$(sql "SELECT id $de_la_oferta AND estado = 'activa'")
  igual "se libera para seguir" "$(codigo -X POST -H "Authorization: Bearer $1" -H "Idempotency-Key: $(nueva_clave)" \
    -H "X-Version-Esperada: $(version)" -H 'Content-Type: application/json' -d '{"motivo": "Ensayo"}' \
    "$sitio/api/v1/agencias/$norte/ofertas/$oferta/reservas/$reserva/liberacion")" 200
}

if en api; then
echo "API caída (${SECONDS} s)"
paginas=(/ensayo-norte /ensayo-norte/campo-1 /ensayo-sur /propiedades)
for p in "${paginas[@]}"; do igual "antes, $p responde" "$(codigo "$sitio$p")" 200; done
arranque=$(docker inspect -f '{{.State.StartedAt}}' "$(c ps -q web)")
c stop api > /dev/null 2>&1
for p in "${paginas[@]}"; do
  pagina=$(pedir -w '\n%{http_code}' "$sitio$p")
  igual "sin la API, $p responde 503" "$(tail -n 1 <<< "$pagina")" 503
  contiene "y avisa" "$pagina" "en este momento"
  no_contiene "sin datos de ofertas" "$pagina" "Pergamino"
done
c up --wait --no-deps api > /dev/null 2>&1
for p in "${paginas[@]}"; do esperar "al volver, $p responde" 200 codigo "$sitio$p"; done
contiene "con los datos actuales" "$(pedir "$sitio/ensayo-norte/campo-1")" "Pergamino"
igual "sin reiniciar la web" "$(docker inspect -f '{{.State.StartedAt}}' "$(c ps -q web)")" "$arranque"
fi

if en escritura; then
echo "Respuesta de una escritura perdida (${SECONDS} s)"
token=$(firmar encargado-norte)
aqui=$(if command -v cygpath > /dev/null; then cygpath -m "$PWD"; else pwd; fi)
docker run -d --name "$intermediario" --network "${COMPOSE_PROJECT_NAME}_entrada" --network-alias perdido \
  -v "$aqui/pruebas/fallas:/ensayo:ro" "inmorural-api:$INMORURAL_VERSION" python /ensayo/sin_respuesta.py > /dev/null
esperar "el intermediario está listo" listo docker logs "$intermediario"

clave=$(nueva_clave) antes=$(version)
igual "la reserva se corta sin respuesta" "$(reservar http://perdido:9000 "$token" "$clave" "$antes")" 000
contiene "la API la había respondido bien" "$(docker logs "$intermediario")" "descartada 200"
consulta=$(consultar_clave "$token" "$clave")
contiene "la consulta por la clave la informa confirmada" "$consulta" '"estado":"confirmado"'
contiene "y dice qué se hizo" "$consulta" '"operacion":"E05_02"'
igual "quien es de la otra inmobiliaria no la ve" "$(codigo -H "Authorization: Bearer $(firmar encargado-sur)" "$sitio/api/v1/agencias/$norte/comandos/$clave")" 404
igual "ni buscando la clave en la suya" "$(codigo -H "Authorization: Bearer $(firmar encargado-sur)" "$sitio/api/v1/agencias/$sur/comandos/$clave")" 404
igual "repetir con la misma clave responde bien" "$(reservar "$sitio" "$token" "$clave" "$antes")" 200
igual "y hay una sola reserva" "$(activas)" 1
igual "la versión avanzó una vez" "$(version)" "$((antes + 1))"
liberar "$token"

clave=$(nueva_clave) antes=$(version)
igual "un pedido que no llega queda sin respuesta" "$(reservar http://perdido:9001 "$token" "$clave" "$antes")" 000
contiene "la consulta no lo informa confirmado" "$(consultar_clave "$token" "$clave")" ' 404'
igual "y no reservó nada" "$(activas)" 0
igual "repetir con la misma clave lo aplica" "$(reservar "$sitio" "$token" "$clave" "$antes")" 200
igual "una sola vez" "$(activas) $(version)" "1 $((antes + 1))"
liberar "$token"
fi

if en telemetria; then
echo "Recolector de telemetría caído (${SECONDS} s)"
token=$(firmar encargado-norte)
c stop collector > /dev/null 2>&1
clave=$(nueva_clave) antes=$(version)
igual "sin recolector, la reserva responde" "$(reservar "$sitio" "$token" "$clave" "$antes")" 200
contiene "se consulta por su clave" "$(consultar_clave "$token" "$clave")" '"estado":"confirmado"'
igual "repetirla no la duplica" "$(reservar "$sitio" "$token" "$clave" "$antes") $(activas)" "200 1"
registros=$(c logs api entrada web 2>&1)
no_contiene "los registros no llevan el token" "$registros" "$token"
no_contiene "ni el contacto de la inmobiliaria" "$registros" "$(sql "SELECT contacto FROM agencia WHERE id = '$norte'")"
liberar "$token"
c up -d collector > /dev/null 2>&1
fi

if en ingreso; then
echo "Proveedor de identidad caído (${SECONDS} s)"
# El dominio de ensayo no existe: acá el proveedor nunca responde. La API valida la sesión sola.
igual "el proveedor no responde" "$(c exec -T web node -e "fetch('https://identidad.ensayo.invalid').then(()=>console.log('llega'),()=>console.log('no llega'))")" "no llega"
for p in /ensayo-norte /ensayo-norte/campo-1 /ensayo-sur /propiedades; do igual "$p responde" "$(codigo "$sitio$p")" 200; done
token=$(firmar encargado-norte)
clave=$(nueva_clave) antes=$(version)
igual "con la sesión vigente se reserva" "$(reservar "$sitio" "$token" "$clave" "$antes")" 200
liberar "$token"
antes=$(version)
igual "con la sesión vencida, 401" "$(reservar "$sitio" "$(firmar encargado-norte -60)" "$(nueva_clave)" "$antes")" 401
igual "y no cambia nada" "$(activas) $(version)" "0 $antes"
fi

if en mapa; then
echo "Mapa caído, en el navegador (${SECONDS} s)"
node pruebas/fallas/mapa.cjs || falla "el ensayo del mapa no pasó (necesita Chrome y PLAYWRIGHT: ver README.md)"
fi
