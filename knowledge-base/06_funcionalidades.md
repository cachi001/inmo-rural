# Funcionalidades

## Cobertura de la entrega P20

Las mejoras de carga afectan inventario, ubicación, fotos y revisión. La respuesta comercial vuelve a comprobar disponibilidad, mantiene la selección durante la copia y unifica unidades. El tratamiento de canales externos continúa siendo manual. AC1 se ensayó con dos agencias, sin atribuir funcionamiento a conectores aplazados.

El [catálogo del PR 71](https://github.com/cachi001/inmo-rural/pull/71) abarca búsqueda, mapa, ficha, galería, consulta y recorrido 3D. La [demostración](https://cortezalberto.github.io/inmorural-maquetas/#catalogo) usa datos ficticios.

[Estado y fuentes al 02/01/2027](../docs/actualizacion/estado.md) · [Comparar versiones](../docs/actualizacion/versiones.md)

Las historias HU01 a HU44 y su tratamiento están en [01 Funcional](../Definitiva/01-Funcional.md). El detalle por módulo, en [03 Módulos](../Definitiva/03-Modulos.md).

| Épica | Entra en el piloto | Historias |
|---|---|---|
| E01 Agencias y permisos | Solicitud y alta, equipo, contraseña temporal y suspensión | HU03–HU05 |
| E02 Inventario y publicación | Borrador, revisión, aprobación, ocultar y retirar | HU07, HU08, HU12–HU14 |
| E03 Ubicación y lotes | Punto privado, zona pública, entrada y lotes | HU09–HU11, HU37, HU38 (parcial) |
| E04 Catálogo y respuesta | Búsqueda, mapa, ficha, QR y respuesta | HU01, HU15, HU17–HU22 (con límites) |
| E05 Disponibilidad | Reservar, liberar, cerrar y reofertar | HU24–HU26 |
| E07 Contenido | Fotos autorizadas; sin video | HU34 |
| E09 Operación asistida | Control manual de bajas por canal | HU02, HU42 |
| E06 Interesados y E08 Panel | No entran | — |

## Agregadas por los cambios

| ID | Funcionalidad | Criterios |
|---|---|---|
| M1 | Recorrido mínimo temprano | Cargar, aprobar y obtener la respuesta copiable, antes del catálogo completo |
| M4 | Compartir desde el teléfono | Revalida vigencia igual que al copiar; no pide ni guarda destinatario |
