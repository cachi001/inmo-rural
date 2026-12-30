# NGINX y preparación de claves. Se construye desde la raíz del repositorio.
FROM nginxinc/nginx-unprivileged:stable@sha256:ec0f7ecb1fbd84959ac114e65fb36074ffc97d4d51db0f18ee925162d889dcef
ENV NGINX_ENVSUBST_OUTPUT_DIR=/tmp NGINX_ENVSUBST_FILTER=^INMORURAL_
# Valores de compose.yml. En EasyPanel se cambian desde el panel: infra/easypanel.md.
ENV INMORURAL_MODO=propio INMORURAL_API_DESTINO=api:8000 INMORURAL_WEB_DESTINO=web:3000 \
  INMORURAL_PUERTO_HTTPS=8443 INMORURAL_PROXY_CONFIABLE=10.0.0.0/8
USER root
RUN rm /etc/nginx/conf.d/default.conf
COPY infra/entrada/nginx.conf /etc/nginx/nginx.conf
COPY infra/entrada/*.template /etc/nginx/templates/
COPY --chmod=755 infra/entrada/preparar.sh /usr/local/bin/preparar-claves
USER nginx
EXPOSE 8080 8443
HEALTHCHECK --interval=5s --timeout=4s --start-period=20s --retries=3 \
  CMD ["curl", "-fsS", "-o", "/dev/null", "http://127.0.0.1:8080/estado-entrada"]
