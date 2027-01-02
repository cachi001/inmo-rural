# Guía de canales y vuelta a la planilla

> **Revisión del 02/01/2027.** Los efectos de una baja fuera de InmoRural siguen requiriendo confirmación humana. Antes de reabrir, conciliá los registros manuales y conservá el identificador de la gestión. [Guía de incidentes](../actualizacion/soporte.md).

Una consulta en la [maqueta de respuestas](https://cortezalberto.github.io/inmorural-maquetas/#respuestas) es simulada. No la registres como aviso publicado ni como constancia de entrega.

Para el encargado y para quienes están a cargo de un canal. Un canal es un sitio donde también se anuncia, como un portal o una red social. InmoRural no se conecta con ellos: cada aviso se baja a mano.

> Sigue lo acordado en [D07](../../knowledge-base/09_decisiones_y_supuestos.md#d07-canales-y-responsables).

## Planillas listas para usar

Las dos planillas originales contienen filas de ejemplo con fechas ficticias. Para iniciar un ensayo usá una copia de la [planilla de control vacía](planilla-de-control-en-blanco.csv) y el [registro manual vacío](registro-manual-en-blanco.csv). Asigná un registro por inmobiliaria y anotá quién hizo cada cambio y quién comprobó el resultado.

## Lo que se usa

| Qué | Dónde |
|---|---|
| Bajas pendientes, responsables y constancias | InmoRural, pantalla «Canales» |
| Copia para trabajar sin el sistema | [planilla-de-control.csv](planilla-de-control.csv) |
| Lo que se hizo mientras el sistema no andaba | [registro-manual.csv](registro-manual.csv) |

Las dos planillas se abren con Excel o con Hojas de cálculo. Las guarda el encargado en una carpeta compartida a la que también llega el suplente y que no depende del servidor de InmoRural. No lleves ahí nombres, teléfonos ni datos de clientes.

## Preparar un canal

1. El encargado entra a «Canales» y toca «Agregar canal».
2. Carga el nombre, el titular, el suplente y el plazo. Son 24 horas corridas, salvo que el encargado ponga otro.
3. Revisa a mano los avisos viejos de ese sitio: el sistema solo controla lo que deja de ofrecerse desde ese momento.
4. Copia el canal en la planilla de control.

Si el titular o el suplente deja el equipo, el canal se bloquea. No anuncies nada nuevo ahí hasta asignar a otra persona.

## Cambiar un canal por otro

Hay dos lugares y un canal no se borra: para usar otro sitio se le cambia el nombre.

1. Bajá todos los avisos del sitio anterior, también los de propiedades que se siguen ofreciendo: el sistema solo controla las que dejaron de ofrecerse.
2. Confirmá las bajas pendientes. Mientras quede alguna, el nombre no se puede cambiar.
3. Cambiá el nombre. Las constancias anteriores conservan el del sitio donde se comprobaron.

## Alta de un aviso

1. La propiedad tiene que estar publicada y disponible en InmoRural.
2. Copiá los datos de su ficha, no de un mensaje ni de la memoria.
3. Anotá el aviso en la planilla de control, con su canal.

## Cambio de precio o de datos

1. Primero se cambia y se aprueba en InmoRural.
2. Después se corrige en cada canal donde esté.
3. Anotá la fecha en la columna «Corregido el» de la planilla, en la fila de cada canal.
4. Si no lo podés corregir enseguida, bajá el aviso.

Para aprobar el cambio, el sistema pide volver a confirmar el permiso del propietario.

El sistema no controla los cambios: solo las bajas.

## Baja de un aviso

Hace falta cuando la propiedad se reserva, se vende, se alquila, se oculta o se retira.

1. Abrí «Canales». Primero está lo que vence antes.
2. Bajá el aviso en el sitio.
3. Comprobalo: volvé a abrir el enlace, sin tu usuario si se puede.
4. Tocá «Confirmar baja» y escribí qué viste.
5. Repetilo en cada canal. Confirmar uno no confirma el otro.

| Si pasa esto | Hacé esto |
|---|---|
| Nunca estuvo en ese canal | Elegí «No estaba publicada» y escribí cómo lo comprobaste |
| No se puede bajar todavía | No la confirmes: tiene que seguir pendiente |
| Se venció | Se ocupa quien pueda primero, el titular o el suplente. Avisá al encargado |
| El titular no está | La baja la hace y la confirma el suplente |
| El canal está bloqueado | El encargado asigna a otra persona |
| Se cayó la reserva | La propiedad vuelve a ofrecerse. Si después se reserva de nuevo, pide otra baja |

**Si no responde ninguno de los dos:** avisá al encargado. El sistema no manda avisos: las vencidas solo se ven en «Canales», así que hay que mirarla. El plazo corre también de noche y los feriados. **Horario de atención:** de lunes a viernes, de 9 a 18, salvo que la inmobiliaria fije otro.

## Si el sistema no anda

Tampoco anda el sitio público: quien lo abre ve un error.

Pasá a la planilla antes de los [30 minutos](../../knowledge-base/13_infraestructura_y_operacion.md#límites-de-recuperación).

1. Anotá la hora en el registro manual.
2. Dejá de ofrecer todo lo que no puedas confirmar. Ante la duda, no se ofrece.
3. No publiques avisos nuevos.
4. Anotá cada alta, cambio y baja en el registro manual, con quién y cuándo. En «Detalle», lo que el sistema va a pedir al cargarlo:

   | Si es | Anotá |
   |---|---|
   | Venta o alquiler | La fecha y si hay respaldo fuera del sistema |
   | Ocultar o retirar | El motivo |
   | Cambio de precio | El precio nuevo y la constancia del permiso del propietario |
5. Seguí bajando avisos y anotá la constancia en la planilla de control.

## Volver al sistema

1. Esperá la confirmación del administrador de la plataforma de que el sistema está recuperado.
2. **Cargá primero las bajas:** reservas, ventas, alquileres y retiros del registro manual.
3. Confirmá en «Canales» las bajas que hiciste, con la constancia que anotaste. El plazo que muestra el sistema corre desde que cargaste la baja, no desde que ocurrió: la hora real es la del registro manual. Si falta bajar algún aviso, contá el plazo desde esa hora y hacelo primero.
4. Después cargá los cambios y, al final, las altas.
5. Compará la planilla con el sistema, propiedad por propiedad. Si algo no coincide, no se ofrece hasta aclararlo.
6. Volvé a trabajar normalmente cuando coincida todo. Anotá la hora y quién lo comprobó.

Nada dado de baja vuelve a ofrecerse por volver de la planilla.
