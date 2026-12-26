# Qué se acepta en la regresión de R13

[Inicio](LEEME.md) · [Plan](Plan.md) · [Matriz descargable](trazabilidad/Criterios-15.csv) · [Pruebas de la candidata](trazabilidad/Aceptacion-37.csv)

Los rótulos A01 a A15 se conservan del backlog de R3 para que sea posible compararlos con su alcance original. B57 exige volver a verificar los ocho críticos y recorrer A01 a A10 con los límites siguientes. Las referencias PR y AC son pruebas relacionadas. Cuando no cubran una parte del criterio, adjuntar también la evidencia de la tarea citada. Registrar versión, responsable, fecha, resultado y evidencia en el acta de B57 antes de B59.

**Pilotar** conserva la función en el ensayo aislado. **Acotar** comprueba una parte. **Postergar** y **Opcional** requieren evidencias de exclusión o de un control compartido y nunca dan por aprobada la función aplazada. Ningún estado de esta matriz representa pruebas ya ejecutadas.

## Recorrido aplicable

| Criterio original R3 | Tratamiento | Resultado que verificar en B57 | Trabajo de apoyo | Pruebas relacionadas | Límite |
| --- | --- | --- | --- | --- | --- |
| A01 · Aislar las inmobiliarias | Pilotar | Usar la misma referencia en dos agencias. Tras revocar el vínculo en A se deniega la siguiente operación allí. B sigue operativa sin cruces de información. | B14, B15, B16, B17, B91 | PR01, PR02, PR20, PR34, PR43 | No habilitar el acceso distribuido por esta prueba. |
| A02 · Validar la cartera inicial | Pilotar | Exigir once referencias con fuente, permiso y vigencia o motivo de ocultación. Validar también sin conexión. La ficha de 188 ha con datos dudosos queda oculta. | B01, B02, B56 | AC3 | No acreditar una migración productiva ni cargar interesados. |
| A03 · Cargar y revisar una oferta | Acotar | Cargar manualmente. El precio ambiguo no se publica. Distinguir precio total, por hectárea y a consultar. Al guardar sobre una versión antigua, informar el conflicto. | B05, B18, B20, B21, B28 | PR11, PR21, PR29 | Excluir extracción de avisos pegados y sugerencias automáticas. |
| A04 · Ubicar sin revelar el acceso | Pilotar | Editar polígono sin mover entrada. En zona aproximada comprobar que ficha, descarga y respuesta omiten coordenadas privadas. Sin entrada confirmada no se navega al acceso. | B08, B22, B23, B24, B25 | PR08, PR09, PR23, PR41 | No certificar superficies ni accesos por inferencia geométrica. |
| A05 · Preparar material autorizado | Acotar | Comprobar portada, orden, permiso vigente y revocación de fotos. Bloquear originales públicos y copias no autorizadas. Una revisión modificada obliga a revisar la respuesta. | B26, B27, B86, B88 | PR14, PR29, PR36, PR37, PR38, PR39, PR45 | No acreditar producción de piezas ni video. |
| A06 · Autorizar la publicación | Pilotar | R registra aprobación por revisión y agencia. Edición o rechazo conserva la publicación anterior. Retiro invalida difusión. Sin RN08 se bloquea exhibir, nunca ocultar. | B06, B28, B29, B32, B78, B82 | PR03, PR04, PR21, PR22, PR30, PR32, PR40 | D12 sólo para RN08. D17 no autoriza producción. |
| A07 · Encontrar desde el mapa o la lista | Acotar | Comprobar que un campo de 50 ha a USD 2.000/ha entra con USD 100.000 y se excluye con USD 5.000. Mapa y lista coinciden y la lista tolera pérdida del mapa. | B05, B20, B34, B35, B55, B90 | PR11, PR24, PR41, PR42 | No validar coincidencias ni avisos a contactos. |
| A08 · Abrir una ficha de marca | Acotar | Abrir ficha y QR sin autenticación en el entorno de ensayo. Mostrar referencia, estado y datos autorizados. La baja no redirige a otra oferta. Revisar el enlace después del retiro. | B32, B33, B36, B89 | PR04, PR08, PR14, PR40 | Sin consulta identificada ni captación de datos del comprador. |
| A09 · Preparar la respuesta en WhatsApp | Acotar | Preparar texto y enlace para copiar o cancelar. Reservar desde otro teléfono antes de copiar y exigir bloqueo. Rechazar pedido, destinatario y acción de apertura de canal. | B06, B07, B37, B38, B39 | PR10, AC2 | Sólo copia local, pendiente de confirmar en D05 y D10. No evaluar envío, recepción ni respuesta real. |
| A10 · Reservar, cerrar y volver a ofrecer | Pilotar | Reservas simultáneas producen un único resultado. Confirmar el cierre por USD 12.500,00, el permiso para consultar el importe y que una oferta de alquiler nueva conserva la venta anterior. | B03, B04, B30, B31 | PR05, PR06, PR07 | No aprobar por extensión un informe mensual de operaciones. |

## Exclusiones y controles que permanecen

| Criterio original R3 | Tratamiento | Resultado que verificar en B57 | Trabajo de apoyo | Pruebas relacionadas | Límite |
| --- | --- | --- | --- | --- | --- |
| A11 · Registrar un pedido y su responsable | Postergar | No admitir contactos, pedidos persistidos ni recontacto. Comprobar que las vías excluidas no reciban datos. | B17, B38 | AC1, AC2 | La denegación no acredita el CRM ni el seguimiento de interesados. |
| A12 · Explicar coincidencias y evitar repeticiones | Postergar | Conservar la comparación decimal para catálogo. Mantener RN31 y RN33 inactivas y sin generación de avisos. | B17, B20, B82 | PR11, PR24, PR30, AC1 | El cálculo del precio no aprueba coincidencias, deduplicación ni alertas comerciales. |
| A13 · Revisar la jornada | Postergar | Conservar la actividad y los cierres históricos, aun al volver a ofrecer. Probar que no se habilita el tablero comercial. | B17, B31, B87 | PR07, PR37, AC1 | La telemetría técnica no acredita el panel de gestión. |
| A14 · Controlar la planilla y los portales | Postergar | Ensayar una conciliación manual, documentar bajas por canal y probar la vuelta a la planilla. Una baja sin evidencia sigue pendiente. | B56, B60a, B60b | AC1, AC3 | La guía operativa no acredita importación, sincronización ni API de portales. |
| A15 · Probar un video con datos de la ficha | Opcional | Verificar que no se aceptan MP4 ni trabajos de video. | B17, B26 | AC1 | El ensayo de video sigue fuera del piloto y de su presupuesto. |

## Registro de la candidata

En la hoja Trabajo enlazar el acta de B09 con los resultados sobre el sistema de origen. Para la candidata repetir B01 a B08 y guardar la nueva versión en Críticos. En Pruebas registrar las 37 verificaciones con esa misma versión. B57 debe enlazar el acta con la matriz de criterios. Si la versión cambia, conservar las evidencias anteriores y repetir los controles sobre la candidata definitiva antes de emitir D17.

Fuente de los títulos y requisitos iniciales en Revision-R3/Backlog-MVP/Backlog-MVP-Coevo.md. Esta matriz propone su aplicación al ensayo de 14 sprints.
