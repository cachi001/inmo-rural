# Arquitectura propuesta

Base: [07 Arquitectura](../Definitiva/07-Arquitectura.md).

## Patrones

| Patrón | Dónde | Por qué |
|---|---|---|
| Autorización en la API por acción | Toda operación privada | Aísla agencias |
| Idempotencia y versión esperada | Mutaciones | Evita duplicados y pisadas |
| Trabajo en cola transaccional | Copias de fotos | Recupera sin repetir efectos |
| Regla detrás de una interfaz | RN08 | Reemplazar la función por ZEN sin rehacer |

## Estructura de directorios

**Suposición**, a confirmar en el primer cambio:

```text
apps/web      Next.js
apps/api      API en Python
apps/worker   trabajador en Python
packages/     contratos y observabilidad compartidos
infra/        compose, NGINX y telemetría
```

## Seguridad

Las P0 de la [revisión](../Definitiva/12-Propuesta-seguridad.md) entran al alcance (M8):

| ID | Control |
|---|---|
| S06 | Secretos fuera del código y las imágenes, con rotación y escaneo |
| S04 | Usuario de base limitado y seguridad por fila |
| S03 | HTTPS, HSTS, CORS cerrado, CSP y CSRF si hay cookies |
| S01 | Segundo factor para P y R |
| S09 | Respaldos cifrados y fuera del servidor |

Las P1 (S02, S05, S07, S08, S10–S13) siguen como propuesta.

## Observabilidad (M9)

Según la [propuesta](../Definitiva/11-Propuesta-observabilidad.md): módulo común para API y trabajador, envío real de logs a Loki, alertas solo sobre métricas que existen y ningún dato personal en las señales.

## Variables de entorno

(TBD). Ningún secreto se guarda en el repositorio.

## Recuperación

Una sola instalación: si el servidor cae, todo se detiene. Objetivos en [13](13_infraestructura_y_operacion.md); aceptados en D08, falta medirlos.
