# shellcheck shell=bash
# Trabajo independiente del PostgreSQL en uso. Las revisiones se calculan en
# el proceso principal para comprobar después el esquema y los rechazos.
# B agrega una migración. C y D parten de B y fallan, cada una en un punto distinto.
# Las de ensayo siguen a la última del repositorio, para no repetir su número.
ultima=$(printf '%s\n' apps/api/inmorural_api/db/migraciones/versions/v*.py | sed -E 's/.*\/v([0-9]{4})_.*/\1/' | sort | tail -n 1)
rev_b=$(printf '%04d' $((10#$ultima + 1)))
rev_d=$(printf '%04d' $((10#$ultima + 2)))

preparar_versiones() {
  local paquete v i
  paquete=/venv/lib/python3.14/site-packages/inmorural_api
  version() { docker build --quiet -t "$1" - > /dev/null; } # recibe el Dockerfile por la entrada
  for v in "$version_b" "$version_c" "$version_d"; do
    for i in worker web entrada; do docker image tag "inmorural-$i:$version_a" "inmorural-$i:$v"; done
  done
  version "inmorural-api:$version_b" << FIN
FROM inmorural-api:$version_a
COPY <<PY $paquete/db/migraciones/versions/v${rev_b}_ensayo.py
from alembic import op
revision = "$rev_b"
down_revision = "$ultima"
def upgrade():
    op.execute("ALTER TABLE oferta ADD COLUMN ensayo text NOT NULL DEFAULT 'b'")
PY
FIN
  version "inmorural-api:$version_c" << FIN
FROM inmorural-api:$version_b
COPY <<PY $paquete/roto/__init__.py
PY
COPY <<PY $paquete/roto/rutas.py
router = None
PY
FIN
  version "inmorural-api:$version_d" << FIN
FROM inmorural-api:$version_b
COPY <<PY $paquete/db/migraciones/versions/v${rev_d}_rota.py
from alembic import op
revision = "$rev_d"
down_revision = "$rev_b"
def upgrade():
    op.execute("ALTER TABLE oferta DROP COLUMN no_existe")
PY
FIN
}
