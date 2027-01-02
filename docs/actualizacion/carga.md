# Cómo cargar y revisar una propiedad

Guía del 2 de enero de 2027 para la [versión en revisión del PR 69](https://github.com/cachi001/inmo-rural/tree/4121e4c1e92efaccc815347e7309e1be7e5fd580/apps/web). Los botones pueden ser distintos en la versión integrada. Antes de empezar, verificá la inmobiliaria y tu perfil. Para practicar, usá una agencia de ensayo, imágenes ficticias y una referencia libre.

Para ensayar sin cuenta, empezá por la [maqueta de carga](https://cortezalberto.github.io/inmorural-maquetas/#carga). Usá la referencia CA-014 y elegí «Ver pantallas» para cambiar de escenario. Si se interrumpe la subida, compará los [estados de recepción](https://cortezalberto.github.io/inmorural-maquetas/#fotos). El ejercicio no guarda una propiedad real.

## 1. Guardá un borrador identificable

En la cartera, iniciá una propiedad. Si ya la habías creado, buscala por referencia entre los borradores. Revisá el nombre, la zona y la última modificación antes de abrirla. Si la referencia ya existe, verificá si corresponde a la misma ficha.

| Etiqueta | Qué hacer |
|---|---|
| Obligatorio para guardar | Completá **Referencia**, tipo y operación. En un lote, elegí **Lote suelto** o **Parte de un loteo**. Si pertenece a uno, indicá loteo y número. Para crear el loteo agregá el nombre. |
| Fijo | Confirmá antes de guardar. Referencia, tipo y operación quedan fijos, al igual que la pertenencia y el número del lote cuando correspondan. |
| Obligatorio para enviar | Podés dejarlo para después. Para enviar, completá nombre, paraje o zona, superficie y precio según el tipo. Resolvé también las observaciones de Revisión. |
| Opcional | Dejalo vacío si no lo sabés. Evitá completar con ceros o datos inventados. |

**Ejercicio.** Usá la referencia **CA-014**, tipo **Campo**, operación **Venta**. La referencia admite hasta 40 caracteres con letras, números o guiones. Pulsá **Crear borrador y seguir**. Anotá la referencia para volver desde la cartera. En un borrador existente usá **Guardar y continuar** o **Guardar y salir**. Esperá la confirmación antes de cerrar.

## 2. Completá datos y ubicación

- Escribí **Campo Los Aromos** y una zona de ensayo. Para campo usá hectáreas ofrecidas. Para lote usá metros cuadrados ofrecidos. Para casa indicá los metros cuadrados cubiertos y, si la conocés, la superficie del terreno. Los tipos que aparecen en **Otros tipos · Solo borrador** no se envían a publicación en este recorrido.
- Elegí **Pendiente** para retomar el precio más tarde. **A consultar** es una decisión de presentación al público. Con **Informado**, elegí moneda e importe y comprobá la unidad. Para el ejemplo, 36,1 ha a USD 2.500 por ha dan **USD 90.250** en total. Si el sistema avisa que el total es menor que un centavo, revisá unidad y decimales antes de continuar.
- En **Ubicación**, comprobá el mapa y la zona que verá el público. Separá el punto interno de la información que se puede difundir. Mostrá la ubicación exacta y el acceso solo con la autorización correspondiente. Revisá la vista previa. Si cambia la superficie de una fracción, volvé a confirmarla.

## 3. Subí las fotos y comprobá cada archivo

Elegí o arrastrá fotos JPG o PNG. El límite es de 10 MB por foto y 30 fotos por versión de la ficha. Probá con dos imágenes distintas. Si falla una, seguí con las demás y revisá el mensaje de esa fila.

| Lo que ves | Qué significa y cómo seguir |
|---|---|
| Comprobando recepción | Esperá mientras se consulta si llegó el archivo. Evitá subirlo de nuevo. |
| Recepción sin confirmar | Recuperá la conexión. Usá **Reintentar** sobre esa fila para comprobar la subida. Verificá el resultado antes de repetir. |
| Archivo rechazado | Corregí el formato o tamaño, descartá la fila fallida con **Descartar** y elegí la versión correcta. |
| Recibida, pendiente de autorización | La agencia ya recibió la imagen. El encargado debe comprobar la constancia de esa foto. |
| Autorizada y disponible | Elegí **Agregar a la ficha**. Ordená la selección, elegí **Hacer portada** y usá **Guardar fotos**. |

**Para el encargado.** En cada foto, usá **Autorizar**, comprobá la **Constancia del permiso del propietario** y elegí **Confirmar autorización** solo cuando corresponda. La autorización de una foto no cubre las otras.

**Para quien la subió.** Al actualizarse las autorizaciones o volver a abrir la ficha debe conservarse el nombre de los archivos nuevos para la misma membresía. Una imagen antigua puede carecer de nombre registrado. Comprobá la miniatura antes de asociarla.

**Quitar de la ficha** cambia la selección. Revocar el permiso de una foto afecta su uso en otras fichas. Si el propietario lo retira, avisá al encargado y verificá también los canales externos. Consultá el [procedimiento de canales](../operacion/canales.md).

Elegí **Guardar y revisar** si hay cambios o fotos seleccionadas. **Revisar sin fotos** permite avanzar aunque haya fotos recibidas sin asociar. **Seguir sin fotos** aparece cuando no hay fotos que incluir. En ambos casos comprobá el resumen antes de enviar.

## 4. Resolvé los pendientes y enviá la versión correcta

1. En **Revisión**, leé **Para poder enviar**. Volvé al paso indicado si falta algo. Después de corregir usá **Guardar y volver a revisión**. Confirmá nombre, precio, superficies, zona pública y portada.
2. Como vendedor, usá **Pedir permiso** si falta el permiso de difusión. **Esperando al encargado** indica que el pedido ya existe para esa versión. No hace falta repetirlo.
3. Como encargado, abrí **Por aprobar**, identificá la referencia y elegí **Registrar permiso**. Verificá la vigencia y la constancia del propietario antes de confirmar.
4. Volvé a la ficha del vendedor. Con la pantalla visible y conexión, se consultan los pendientes cada seis segundos y al volver a la pestaña. Si el permiso no aparece, verificá la referencia y la versión con el encargado. Un cambio en la selección de fotos puede exigir un nuevo permiso.
5. Cuando esté habilitado, elegí **Enviar a revisión** y comprobá **Enviada a revisión**. El colaborador prepara borradores. El envío y la respuesta a consultas requieren otro perfil.
6. El encargado revisa la versión y puede devolverla para corregir o usar **Aprobar y publicar** cuando corresponda. Si está reservada u oculta, **Aprobar cambios** respeta ese estado. Verificá la vista pública solo si debe estar visible.

```mermaid
flowchart TD
  B["Borrador guardado"] --> U["Datos y ubicación"]
  U --> F{"¿Incluir fotos?"}
  F -->|Sí| R["Comprobar recepción por archivo"]
  R --> A["Encargado autoriza cada foto"]
  A --> S["Elegir portada y guardar selección"]
  S --> V["Revisar ficha y pendientes"]
  F -->|No| V
  V --> P{"¿Permiso de difusión vigente para la versión?"}
  P -->|No| E["Pedir y registrar permiso"]
  E --> V
  P -->|Sí, sin pendientes| D["Enviar a revisión"]
  D --> C{"Decisión del encargado"}
  C -->|Corregir| B
  C -->|Aprobar| O["Verificar visibilidad y disponibilidad"]
```

## 5. Respondé una consulta sin compartir datos viejos

En **Responder consultas**, comprobá la referencia, la disponibilidad y el importe. Mantené la misma selección hasta que termine la copia. Si la oferta se reservó o cambió el precio, descartá el mensaje anterior y prepará uno nuevo. Si el sistema no logra confirmar la vigencia, detené el envío. Para una baja, verificá también el enlace, el QR y cada portal en el que se difundió.

[Soporte ante problemas](soporte.md) · [Cómo registrar el ensayo](usabilidad.md) · [Índice](../README.md)
