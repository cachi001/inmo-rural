#!/bin/sh
# Crea las claves de este entorno la primera vez. Si ya existen, las conserva.
set -eu
umask 077
entrada=/claves/entrada

umask 022
mkdir -p /almacenes/trazas /almacenes/archivos /claves/base /claves/migraciones /claves/api /claves/trabajador /claves/plataforma "$entrada" \
  /claves/clerk_api /claves/clerk_gestion /claves/clerk_web /claves/clerk_ensayo \
  /claves/almacen /claves/almacen_api /claves/almacen_trabajador \
  /claves/almacen_respaldo /claves/respaldo /claves/respaldo_destino
umask 077
chmod 755 /claves/*
# Jaeger y el almacén no usan root, y sus imágenes no traen estas carpetas.
chown 10001:10001 /almacenes/trazas /almacenes/archivos

# Una clave por usuario de la base. Cada volumen se monta solo en el servicio que la usa.
for usuario in base migraciones api trabajador plataforma; do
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

# Almacén de fotos: el secreto entre sus nodos y el token de administración son solo suyos y de
# su preparación; Garage rechaza un secreto que otros pueden leer. La API y el trabajador
# tienen una clave cada uno, que la preparación del almacén importa.
for nombre in rpc_secret admin_token; do
  if [ -s "/claves/almacen/$nombre" ]; then
    echo "Almacén, $nombre: se conserva"
    continue
  fi
  openssl rand -hex 32 > "/claves/almacen/nueva"
  chown 10001:10001 /claves/almacen/nueva
  chmod 400 /claves/almacen/nueva
  mv /claves/almacen/nueva "/claves/almacen/$nombre"
  echo "Almacén, $nombre: creado"
done
for servicio in api trabajador respaldo; do
  carpeta=/claves/almacen_$servicio
  if [ -s "$carpeta/almacen_clave_id" ] && [ -s "$carpeta/almacen_clave_secreta" ]; then
    echo "Clave del almacén para $servicio: se conserva"
    continue
  fi
  # Garage solo importa identificadores con este formato.
  printf 'GK%s' "$(openssl rand -hex 12)" > "$carpeta/id.nuevo"
  openssl rand -hex 32 | tr -d '\n' > "$carpeta/secreta.nueva"
  chmod 444 "$carpeta/id.nuevo" "$carpeta/secreta.nueva"
  mv "$carpeta/secreta.nueva" "$carpeta/almacen_clave_secreta"
  mv "$carpeta/id.nuevo" "$carpeta/almacen_clave_id"
  echo "Clave del almacén para $servicio: creada"
done

# Los carga y los lee el usuario de PostgreSQL (999).
chown 999:999 /claves/respaldo /claves/respaldo_destino
# Claves con las que se cifran los respaldos, legibles solo por la base (usuario 999). Sin una
# copia fuera del servidor, las copias no se pueden leer: ver infra/respaldos/README.md.
for nombre in respaldo_base_clave respaldo_fotos_clave respaldo_fotos_sal; do
  if [ -s "/claves/respaldo/$nombre" ]; then
    echo "Respaldo, $nombre: se conserva"
    continue
  fi
  openssl rand -hex 32 | tr -d '\n' > /claves/respaldo/nueva
  chown 999:999 /claves/respaldo/nueva
  chmod 400 /claves/respaldo/nueva
  mv /claves/respaldo/nueva "/claves/respaldo/$nombre"
  echo "Respaldo, $nombre: creada"
done

# Sin claves de Clerk, el entorno arranca con unas de ensayo generadas acá: nadie puede ingresar
# desde el navegador, pero las pruebas firman sus propios tokens. Las reales las carga
# infra/cargar-claves-clerk.sh y no se pisan.
emisor=/claves/clerk_api/clerk_emisor
publica=/claves/clerk_api/clerk_clave_publica
publicable=/claves/clerk_web/clerk_clave_publicable
secreta=/claves/clerk_web/clerk_clave_secreta
if [ -s "$emisor" ] && [ -s "$publica" ] && [ -s "$publicable" ] && [ -s "$secreta" ]; then
  echo "Claves de Clerk: se conservan"
else
  # Dominio reservado: no existe.
  dominio=identidad.ensayo.invalid
  privada=/claves/clerk_ensayo/clerk_clave_privada
  rm -f "$emisor" "$publica" "$publicable" "$secreta" "$privada"
  openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:2048 -out "$privada" 2> /dev/null
  openssl pkey -in "$privada" -pubout -out "$publica"
  printf 'https://%s' "$dominio" > "$emisor"
  printf 'pk_test_%s' "$(printf '%s$' "$dominio" | openssl base64 -A)" > "$publicable"
  printf 'sk_test_%s' "$(openssl rand -hex 24)" > "$secreta"
  chmod 444 "$emisor" "$publica" "$publicable" "$secreta"
  chmod 400 "$privada"
  echo "Claves de Clerk: creadas las de ensayo"
fi
# La API usa la misma clave secreta que la web, desde su propio volumen.
gestion=/claves/clerk_gestion/clerk_clave_secreta
if ! cmp -s "$secreta" "$gestion"; then
  cp "$secreta" "$gestion.nueva"
  chmod 444 "$gestion.nueva"
  mv "$gestion.nueva" "$gestion"
fi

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
