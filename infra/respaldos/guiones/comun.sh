# Configuración de pgBackRest y rclone a partir de los archivos montados. Se incluye con `.`.
# shellcheck shell=sh
DESTINO=/run/respaldo/destino.env
CLAVES=/run/respaldo-claves

hay_destino() { [ -s "$DESTINO" ]; }
valor() { sed -n "s/^$1=//p" "$DESTINO" | tail -n 1 | tr -d '\r'; }

configurar_base() {
  url=$(valor URL)
  servidor=${url#https://}
  servidor=${servidor%%/*}
  puerto=443
  case $servidor in *:*) puerto=${servidor##*:}; servidor=${servidor%:*} ;; esac
  export PGBACKREST_STANZA=inmorural
  export PGBACKREST_PG1_PATH=/var/lib/postgresql/18/docker
  export PGBACKREST_PG1_SOCKET_PATH=/var/run/postgresql
  export PGBACKREST_PG1_USER=inmorural PGBACKREST_PG1_DATABASE=inmorural
  export PGBACKREST_LOG_LEVEL_FILE=off PGBACKREST_LOG_LEVEL_CONSOLE=warn
  export PGBACKREST_LOCK_PATH=/tmp/pgbackrest
  export PGBACKREST_COMPRESS_TYPE=zst
  export PGBACKREST_REPO1_TYPE=s3 PGBACKREST_REPO1_PATH=/base PGBACKREST_REPO1_S3_URI_STYLE=path
  export PGBACKREST_REPO1_S3_ENDPOINT="$servidor" PGBACKREST_REPO1_STORAGE_PORT="$puerto"
  PGBACKREST_REPO1_S3_BUCKET=$(valor CUBETA)
  PGBACKREST_REPO1_S3_REGION=$(valor REGION)
  PGBACKREST_REPO1_S3_KEY=$(valor CLAVE_ID)
  PGBACKREST_REPO1_S3_KEY_SECRET=$(valor CLAVE_SECRETA)
  PGBACKREST_REPO1_CIPHER_PASS=$(cat "$CLAVES/respaldo_base_clave")
  export PGBACKREST_REPO1_S3_BUCKET PGBACKREST_REPO1_S3_REGION PGBACKREST_REPO1_S3_KEY
  export PGBACKREST_REPO1_S3_KEY_SECRET PGBACKREST_REPO1_CIPHER_PASS
  export PGBACKREST_REPO1_CIPHER_TYPE=aes-256-cbc PGBACKREST_REPO1_RETENTION_FULL=4
  # Solo para un destino con certificado propio, como el del ensayo.
  [ -s /run/respaldo/ca.pem ] && export PGBACKREST_REPO1_STORAGE_CA_FILE=/run/respaldo/ca.pem
  return 0
}

# Remoto `cifrado:`, la carpeta de fotos del destino. Todo viaja y queda cifrado.
configurar_fotos() {
  export RCLONE_CONFIG=/dev/null RCLONE_LOG_LEVEL=ERROR
  export RCLONE_CONFIG_EXTERNO_TYPE=s3 RCLONE_CONFIG_EXTERNO_PROVIDER=Other
  export RCLONE_CONFIG_EXTERNO_FORCE_PATH_STYLE=true RCLONE_CONFIG_EXTERNO_NO_CHECK_BUCKET=true
  RCLONE_CONFIG_EXTERNO_ENDPOINT=$(valor URL)
  RCLONE_CONFIG_EXTERNO_REGION=$(valor REGION)
  RCLONE_CONFIG_EXTERNO_ACCESS_KEY_ID=$(valor CLAVE_ID)
  RCLONE_CONFIG_EXTERNO_SECRET_ACCESS_KEY=$(valor CLAVE_SECRETA)
  export RCLONE_CONFIG_EXTERNO_ENDPOINT RCLONE_CONFIG_EXTERNO_REGION
  export RCLONE_CONFIG_EXTERNO_ACCESS_KEY_ID RCLONE_CONFIG_EXTERNO_SECRET_ACCESS_KEY
  export RCLONE_CONFIG_CIFRADO_TYPE=crypt
  RCLONE_CONFIG_CIFRADO_REMOTE="externo:$(valor CUBETA)/fotos"
  RCLONE_CONFIG_CIFRADO_PASSWORD=$(rclone obscure - < "$CLAVES/respaldo_fotos_clave")
  RCLONE_CONFIG_CIFRADO_PASSWORD2=$(rclone obscure - < "$CLAVES/respaldo_fotos_sal")
  export RCLONE_CONFIG_CIFRADO_REMOTE RCLONE_CONFIG_CIFRADO_PASSWORD RCLONE_CONFIG_CIFRADO_PASSWORD2
  [ -s /run/respaldo/ca.pem ] && export RCLONE_CA_CERT=/run/respaldo/ca.pem
  return 0
}

# Remoto `almacen:`, el almacén de este entorno, con la clave montada en /run/almacen.
configurar_almacen() {
  export RCLONE_CONFIG_ALMACEN_TYPE=s3 RCLONE_CONFIG_ALMACEN_PROVIDER=Other
  export RCLONE_CONFIG_ALMACEN_FORCE_PATH_STYLE=true RCLONE_CONFIG_ALMACEN_NO_CHECK_BUCKET=true
  export RCLONE_CONFIG_ALMACEN_ENDPOINT=http://almacen:3900 RCLONE_CONFIG_ALMACEN_REGION=garage
  RCLONE_CONFIG_ALMACEN_ACCESS_KEY_ID=$(cat /run/almacen/almacen_clave_id)
  RCLONE_CONFIG_ALMACEN_SECRET_ACCESS_KEY=$(cat /run/almacen/almacen_clave_secreta)
  export RCLONE_CONFIG_ALMACEN_ACCESS_KEY_ID RCLONE_CONFIG_ALMACEN_SECRET_ACCESS_KEY
}
# shellcheck disable=SC2034 # la usan los guiones que incluyen este
CUBETA_DE_FOTOS=inmorural-fotos
