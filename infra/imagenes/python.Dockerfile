# API, trabajador y preparación. Se construye desde la raíz del repositorio.
# Quien no puede elegir `--target`, como EasyPanel, pasa ETAPA: api, worker o preparacion.
ARG ETAPA=api
FROM ghcr.io/astral-sh/uv:0.14.0@sha256:63f073253f2826c7776cfd6072c08003422c4ada0ed87c7edc734ad2358f2c7f AS uv

FROM python:3.14-slim@sha256:6d1ef73b35eb9aa9e2e268517bc82e2e8ec7a74dbac397b46c70b020331084d0 AS base
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

FROM base AS construccion
COPY --from=uv /uv /usr/local/bin/uv
ENV UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never UV_PROJECT_ENVIRONMENT=/venv
WORKDIR /codigo
COPY pyproject.toml uv.lock ./
COPY apps/api/pyproject.toml apps/api/
COPY apps/worker/pyproject.toml apps/worker/
COPY packages/comun/pyproject.toml packages/comun/

# Estilo, tipos y pruebas. `docker build --target controles` falla si algo no cumple.
FROM construccion AS dependencias-controles
RUN --mount=type=cache,target=/root/.cache/uv uv sync --locked --all-packages --no-install-workspace
COPY apps/api apps/api
COPY apps/worker apps/worker
COPY packages/comun packages/comun
COPY packages/georef/datos.json packages/georef/
RUN --mount=type=cache,target=/root/.cache/uv uv sync --locked --all-packages
ENV PATH=/venv/bin:$PATH
COPY Definitiva/anexos Definitiva/anexos
COPY Definitiva/laboratorio-zen/vigente-S6 Definitiva/laboratorio-zen/vigente-S6
COPY apps/web/pruebas apps/web/pruebas

FROM dependencias-controles AS controles
RUN ruff check . && ruff format --check .
RUN mypy apps packages
RUN pytest -q -p no:cacheprovider

# Sin `--reinstall-package`, la caché de uv puede dejar en la imagen una versión vieja de nuestro código.
FROM construccion AS paquetes-api
RUN --mount=type=cache,target=/root/.cache/uv uv sync --locked --no-dev --package inmorural-api --no-install-workspace
COPY apps/api/inmorural_api apps/api/inmorural_api
COPY packages/comun/inmorural_comun packages/comun/inmorural_comun
COPY packages/georef/datos.json packages/georef/
RUN --mount=type=cache,target=/root/.cache/uv uv sync --locked --no-dev --package inmorural-api --no-editable \
  --reinstall-package inmorural-api --reinstall-package inmorural-comun

FROM construccion AS paquetes-worker
RUN --mount=type=cache,target=/root/.cache/uv uv sync --locked --no-dev --package inmorural-worker --no-install-workspace
COPY apps/worker/inmorural_worker apps/worker/inmorural_worker
COPY packages/comun/inmorural_comun packages/comun/inmorural_comun
RUN --mount=type=cache,target=/root/.cache/uv uv sync --locked --no-dev --package inmorural-worker --no-editable \
  --reinstall-package inmorural-worker --reinstall-package inmorural-comun

FROM base AS ejecucion
RUN useradd --system --uid 10001 --no-create-home inmorural
ENV PATH=/venv/bin:$PATH
USER inmorural

FROM ejecucion AS api
COPY --from=paquetes-api /venv /venv
EXPOSE 8000
HEALTHCHECK --interval=5s --timeout=4s --start-period=20s --retries=3 \
  CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/salud/listo', timeout=3)"]
CMD ["uvicorn", "inmorural_api.principal:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log", "--no-server-header"]

# Solo para entornos de ensayo. No se despliega.
FROM api AS datos
COPY apps/api/datos_sinteticos /ensayo/datos_sinteticos
ENV PYTHONPATH=/ensayo
HEALTHCHECK NONE
CMD ["python", "-m", "datos_sinteticos.cargar"]

FROM ejecucion AS worker
COPY --from=paquetes-worker /venv /venv
HEALTHCHECK --interval=5s --timeout=4s --start-period=20s --retries=3 CMD ["python", "-m", "inmorural_worker.estado"]
CMD ["python", "-m", "inmorural_worker"]

# Para EasyPanel, que no tiene pasos previos: deja la base y el almacén listos, y termina.
FROM api AS preparacion
COPY infra/almacen/preparar.py /preparar/almacen.py
COPY infra/easypanel/preparar.sh /preparar/preparar.sh
HEALTHCHECK NONE
CMD ["sh", "/preparar/preparar.sh"]

# La que sale si no se pide otra.
FROM ${ETAPA} AS final
