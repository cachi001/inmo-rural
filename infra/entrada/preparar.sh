#!/bin/sh
# Crea las claves de este entorno la primera vez. Si ya existen, las conserva.
set -eu
umask 077
entrada=/claves/entrada

umask 022; mkdir -p /almacenes/trazas /claves/base /claves/migraciones /claves/api /claves/trabajador "$entrada"; umask 077
chmod 755 /claves/*
# Jaeger no usa root y su imagen no trae esta carpeta.
chown 10001:10001 /almacenes/trazas

# Una clave por usuario de la base. Cada volumen se monta solo en el servicio que la usa.
for usuario in base migraciones api trabajador; do
  carpeta=/claves/$usuario
  if [ -s "$carpeta/base_clave" ]; then
    echo "Clave de $usuario: se conserva"
    continue
  fi
  openssl rand -hex 32 > "$carpeta/nueva"
  # El servicio que la lee no usa root, y su número de usuario cambia según la imagen.
  chmod 444 "$carpeta/nueva"
  mv "$carpeta/nueva" "$carpeta/base_clave"
  echo "Clave de $usuario: creada"
done

if [ -s "$entrada/certificado.pem" ] && [ -s "$entrada/certificado.clave" ] &&
  openssl x509 -checkend 2592000 -noout -in "$entrada/certificado.pem" > /dev/null &&
  openssl x509 -checkhost "$INMORURAL_NOMBRE" -noout -in "$entrada/certificado.pem" | grep -q "does match"; then
  echo "Certificado: se conserva"
else
  openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -days 365 \
    -subj "/CN=$INMORURAL_NOMBRE" -addext "subjectAltName=DNS:$INMORURAL_NOMBRE" \
    -keyout "$entrada/certificado.clave" -out "$entrada/certificado.pem" 2> /dev/null
  chown 101:101 "$entrada/certificado.clave" "$entrada/certificado.pem"
  chmod 400 "$entrada/certificado.clave"
  chmod 444 "$entrada/certificado.pem"
  echo "Certificado: creado"
fi
