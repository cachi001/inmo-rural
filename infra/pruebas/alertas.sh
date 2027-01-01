#!/usr/bin/env bash
# Verifica alertas y tableros con las configuraciones reales y una API simulada, en un proyecto de
# Compose temporal con los tiempos acortados. Desde la raíz: bash infra/pruebas/alertas.sh
# shellcheck disable=SC2015 # `ok` no falla y `falla` termina el script
set -euo pipefail
export MSYS_NO_PATHCONV=1
# shellcheck source=infra/pruebas/plazos.sh
. infra/pruebas/plazos.sh

export COMPOSE_PROJECT_NAME="inmorural-alertas-$$"
export INMORURAL_VERSION="alertas-$$"
senuelo=3515550199
raiz() { if command -v cygpath > /dev/null; then cygpath -m "$1"; else echo "$1"; fi; }
imagen() { grep -oE "$1:[^ ]+@sha256:[0-9a-f]+" infra/compose.yml | head -n 1; }
aqui=$(raiz "$PWD")
temporal=$(mktemp -d)
rapido=$(raiz "$temporal")
simulador="$COMPOSE_PROJECT_NAME-simulador"

c() { docker compose --profile visor -f infra/compose.yml -f "$rapido/rapido.yml" "$@"; }
ok() { echo "  ok: $*"; }
falla() { echo "  FALLA: $*" >&2; exit 1; }
terminar() {
  resultado=$?
  if [ "$resultado" -ne 0 ]; then c logs --tail 15 || true; fi
  docker rm -f "$simulador" > /dev/null 2>&1 || true
  c down -v --remove-orphans > /dev/null 2>&1 || true
  docker image rm "inmorural-web:$INMORURAL_VERSION" > /dev/null 2>&1 || true
  rm -rf "${temporal:?}"
  [ "$resultado" -eq 0 ] && echo "Verificación de alertas: correcta (${SECONDS} s)" || echo "Verificación de alertas: con fallas"
}
trap terminar EXIT

echo "1. Configuración y reglas (${SECONDS} s)"
probar() { # descripción, imagen, programa, argumentos...
  local salida
  salida=$(docker run --rm --network none -v "$aqui/infra:/infra:ro" --entrypoint "$3" "$(imagen "$2")" "${@:4}" 2>&1) || { echo "$salida"; echo "  FALLA: $1"; return 1; }
}
controles=()
probar "configuración de Prometheus" prom/prometheus promtool check config --lint=all --lint-fatal /infra/alertas/prometheus.yml & controles+=($!)
probar "configuración de Alertmanager" prom/alertmanager amtool check-config /infra/alertas/alertmanager.yml & controles+=($!)
probar "configuración del Collector" otel/opentelemetry-collector-contrib /otelcol-contrib validate --config=/infra/telemetria/collector.yaml & controles+=($!)
probar "reglas con tiempo simulado" prom/prometheus promtool test rules /infra/alertas/pruebas/reglas.yml & controles+=($!)
for control in "${controles[@]}"; do wait "$control" || falla "un control de configuración no pasó"; done
ok "configuraciones válidas y reglas probadas con tiempo simulado"
alertas=$(sed -nE 's/^ +- alert: //p' infra/alertas/reglas.yml)
for alerta in $alertas; do
  grep -q "alertname: $alerta$" infra/alertas/pruebas/reglas.yml || falla "$alerta no tiene prueba"
  grep -q "^## $alerta$" infra/alertas/README.md || falla "$alerta no tiene procedimiento"
  grep -q "README.md#${alerta,,}$" infra/alertas/reglas.yml || falla "$alerta no enlaza a su procedimiento"
done
ok "cada alerta tiene prueba y procedimiento"
# shellcheck disable=SC2016 # las comillas invertidas son de la consulta de Loki
while read -r mensaje; do
  grep -rqF "\"$mensaje\"" apps/worker/inmorural_worker apps/api/inmorural_api || falla "ningún servicio escribe «$mensaje»"
done < <(sed -nE "s/.*log\.body == \"([^\"]+)\".*/\1/p" infra/telemetria/collector.yaml; sed -nE 's/.*\|= `([^`]+)`.*/\1/p' infra/telemetria/grafana/tableros/*.json)
ok "los mensajes que se cuentan existen en los servicios"

echo "2. Arranque (${SECONDS} s)"
# Las mismas reglas, en segundos. La prueba con tiempo simulado cubre los plazos reales.
acortar_plazos "$temporal" "$rapido"
# Solo acá, donde el simulador late dos veces por segundo; el trabajador real, una por minuto.
sed -i -E 's/latidos_total\[2m\]/latidos_total[5s]/; s/for: 3m/for: 3s/' "$temporal/alertas/reglas.yml"
node=$(grep -oE 'node:[^ ]+@sha256:[0-9a-f]+' infra/imagenes/web.Dockerfile)
docker pull --quiet "$node" > /dev/null
docker tag "$node" "inmorural-web:$INMORURAL_VERSION"
c up -d --no-build --no-deps collector alertmanager avisos grafana > /dev/null 2>&1 || falla "los servicios no arrancaron"
docker run -d --name "$simulador" --network "${COMPOSE_PROJECT_NAME}_telemetria" --network-alias api --network-alias web \
  -e SENUELO="$senuelo" -v "$aqui/infra/pruebas/simulador.mjs:/s.mjs:ro" "$node" node /s.mjs > /dev/null
receptor=$(c ps -q avisos)
en_red() { docker exec -i "$receptor" node --input-type=module - "$@"; }
modo() { docker exec "$simulador" node -e 'fetch("http://127.0.0.1:9000/"+process.argv[1])' "$1"; }
avisos() { docker logs "$receptor" 2> /dev/null; }
proxima_linea() { avisos | awk 'END { print NR + 1 }'; }
nuevos() { avisos | tail -n "+$desde"; } # desde el último cambio de etapa
llega() { # estado, alertas...
  local estado=$1 alerta; shift
  for alerta in "$@"; do
    for _ in $(seq 100); do
      grep -q "\"alerta\":\"$alerta\".*\"estado\":\"$estado\"" <<< "$(nuevos)" && { ok "$alerta: $estado"; continue 2; }
      sleep 0.3
    done
    falla "$alerta no llegó como $estado"
  done
}
etapa() { desde=$(proxima_linea); modo "$1"; }

# Con los plazos en segundos, un Collector que todavía arranca ya sería una falla.
for _ in $(seq 40); do
  medido=$(en_red <<< 'console.log(/httpcheck_status.*2xx.* 1\n/.test(await (await fetch("http://collector:8889/metrics")).text()))' 2> /dev/null || true)
  [ "$medido" = true ] && break
  sleep 0.5
done
c up -d --no-build --no-deps prometheus > /dev/null 2>&1 || falla "Prometheus no arrancó"
sleep 15
[ -z "$(avisos)" ] && ok "sin fallas no llega ningún aviso" || falla "llegaron avisos sin fallas: $(avisos)"

# Un contador que no se acumula queda en 1, y las alertas y los tableros no ven los casos siguientes.
completas=$(en_red <<< 'console.log(+/tareas_completas_total\{.* (\d+)\n/.exec(await (await fetch("http://collector:8889/metrics")).text())?.[1])')
[ "$completas" -gt 1 ] 2> /dev/null && ok "los contadores se acumulan" || falla "el contador de tareas quedó en $completas"

echo "3. Demora, errores, tarea en revisión, cola detenida y web caída (${SECONDS} s)"
etapa lenta,errores,revision,demorada,sin-web,sin-latido,sin-respaldo,sin-cupo
con_fallas=$desde
llega activa LecturasLentas EscriturasLentas ErroresDeLaApi TareaEnRevision WebNoDisponible TrabajadorDetenido RespaldoDetenido BajaSinCupo MuchosRechazosPorCupo TareaDemorada
leer_tableros='const fs=require("fs");const l=[];for(const a of fs.readdirSync("/t"))for(const p of JSON.parse(fs.readFileSync("/t/"+a)).panels)for(const t of p.targets)if(t.datasource.type==="prometheus")l.push({origen:a+" · "+p.title,consulta:t.expr});console.log(JSON.stringify(l))'
contenido=$(docker run --rm --network none -v "$aqui/infra/telemetria/grafana/tableros:/t:ro" "$node" node -e "$leer_tableros")
consultas() { docker run --rm -i --network "${COMPOSE_PROJECT_NAME}_almacenes" -v "$aqui/infra/pruebas/consultas.mjs:/q.mjs:ro" "$node" node /q.mjs; }
citadas=$(consultas <<< "$contenido") && ok "todo lo citado existe. $citadas" || falla "se cita algo inexistente: $citadas"
consultas <<< '[{"origen":"inventada","consulta":"rate(inmorural_no_existe_total[5m])"}]' > /dev/null && falla "no detectó una métrica inventada" || ok "una métrica inventada hace fallar el control"
etapa normal
llega normalizada LecturasLentas EscriturasLentas ErroresDeLaApi WebNoDisponible TrabajadorDetenido RespaldoDetenido MuchosRechazosPorCupo
# Es un hecho puntual y se apaga sola: en un equipo lento, antes de volver a la normalidad.
desde=$con_fallas
llega normalizada TareaEnRevision BajaSinCupo TareaDemorada
# El contador tiene que subir: si queda en 1, la segunda tarea trabada no avisa.
modo revision
for _ in $(seq 40); do
  cuenta=$(en_red <<< 'console.log((await(await fetch("http://collector:8889/metrics")).text()).match(/^inmorural_tareas_revision_total\S* (\d+)/m)?.[1])')
  [ "$cuenta" = 2 ] && break
  sleep 0.3
done
[ "$cuenta" = 2 ] && ok "una segunda tarea en revisión suma" || falla "con dos tareas en revisión el contador dice $cuenta"

echo "4. API caída y sus consecuencias (${SECONDS} s)"
etapa sin-api
llega activa ApiNoDisponible
activas() { # las que Prometheus tiene que mostrar, en orden
  local obtenidas=''
  for _ in $(seq 60); do
    obtenidas=$(en_red <<< 'const a=await(await fetch("http://prometheus:9090/api/v1/alerts")).json();console.log(a.data.alerts.filter(x=>x.state==="firing").map(x=>x.labels.alertname).sort().join())')
    [ "$obtenidas" = "$1" ] && return
    sleep 0.3
  done
  falla "se esperaban activas $1 y están $obtenidas"
}
modo sin-api,lenta,errores,sin-latido
activas ApiNoDisponible,ErroresDeLaApi,EscriturasLentas,LecturasLentas,TrabajadorDetenido
sleep 4 # el tiempo de sobra para que Alertmanager las entregue, si no las omitiera
grep -qE 'Lentas|ErroresDeLaApi|TrabajadorDetenido' <<< "$(nuevos)" && falla "llegaron las consecuencias" || ok "las consecuencias no se avisan"
modo sin-api
activas ApiNoDisponible
etapa normal
llega normalizada ApiNoDisponible

echo "5. Collector caído (${SECONDS} s)"
desde=$(proxima_linea)
c stop -t 3 collector > /dev/null 2>&1
llega activa SinTelemetria
c start collector > /dev/null 2>&1
llega normalizada SinTelemetria
grep -q TrabajadorDetenido <<< "$(nuevos)" && falla "sin Collector se avisó además la cola" || ok "sin Collector no se avisa la cola"

echo "6. Privacidad, etiquetas y tableros (${SECONDS} s)"
guardado=$(en_red "$senuelo" << 'JS'
const leer = async (url) => (await fetch(url)).text();
const p = "http://prometheus:9090/api/v1";
const series = await leer(`${p}/series?${new URLSearchParams({ "match[]": '{__name__=~".+"}' })}`);
const todo = series + (await leer("http://alertmanager:9093/api/v2/alerts")) + (await leer("http://collector:8889/metrics"));
const etiquetas = new Set(JSON.parse(series).data.filter((s) => /^(inmorural_|httpcheck|tcpcheck)/.test(s.__name__)).flatMap(Object.keys));
const { data } = JSON.parse(await leer(`${p}/status/flags`));
console.log(todo.includes(process.argv[2]), /error_message|httpcheck_error|tcpcheck_error/.test(todo), data["storage.tsdb.retention.time"]);
console.log([...etiquetas].sort().join());
JS
)
[ "$(head -n 1 <<< "$guardado")" = "false false 30d" ] && ok "sin señuelos ni textos de error, y con 30 días" || falla "contenido inesperado: $guardado"
esperadas=__name__,cupo,exported_job,http_request_method,http_response_status_code,http_route,http_status_class,http_url,instance,job,le,parte,service_name,span_kind,span_name,status_code,tcpcheck_endpoint
[ "$(tail -n 1 <<< "$guardado")" = "$esperadas" ] && ok "solo las etiquetas previstas" || falla "etiquetas distintas: $guardado"
grep -q "$senuelo" <<< "$(avisos)" && falla "un aviso lleva el señuelo" || ok "los avisos no llevan señuelos"
grafana=$(en_red << 'JS'
const leer = async (ruta, opciones) => fetch(`http://grafana:3000${ruta}`, opciones);
const tableros = await (await leer("/api/search?type=dash-db")).json();
const salud = await (await leer("/api/datasources/uid/prometheus/health")).json();
const cambio = await leer("/api/dashboards/db", { method: "POST", headers: { "content-type": "application/json" }, body: '{"dashboard":{"title":"x"}}' });
console.log(tableros.map((t) => t.uid).sort().join(), salud.status, cambio.status);
JS
)
[ "$grafana" = "base,entrega,tareas,telemetria OK 403" ] && ok "Grafana carga los cuatro tableros y no admite cambios" || falla "Grafana: $grafana"
