# Diseño

## Context

Motivo y alcance en [proposal.md](proposal.md). PostGIS 3.6 ya está en la imagen y en la base. La matriz ya da E03_01 a los tres perfiles y E03_02 como condicional al vendedor y al colaborador; el contrato declara las dos operaciones. La ficha pública sale de `ficha_publica`, una función con columnas fijas, y la vista previa usa el mismo armado (`_ficha`). No hay ninguna tabla geográfica ni mapa en la web.

## Goals / Non-Goals

**Goals:** que el punto privado no pueda salir por un descuido de la API: lo impide también la base.
**Non-Goals:** mapa público, contorno, barrera E02_13, llegada pública, búsqueda de direcciones, índices para el catálogo (C-17).

## Decisions

### 1. Tablas como en el modelo, permisos por columna
`ubicacion` y `permiso_precision` siguen `Definitiva/05-Datos.md`, con seguridad por fila forzada. El rol dueño de `ficha_publica_ubicada` recibe permiso solo sobre `agencia_id`, `revision_id`, `precision` y `punto_publico`: aunque alguien cambie la función, la base le niega las columnas privadas. Alternativa descartada: otra tabla pública, que duplica datos y puede quedar desfasada.

### 2. Un esquema público sin lugar para lo privado
La ficha usa un modelo propio con `precision` y `punto`. No se arma a partir del modelo privado quitando campos. `llegada` existe en el contrato y no se completa.

### 3. Orden de evaluación de E03_02
Identidad (401/403), forma (400), confirmar sin ser encargado (403), oferta tomada y versión (404/409), revisión editable (422), entrada respaldada (422), permiso de precisión (422), distancia (422). Todo en la transacción de `ejecutar`, con la oferta bloqueada. Si la base falla, 503.

### 4. Distancia mínima
`ST_Distance` sobre `geography`, en metros, contra el punto privado y la entrada; menos de 1.000 da 422. No rige para la exacta. No prueba que la zona se eligió con independencia, pero evita el error común de marcarla encima. Alternativa descartada: calcular la zona corriendo el punto privado, que la documentación prohíbe y se puede revertir.

### 5. Reglas en la base
Restricciones: exacta y llegada exigen entrada confirmada; confirmación con autor y fecha juntos; baja del permiso con fecha, autor y motivo juntos; `desde < hasta`. Un disparador rechaza cambiar la ubicación de una revisión que no es borrador, y otro borra la `autorizacion` autorizada cuando la ubicación cambia, como hace C-08 con el contenido.

### 6. Copia a la revisión siguiente
E02_08 abre la revisión con el número siguiente. En esa transacción se copia la ubicación de la revisión con el número anterior. La copia deja la entrada sin confirmar y sin llegada; si era exacta, pasa a `zona` sin punto público. El relevo (E02_12) no copia, como pide 04-API.

### 7. Permiso exacto por comando
`python -m inmorural_api.ubicacion.permiso alta|baja`, con agencia, revisión, persona, versión, clave e intervalo como argumentos. La constancia y el motivo entran por la entrada estándar, para que no queden en el historial ni en la lista de procesos. Reutiliza `ejecutar`, con las operaciones `OP_P_ALTA` y `OP_P_BAJA`, y comprueba que la persona sea encargado activo. ET_01 no las concilia: queda igual.

### 8. Exacta bloqueada en la publicación
`ubicacion_exacta` se suma a los faltantes, así frena vista previa, enviar y aprobar en un solo lugar. C-13 lo saca cuando exista E02_13. La función pública además devuelve la ubicación solo si no es exacta.

### 9. Mapa
MapLibre 6.23.1, cargado solo en esta pantalla y en el navegador. Base: Argenmap por TMS (`scheme: "tms"`), sin clave y con el crédito del IGN a la vista. La dirección va en una sola constante para poder cambiar de proveedor. La política de contenido suma ese dominio en `img-src` y `connect-src` en las rutas con sesión (`/ingresar`, `/panel` y `/administracion`): al navegar sin recargar, el navegador conserva la política de la primera página. Las públicas no lo habilitan. La rueda del mouse no mueve el mapa sin Ctrl o Cmd, para no trabar la página, y al marcar un punto lejos o fuera de la vista el mapa se acerca a él. Comprobado el 2026-12-28: responde 200 y admite otros orígenes.

### 10. Pantalla sin opción «exacta»
La web ofrece cercanía, paraje, zona y partido. Si una revisión ya es exacta, la muestra como solo lectura y explica que todavía no se puede publicar.

## Risks / Trade-offs

- [El navegador pide el mapa al IGN y este puede deducir la zona que se mira] → No recibe puntos ni datos de la propiedad, y se envía sin `Referer`. Pasarlo por el servidor propio queda para producción.
- [La zona a 1 km exacto en un lugar despoblado todavía orienta] → El encargado ve la zona y el círculo de 1 km antes de aprobar. La distancia es una constante.
- [Alguien escribe la ubicación en la descripción] → No se controla: la revisa el encargado al aprobar.
- [La ficha pública suma columnas] → Es otra función, `ficha_publica_ubicada`, y `ficha_publica` queda igual. Recrearla con otras columnas hacía fallar una vez por conexión a la API anterior, que sigue atendiendo durante la entrega («cached plan must not change result type»). La anterior se quita en una entrega posterior.
- [MapLibre agrega peso] → Se carga aparte, solo en «Ubicación» y en «Revisión» cuando hay zona.
- [Instalar PostGIS tarda más que el límite de 2 s por consulta] → `db/usuarios.py` lo instala como superusuario, con un límite propio de 60 s para ese paso.

## Migration Plan

Solo agrega. La bajada borra `ficha_publica_ubicada` y las dos tablas: únicamente para bases de ensayo. Las ofertas existentes quedan sin ubicación.

## UI Mockups

- Design system revision: 7
- Decision: yes (2026-12-28)
- Mockups: [mockups/](mockups/README.md)
- Approval: approved (2026-12-28, by user)
- Preview: rendered (2026-12-28, `mockups/previews/`)
- Visual verify: differences, all minor (2026-12-29, `mockups/verify/`)

### Comparación con la maqueta

Revisado en Chromium con la web compilada, la API y PostGIS reales, a 390 y 1440 de ancho: las diez pantallas de la maqueta y, además, la versión publicada. Sin errores de consola ni pedidos fallidos, salvo los del mapa cortado a propósito.

Diferencias menores:

1. La barra de secciones lleva los íconos que ya tenía en «Datos».
2. Los estados concuerdan en género: «Marcada», «Lista».
3. «Revisión» conserva lo que ya mostraba C-08 (permiso, historial y todos los datos). En el celular, la ubicación va después de esos cuadros y no segunda.
4. Una propiedad sin ubicación arranca con «Zona», el valor que da la API, y no con «Paraje».
5. La versión publicada o devuelta se ve sin editar, con el paso para corregirla: guardar los datos abre el borrador y copia la ubicación.
