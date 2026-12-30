# La base de datos con pgBackRest y rclone. La usan `base` y `respaldo`. Se construye desde la raíz.
# Su etiqueta no sigue a la versión de la aplicación: entregar una versión no reinicia la base.
FROM rclone/rclone:1.76.1@sha256:62dae32d3bf7a5d665b6bdb184ae8a154f94a4ef3481de0172d9f25768166134 AS rclone

FROM postgis/postgis:18-3.6@sha256:4a43e3c3e5d55b9208240fc71db543b79c638766280c625a425bd0a2390989c4
RUN apt-get update \
  && apt-get install -y --no-install-recommends "pgbackrest=2.60.*" curl jq \
  && rm -rf /var/lib/apt/lists/*
COPY --from=rclone /usr/local/bin/rclone /usr/local/bin/rclone
COPY --chmod=755 infra/respaldos/guiones/ /opt/respaldos/
