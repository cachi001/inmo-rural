# Ficha pública y QR (C-16)

## Why

C-09 dejó una ficha pública mínima: texto, precio y contacto, sin ubicación, QR ni impresión. Quien recibe el enlace o lee un cartel tiene que ver los datos completos si la propiedad está disponible, y un aviso claro si está reservada o cerrada.

## What Changes

- **Ficha completa** en `/<inmobiliaria>/<referencia>`, con las maquetas de C-04: marca de la inmobiliaria, estado, precio con su unidad, medidas, características y zona en el mapa.
- **Consultar** abre WhatsApp o el correo de la inmobiliaria con la referencia ya escrita.
- **Código QR** en `/<inmobiliaria>/<referencia>/qr`. Lleva siempre a la misma dirección, aunque la propiedad se reserve, se venda o se vuelva a ofrecer.
- **Impresión** desde el navegador, en una hoja A4 con el QR y la fecha. Solo de una propiedad disponible.
- **Avisos** de reservada, vendida, alquilada, inexistente y sin servicio con el mismo diseño, sin datos comerciales.
- **Sin indexar** (`noindex`) en todas estas páginas.

**Pasa a otras fichas** (reparto del 2026-12-29, PR 33): fotos (C-11b), ocultar y retirar (C-13) y comprobar el QR de una baja (C-18a).

**Fuera del alcance:** catálogo y filtros (C-17), fracciones (C-15), recorrido 3D, portada, menú y pie públicos, PDF generado por el sistema y estadísticas de visitas.

## Capabilities

### New Capabilities

- `qr-e-impresion`: QR estable e impresión solo de lo disponible.

### Modified Capabilities

- `ficha-publica`: la ficha mínima pasa a ser la completa, con contacto directo y sin indexar.
- `contrato-api`: `Ficha` suma datos opcionales. Va en un pull request propio.

## Impact

- **Contrato:** `Ficha` suma `whatsapp`, `correo`, `uso_actual`, `acceso`, `agua` y `mejoras`, todos opcionales.
- **Base:** una migración con una función de lectura nueva. No cambia tablas ni las funciones que ya usa la API.
- **API:** `apps/api/inmorural_api/publico/`.
- **Web:** `apps/web/publico/` y las rutas de `apps/web/app/(sitio)/[slug]/[ref]/`.
- **Fuera de la zona:** `proxy.ts` (página del QR sin servicio y dominio del mapa) y, si hace falta, `ubicacion/Mapa.tsx`.
- **Dependencia nueva:** una biblioteca para dibujar el QR en el servidor, en un pull request propio.
- **Cruce con C-13:** C-13 cambia las reglas de `publico/` en la API y C-16 la pantalla. El segundo en unir se rebasa.
