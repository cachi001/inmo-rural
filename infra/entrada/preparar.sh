#!/bin/sh
# Crea las claves de este entorno la primera vez. Si ya existen, las conserva.
set -eu
umask 077
base=/claves/base
entrada=/claves/entrada

chmod 755 "$base" "$entrada"

if [ ! -s "$base/base_clave" ]; then
  openssl rand -hex 32 > "$base/nueva"
  # La leen usuarios distintos (base, API y trabajador); el volumen se monta solo en ellos.
  chmod 444 "$base/nueva"
  mv "$base/nueva" "$base/base_clave"
  echo "Clave de la base: creada"
else
  echo "Clave de la base: se conserva"
fi

if [ -s "$entrada/certificado.pem" ] && [ -s "$entrada/certificado.clave" ] &&
  openssl x509 -checkend 2592000 -noout -in "$entrada/certificado.pem" > /dev/null &&
  openssl x509 -checkhost "$COEVO_NOMBRE" -noout -in "$entrada/certificado.pem" | grep -q "does match"; then
  echo "Certificado: se conserva"
else
  openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -days 365 \
    -subj "/CN=$COEVO_NOMBRE" -addext "subjectAltName=DNS:$COEVO_NOMBRE" \
    -keyout "$entrada/certificado.clave" -out "$entrada/certificado.pem" 2> /dev/null
  chown 101:101 "$entrada/certificado.clave" "$entrada/certificado.pem"
  chmod 400 "$entrada/certificado.clave"
  chmod 444 "$entrada/certificado.pem"
  echo "Certificado: creado"
fi
