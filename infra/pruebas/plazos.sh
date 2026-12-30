# shellcheck shell=bash
# Copia las configuraciones con los plazos en segundos, para no esperar minutos en las pruebas.
# Los plazos reales se prueban con tiempo simulado: infra/alertas/pruebas/reglas.yml.
acortar_plazos() { # carpeta de destino, y la misma como la ve Docker
  cp -R infra/alertas "$1/alertas"
  sed -i -E 's/\[15m:30s\]/[20s:1s]/; s/\[15m\]/[20s]/; s/offset 1m/offset 5s/; s/offset 5m/offset 12s/; s/\[5m\]/[12s]/g; s/for: 1m/for: 3s/; s/for: 2m/for: 3s/; s/for: 5m/for: 8s/' "$1/alertas/reglas.yml"
  sed -i -E 's/_interval: 15s/_interval: 1s/' "$1/alertas/prometheus.yml"
  sed -i -E 's/group_wait: .*/group_wait: 1s/; s/group_interval: .*/group_interval: 1s/' "$1/alertas/alertmanager.yml"
  sed -E 's/_interval: 15s/_interval: 1s/' infra/telemetria/collector.yaml > "$1/collector.yaml"
  cat > "$1/rapido.yml" << FIN
services:
  prometheus: { volumes: ["$2/alertas:/etc/alertas:ro"] }
  alertmanager: { volumes: ["$2/alertas:/etc/alertas:ro"] }
  collector: { volumes: ["$2/collector.yaml:/etc/collector.yaml:ro"] }
FIN
  chmod -R a+rX "$1"
}
