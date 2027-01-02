# Reglas de negocio

## Reglas en revisión

En la candidata, una modificación de las fotos del borrador obliga a revisar el permiso de difusión antes del envío. Un pedido pendiente no equivale a una autorización. Para precio por hectárea, un total inferior a un centavo se omite antes de redondear. La tarifa sigue visible. Si faltan datos, el panel identifica cuál falta.

En la prueba del PR 71 se debe volver a comprobar la disponibilidad antes de confirmar una consulta. Si cambia la oferta, no se debe reutilizar el texto previo.

[Estado y fuentes al 02/01/2027](../docs/actualizacion/estado.md) · [Comparar versiones](../docs/actualizacion/versiones.md)

Selección de las que no se pueden romper. El texto completo de las 50 está en [02 Reglas](../Definitiva/02-Reglas-de-negocio.md), con los mismos códigos.

## Publicación
- **RN15** Solo R aprueba. Editar no cambia lo publicado. Ocultar, proteger o retirar no dependen del motor de reglas.
- **RN16** Solo se ofrece una revisión aprobada, publicada y disponible.
- **RN08** Faltantes por tipo: campo, superficie ofrecida; casa, superficie cubierta; lote, fracción y superficie ofrecida. No aprueba ni autoriza.
- **RN09** Solo campo, lote individual y casa se difunden (M10). Una casa se informa por precio total o «a consultar», nunca por hectárea.
- **RN14** Máximo 30 fotos y 12 destacados por revisión.

## Precio y medidas
- **RN19** Precio con moneda y base, o «a consultar» explícito.
- **RN27** Leer formato argentino y mostrarlo antes de confirmar.
- **RN17** «Más de» excluye el valor; «desde» y «hasta» lo incluyen.

## Ubicación
- **RN10** Precisión aproximada salvo permiso expreso.
- **RN12** Indicar llegada solo con entrada confirmada y autorización de R.

## Respuesta y disponibilidad
- **RN23** Releer vigencia, permisos y disponibilidad antes de habilitar.
- **RN24** La habilitación no acredita envío. Cambia con M4: ver [11](11_cambios_sobre_r14s6.md).
- **RN25** Reservan R u O; solo R libera o cierra. La reserva no vence sola.

## Globales
- **RN47** Cruce entre agencias, dato privado expuesto, precio incorrecto u oferta retirada difundida: se detiene el piloto.
