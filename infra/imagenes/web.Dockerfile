# Web. Se construye desde la raíz del repositorio.
FROM node:26-slim@sha256:a74d637856659a6f5bb7e8e815a0c9c0be1901711ae0d0279c1e8a53e8d0c27e AS base
ENV NEXT_TELEMETRY_DISABLED=1

FROM base AS dependencias
RUN npm install --global pnpm@12.31.0
WORKDIR /codigo
COPY package.json pnpm-lock.yaml pnpm-workspace.yaml ./
COPY apps/web/package.json apps/web/
COPY packages/cliente/package.json packages/cliente/
COPY packages/georef/package.json packages/georef/
RUN --mount=type=cache,target=/pnpm pnpm install --frozen-lockfile --store-dir /pnpm

FROM dependencias AS codigo
COPY design-system design-system
COPY packages/cliente packages/cliente
COPY packages/georef packages/georef
COPY apps/web apps/web

# Estilo, tipos, pruebas y cliente. `docker build --target controles` falla si algo no cumple.
FROM codigo AS controles
COPY Definitiva/anexos/openapi.json Definitiva/anexos/openapi.json
RUN pnpm --filter @inmorural/cliente controlar
RUN pnpm --filter @inmorural/web tipos
RUN pnpm --filter @inmorural/web estilo
RUN pnpm --filter @inmorural/web pruebas

FROM codigo AS compilacion
RUN pnpm --filter @inmorural/web build

FROM base AS web
ENV NODE_ENV=production HOSTNAME=0.0.0.0 PORT=3000
WORKDIR /app
COPY --from=compilacion /codigo/apps/web/.next/standalone ./
COPY --from=compilacion /codigo/apps/web/.next/static apps/web/.next/static
COPY --from=compilacion /codigo/apps/web/public apps/web/public
COPY --chmod=755 infra/imagenes/iniciar-web.sh /usr/local/bin/iniciar-web
USER node
EXPOSE 3000
# Vida del proceso, no de la API: la web tiene que poder informar que la API está caída.
HEALTHCHECK --interval=5s --timeout=4s --start-period=20s --retries=3 \
  CMD ["node", "-e", "require('node:net').connect(3000,'127.0.0.1').on('connect',()=>process.exit(0)).on('error',()=>process.exit(1))"]
CMD ["iniciar-web"]
