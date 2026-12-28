# NGINX y preparación de claves. Se construye desde la raíz del repositorio.
FROM nginxinc/nginx-unprivileged:stable@sha256:ec0f7ecb1fbd84959ac114e65fb36074ffc97d4d51db0f18ee925162d889dcef
ENV NGINX_ENVSUBST_OUTPUT_DIR=/tmp NGINX_ENVSUBST_FILTER=^INMORURAL_
USER root
RUN rm /etc/nginx/conf.d/default.conf
COPY infra/entrada/nginx.conf /etc/nginx/nginx.conf
COPY infra/entrada/inmorural.conf.template /etc/nginx/templates/inmorural.conf.template
COPY --chmod=755 infra/entrada/preparar.sh /usr/local/bin/preparar-claves
USER nginx
EXPOSE 8080 8443
HEALTHCHECK --interval=5s --timeout=4s --start-period=20s --retries=3 \
  CMD ["curl", "-fsS", "-o", "/dev/null", "http://127.0.0.1:8080/estado-entrada"]
