## Why

El ensayo UX-04 detectó un error de carga junto a la foto recibida y una demora sin confirmación al ir a Revisión. La persona debe poder continuar sin duplicar la foto ni guardar dos veces.

## What Changes

- Consultar el intento propio de forma privada y distinguir un archivo rechazado de una respuesta incierta.
- Separar el guardado de la apertura de Revisión y ofrecer recuperación ante demoras.
- Reflejar automáticamente decisiones de Fotos y de difusión pendientes en el panel de quien carga la ficha, sin cambiar las reglas ni los controles.
- Conservar en la pestaña de quien subió cada imagen su nombre original al volver a leer las autorizaciones.
- Conservar el nombre de las nuevas fotos al volver a abrir la ficha, de forma privada para su autor y sin almacenarlo en el navegador.
- Identificar borradores similares por su referencia y explicar la diferencia entre subir, autorizar y agregar una imagen.
- Ensayar el recorrido con servicios locales, fichas ficticias y sesiones limpias para moderación.
- Corregir la visibilidad y los controles táctiles de la carga en celulares según el reensayo de T23. Conservar el envío único, diagnosticar el mapa y contrastar ambos perfiles simulados.

## Capabilities

### New Capabilities

- `recepcion-y-continuidad` — Confirmación de subidas y apertura de la revisión de una ficha.

### Modified Capabilities

Sin cambios en las reglas de permiso, publicación o formato.

## Impact

E07_01 a E07_03, contrato y cliente, panel web, migración aditiva 0025 para nuevas subidas, pruebas y material de UX-04. Sin usuarios de producción, despliegue ni envío a GitHub. Continuación SDD aprobada por el usuario el 31/12/2026.
