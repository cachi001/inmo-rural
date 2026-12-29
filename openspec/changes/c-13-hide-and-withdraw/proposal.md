# Proposal

## Why

Hoy no se puede sacar del sitio una propiedad publicada: ni ocultarla ante un problema, ni retirarla, ni cortar una ubicación que el propietario ya no autoriza. Por eso C-10 dejó frenadas las ubicaciones exactas. C-13 agrega esa salida, que esperan C-11b, C-18a, C-18b, C-19a y C-19b.

## What Changes

- **Ocultar** una publicada: el enlace da 404 al instante. Funciona aunque falle RN08, y también si está reservada o cerrada.
- **Proteger la ubicación**: oculta y deja una barrera. Rige hasta aprobar otra versión con ubicación aproximada y mostrarla.
- **Mostrar** una oculta: solo si sigue cumpliendo las reglas, el permiso de difusión y el de ubicación.
- **Retirar** para siempre: el enlace da 410. Con reserva activa, primero hay que liberarla. Un borrador se descarta con la misma acción.
- **Ubicación exacta**: se quita el freno de C-10. Se muestra solo con el permiso vigente. Al vencer, el enlace da 404; al darlo de baja, la propiedad se oculta y queda protegida.
- **Respuesta preparada**: caduca ante cualquiera de esos cambios.
- **Regla única de visibilidad** en la base, que usan la ficha y, después, el catálogo.
- Pantallas en el detalle de la propiedad, con maqueta aprobada antes de construirlas.

Fuera de alcance: fotos de una baja (C-11b), QR de una baja (C-18a), catálogo (C-17 y C-18b), registro externo de descartes (OP-D) y elegir «exacta» desde la pantalla de ubicación (decisión 2 de [design.md](design.md)).

## Capabilities

### New Capabilities

- `visibilidad-de-ofertas`: ocultar, proteger, mostrar, retirar y la barrera sobre la ubicación.

### Modified Capabilities

- `permiso-de-precision`: la exacta se puede publicar con permiso vigente; qué pasa al vencer o darlo de baja.
- `ficha-publica`: ubicación exacta y permiso vencido.
- `catalogo-publico`: no lista una exacta sin permiso vigente.
- `ubicacion-privada`: la entrada puede salir al público, solo si es exacta con permiso y llegada autorizada.
- `respuesta-copiable`: caduca al perder el permiso de ubicación.

## Impact

- **Base:** una migración que solo agrega: la regla de visibilidad y otra función de lectura pública. Es la `0016`: la `0014` es de C-15 y la `0015`, de C-17. También suma al catálogo de C-17 la condición del permiso.
- **API:** E02_13 en `apps/api/inmorural_api/visibilidad/`. El contrato no cambia y la matriz de permisos ya la incluye.
- **Web:** `apps/web/visibilidad/`.
- **Fuera de la zona de la ficha:** `revision/` (freno y barrera al aprobar), `ubicacion/permiso.py` (baja), `respuesta/` (caducidad), `apps/web/disponibilidad/` y `apps/web/cartera/` (acciones y avisos del detalle), `apps/web/publico/` (ficha con la exacta), y `apps/web/ubicacion/` y `apps/web/revision/` (textos que dicen que la exacta no se puede publicar).
- **Coordinación:** C-16 cambia la misma consulta pública. C-13 parte de su versión, ya unida.
- **Gobernanza CRÍTICO:** no se escribe código hasta que `m7` apruebe esta propuesta y la maqueta. El PR lo revisa otra persona.
