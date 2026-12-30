#!/usr/bin/env bash
# Los mismos controles que corre la integración. Desde la raíz:
#   bash infra/controles.sh python | web | alertas | secretos
set -euo pipefail
export MSYS_NO_PATHCONV=1
gitleaks=ghcr.io/gitleaks/gitleaks:v8.30.1@sha256:c00b6bd0aeb3071cbcb79009cb16a60dd9e0a7c60e2be9ab65d25e6bc8abbb7f

raiz() { if command -v cygpath > /dev/null; then cygpath -m "$PWD"; else pwd; fi; }

case "${1:-}" in
  python | web)
    # Sin exportar la imagen: interesa que el control pase, no conservarla.
    docker build --progress=plain -f "infra/imagenes/$1.Dockerfile" --target controles --output type=cacheonly .
    ;;
  alertas)
    bash infra/pruebas/alertas.sh
    ;;
  secretos)
    # El escáner tiene que detectar una clave ficticia; se arma acá para no guardarla en el repositorio.
    if printf 'aws_access_key_id = "%s%s"\n' AKIA Z7QX3NVT5LRW2KPD | docker run --rm -i "$gitleaks" stdin --no-banner --redact > /dev/null 2>&1; then
      echo "El escáner no detectó la clave ficticia" >&2
      exit 1
    fi
    echo "El escáner detecta la clave ficticia"
    if [ -d .git ]; then
      docker run --rm -v "$(raiz):/codigo:ro" -e GIT_CONFIG_COUNT=1 -e GIT_CONFIG_KEY_0=safe.directory -e GIT_CONFIG_VALUE_0=/codigo "$gitleaks" git /codigo --config /codigo/.gitleaks.toml --gitleaks-ignore-path /codigo/.gitleaksignore --no-banner --redact --verbose
    fi
    # Solo los archivos versionados o por versionar: lo ignorado no llega al repositorio.
    git ls-files -z --cached --others --exclude-standard | tar --null -T - -cf - |
      docker run --rm -i --entrypoint sh "$gitleaks" -c 'mkdir /tmp/codigo && tar xf - -C /tmp/codigo && gitleaks dir /tmp/codigo --config /tmp/codigo/.gitleaks.toml --no-banner --redact --verbose'
    ;;
  *)
    echo "Uso: bash infra/controles.sh python | web | alertas | secretos" >&2
    exit 2
    ;;
esac
