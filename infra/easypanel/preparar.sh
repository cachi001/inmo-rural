#!/bin/sh
# Lo que en compose.yml hacen `usuarios`, `migraciones`, `administrador` y
# `almacen-preparacion`. Se puede repetir. Si algo no está listo, falla y se reintenta.
set -eu

echo "Usuarios de la base"
INMORURAL_BASE_USUARIO=inmorural python -m inmorural_api.db.usuarios
echo "Migraciones"
INMORURAL_BASE_USUARIO=inmorural_migraciones INMORURAL_SECRETOS=/run/claves/migraciones \
  python -m inmorural_api.db.migrar
echo "Cuenta de administración"
INMORURAL_BASE_USUARIO=inmorural_migraciones INMORURAL_SECRETOS=/run/claves/migraciones \
  python -m inmorural_api.auth.administrador
echo "Almacén de fotos"
# Sin respaldo de fotos por ahora: solo las claves de la API y del trabajador.
ALMACEN_SERVICIOS=api:rw,trabajador:rw python /preparar/almacen.py
