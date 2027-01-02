# Modelo de datos

## Datos que cambian en la candidata

La base tiene 23 migraciones. La 0024 agrega a revision pedido_difusion_version y pedido_difusion_en. La 0025 agrega a archivo nombre_original y subido_por_id. La primera registra una solicitud y la segunda conserva la autoría de la subida. Las fotos históricas sin ambos datos no se atribuyen por inferencia. Contrastá el DBML con las migraciones para conocer las restricciones efectivas.

Las mejoras del catálogo del PR 71 reutilizan los datos de la ficha publicada. Para identificar cambios de esquema, cotejar cada versión con el [inventario de migraciones](../docs/actualizacion/migraciones.csv).

[Estado y fuentes al 02/01/2027](../docs/actualizacion/estado.md) · [Comparar versiones](../docs/actualizacion/versiones.md)

22 tablas del esquema de base, más `administrador` (M14). Diccionario en [05 Datos](../Definitiva/05-Datos.md) y esquema en [modelo.dbml](../Definitiva/anexos/modelo.dbml).

| Dominio | Tablas |
|---|---|
| Agencias y acceso | agencia, persona, solicitud_alta, acceso_temporal, membresia, administrador (invitacion, sin uso) |
| Inventario | inmueble, oferta, revision, autorizacion, publicacion |
| Ubicación | ubicacion, permiso_precision |
| Respuesta | preparacion |
| Disponibilidad | reserva, cierre, importe_cierre |
| Archivos | archivo, foto_revision |
| Transversal | actividad, comando, trabajo |

## Invariantes

- Toda clave de dominio incluye la agencia.
- La referencia es única por agencia, incluso después de una baja.
- Inmueble, oferta, revisión de trabajo y versión pública están separados.
- Importes decimales; un precio pendiente impide publicar.
- El punto privado, la zona pública, la entrada y el contorno son independientes (SRID 4326).
- Una sola reserva activa por oferta; claves de idempotencia contra repeticiones.
- El cambio, el comando, la actividad y el trabajo se confirman en una misma transacción.
- El número de intento de un trabajo nunca vuelve atrás. Reintentar a mano amplía su límite (`tope`).
- Nunca se sirve la foto original.

## Datos iniciales

Al arrancar solo existe la cuenta de administración. Las dos agencias de ensayo y sus datos inventados se cargan a pedido.

## Glosario

| Término | Significado |
|---|---|
| Inmueble | El bien físico |
| Oferta | Un negocio sobre un inmueble, con referencia propia |
| Revisión | Versión del contenido de una oferta |
| Publicada, oculta, retirada | Visibilidad de la oferta |
| Disponible, reservada, vendida, alquilada | Estado comercial, separado de la visibilidad |
| Superficie ofrecida, cubierta, de terreno | Medidas distintas que no se reemplazan entre sí |
| RN08 | Regla que informa qué dato falta antes de publicar |
| ZEN | Motor de reglas; fuera solo del piloto |
| Candidata | Versión exacta que se prueba y se acepta |
