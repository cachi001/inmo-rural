# Diseño

## Context

C-08 dejó la oferta publicada con `revision_publica_id` y `version_comercial`. La tabla `comando` ya prevé E04_04, la matriz ya da E04_04 a E04_06 al encargado y al vendedor, y el contrato declara las cuatro operaciones. No existe la tabla `preparacion` ni ninguna lectura pública: todo lo de la agencia está bajo seguridad por fila.

## Goals / Non-Goals

**Goals:** E04_02, E04_04, E04_05 y E04_06; ficha pública mínima y pantalla «Responder consultas».
**Non-Goals:** compartir (M4), fotos, ubicación, QR, catálogo, ET_01 para preparaciones, medición de tiempos.

## Decisions

### 1. Vigencia de 30 minutos
`vence_en = creado_en + 30 min`. La documentación no fija el plazo; alcanza para revisar y copiar, y preparar otra vez cuesta un clic. Repetir la misma clave no reinicia el plazo.

### 2. La caducidad se calcula al leer
Una preparación está vigente si: no venció, la oferta sigue `publicada` y `disponible`, `version_comercial` y `revision_publica_id` coinciden con los guardados y la agencia está activa. Si no, E04_05 la proyecta `caducada` sin texto ni url, sin escribir. Así las operaciones que suben `version_comercial` (hoy E02_12; después C-12 y C-13) la invalidan sin tocar su código.

### 3. El texto se arma de la revisión publicada
No hay columna de texto: el texto sale siempre igual de la revisión guardada, que no cambia. Formato, sin saludo (el contrato dice que el saludo no se transmite):

```
<título> (ref. <referencia>), en <zona>.
<En venta | En alquiler>, disponible · <superficie> · <precio>.
Fotos y ubicación: <url>
```

La operación y el estado van en el texto porque `Definitiva/02-Reglas-de-negocio.md` los exige: sin ellos, un alquiler se lee como venta. La `url` es la misma que la vista previa de C-08: `INMORURAL_SITIO/<agencia>/<referencia>`.

### 4. Copiar y cancelar
E04_06 toma la preparación con `FOR UPDATE`, compara `X-Version-Esperada`, revalida con la regla 2 y pasa a `habilitada` o `cancelada` sumando 1 a la versión. Una caducada da 409 sin contenido, también repitiendo la clave. Misma clave y misma intención sobre una habilitada todavía vigente devuelve la misma habilitación.

### 5. Lectura pública
Una función `SECURITY DEFINER` (como `agencia_por_slug`) devuelve solo lo que la ficha necesita, de una agencia activa, por slug y referencia: visibilidad, disponibilidad y datos de la revisión publicada. No expone otras columnas. Borrador u oculta: 404; retirada: 410 neutro; reservada, vendida o alquilada: `Antecedente`; total fuera de rango: 404.

La ficha pública lee con un grupo de conexiones propio (`publica`, 2 por réplica): un pico de visitas sin sesión no deja sin lecturas al panel.

### 6. Canal de la ficha
`contacto` sale de `agencia.contacto`. D03-01 (canal de ensayo) sigue pendiente; el piloto usa datos sintéticos.

### 7. Códigos de error
Se usan los del código (`no_encontrado`, `retirado`, `conflicto`), no los ejemplos del contrato (`NO_VISIBLE`, `RETIRADA`), para no romper otras fichas.

## Risks / Trade-offs

- Lectura pública fuera de la seguridad por fila → la función devuelve columnas fijas, y hay pruebas con dos agencias y con cada estado.
- Invalidaciones que no cambian `version_comercial` (suspensión, canal, imagen) → hoy no existen; la regla 2 ya mira la agencia, y K02 lo deja anotado para C-19.
