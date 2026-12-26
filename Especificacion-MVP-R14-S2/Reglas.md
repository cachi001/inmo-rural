# Reglas de negocio · R14-S2

**Romero · Arquitectura R3 · Propuesta interna.** Las once decisiones siguen pendientes. Para iniciar se exige evidencia y doble conformidad D17.

[Índice](LEEME.md) · [Resolución de auditoría](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Supuestos](Supuestos.md)

S2 conserva las 50 reglas de referencia. El estado designa alcance. La única decisión de ZEN es RN08. El backend conserva autenticación y permisos locales, vigencia, cálculos, control de versiones, estados y escritura. La medición y la autorización del piloto son humanas.

[Reglas y procedencia](trazabilidad/Reglas-50.csv) · [Contrato RN08](Publicacion.md)

## RN01 · E04

**Acotada · Backend y operación**

R u O preparan texto y enlace vigentes. La medición del piloto concluye cuando E04_06 habilita ambos tras revalidar y son correctos. Incluir correcciones. No se exige copiar ni enviar.

Trabajo relacionado B18, B25, B33, B34, B35, B37, B38, B39, B56, B61, B63 · Decisiones D05, D10 · Hallazgos S10


## RN02 · E04, E06, E08

**Acotada · Medición externa**

Diez días hábiles y doce pares anónimos únicos, cuatro por tipo. Alternar el primer método. Preservar y sumar intentos, errores y minutos. Un cambio de consigna exige sustituir ambos métodos y dejar evidencia. Comparar medianas sobre los mismos pares.

Trabajo relacionado B39, B61, B63, B64 · Decisiones D06, D10 · Hallazgos S06, S08


## RN03 · E08, E09

**Manual · Romero y Coevo**

Definir custodios, titular, suplente, horario, escalamiento y plazos por canal. Contar una sola vez alta, cambios, asistencia y consulta por equipo. Registrar alta, abono y soporte por separado, sin inferir compromiso.

Trabajo relacionado B01, B13, B18, B25, B34, B35, B39, B60a, B92, B56, B60b, B61, B63, B64 · Decisiones D01, D03, D06, D07, D08, D10, D17 · Hallazgos S06


## RN04 · E01

**Vigente · Backend y operación**

Dos agencias de prueba con identificador y dirección únicos. Una misma referencia en A y B nunca comparte contexto ni permisos.

Trabajo relacionado B13, B14, B15, B16 · Decisiones D03 · Hallazgos —


## RN05 · E01, ET

**Vigente · Backend y operación**

La API verifica sesión, agencia y vínculo activo por acción. O prepara y reserva. R también gestiona vínculos, aprueba, oculta, libera, retira, cierra, reoferta y consulta importes privados. S sólo colabora donde fue asignado. Proteger al último R.

Trabajo relacionado B13, B15, B16, B17, B76, B30, B91 · Decisiones D03, D06, D05, D12 · Hallazgos S13, S16


## RN06 · E01, ET

**Vigente · Backend y operación**

Invitación aceptada genera vínculo pendiente. R usa activar para habilitar o reactivar y revocar para denegar o dar de baja. Revocada es terminal. Aplicar en la siguiente acción. Clerk verifica identidad. Excluir muestras de producción.

Trabajo relacionado B02, B13, B14, B15, B16, B17, B60a, B60b · Decisiones D02, D03, D06 · Hallazgos S16


## RN07 · E02

**Acotada · Backend y operación**

Alta manual con tipo y operación explícitos. El borrador admite incompletos. Excluir chats, texto de origen, sugerencias y valores comerciales implícitos.

Trabajo relacionado B18, B20, B28 · Decisiones D06, D04 · Hallazgos S12


## RN08 · E02, E03, E07, ET

**Acotada · API + RN08 + responsable**

ZEN devuelve todos los faltantes por tipo. Campo exige ofrecida confirmada, casa cubierta confirmada, lote fracción y ofrecida confirmadas. La foto no es entrada. Sólo R aprueba. El backend exige mínimos comunes, vigencia, derechos y permiso textual.

Trabajo relacionado B18, B20, B76, B77, B78, B28, B29, B81, B82, B59 · Decisiones D04, D12 · Hallazgos S03, S07, S12


## RN09 · E02

**Acotada · Backend y operación**

Conservar seis tipos en inventario. Sólo campo, casa y lote individual pueden difundirse. Loteo es agrupador sin stock. Departamento y local sólo en registro privado. Un tipo válido fuera del piloto no se evalúa en ZEN.

Trabajo relacionado B18, B25, B76, B77 · Decisiones D04, D10 · Hallazgos S12


## RN10 · E03, E04

**Vigente · Backend y operación**

Separar punto privado y zona pública independiente. Usar precisión aproximada salvo permiso expreso. Si se retira, R protege la ubicación de inmediato por E02_13. Un borrador no corta la publicación anterior.

Trabajo relacionado B08, B22, B35, B90, B94 · Decisiones D02, D04 · Hallazgos S04


## RN11 · E03

**Vigente · Backend y operación**

Mantener fuente y revisión del contorno. Si falla el proveedor, corregir manualmente. El dibujo privado no se difunde ni determina el área ofrecida.

Trabajo relacionado B22, B24 · Decisiones D02, D04 · Hallazgos —


## RN12 · E03, E04

**Vigente · Backend y operación**

Indicar llegada sólo con entrada confirmada, precisión exacta y autorización de R. El centro del polígono nunca es una entrada confirmada.

Trabajo relacionado B08, B23, B27, B35 · Decisiones D02, D04 · Hallazgos —


## RN13 · E02, E05

**Vigente · Backend y operación**

Una referencia por agencia y oferta. Proteger nombres reservados. Si dos revisiones compiten, recargar tras conflicto. Otro negocio crea otra referencia sin redirigir la anterior.

Trabajo relacionado B18, B21, B29, B89 · Decisiones D01, D04, D05 · Hallazgos —


## RN14 · E02, E04, E07

**Acotada · Backend y operación**

Máximo 30 fotos y 12 destacados por revisión. La carga requiere revisión de origen. Sólo derivados listos, autorizados y asociados a la revisión vigente. R puede revocar incluso en Pendiente. Texto autorizado admite cero imágenes.

Trabajo relacionado B12, B86, B88, B26, B27, B33, B89 · Decisiones D04, D12 · Hallazgos S01, S02, S14


## RN15 · E02, E04, E05, E07, E09

**Vigente · Backend y operación**

Sólo R aprueba con fecha, vigencia, autorización y versión. Editar no cambia la publicación. Aprobar no levanta ocultaciones. Ocultar, proteger ubicación o retirar no dependen de ZEN. Una barrera impide reexhibir la revisión afectada.

Trabajo relacionado B01, B06, B12, B16, B21, B77, B78, B28, B29, B32, B33, B89, B56 · Decisiones D01, D03, D04, D05, D07, D12 · Hallazgos S04, S07, S14, S18


## RN16 · E02, E04, E05, ET

**Vigente · Backend y operación**

Ofrecer sólo revisión aprobada, publicada y disponible. Reserva o cierre dejan estado mínimo sin acción de oferta. Ante duda o baja discordante frenar la oferta y conciliar.

Trabajo relacionado B01, B02, B06, B07, B32, B33, B34, B36, B89, B90, B91, B38, B39, B55 · Decisiones D01, D05, D07, D08, D10 · Hallazgos S18


## RN17 · E03, E04

**Vigente · Backend y operación**

Más de excluye igualdad. Desde y hasta incluyen. min_m2 o max_m2 requieren medida. minimo_exclusivo exige min_m2. Rechazar rango invertido. Misma clase y orden en mapa y lista. Filtrar antes de redondear.

Trabajo relacionado B20, B34, B35, B90 · Decisiones D04, D10 · Hallazgos S17


## RN18 · E04

**Postergada · Sin ejecución**

No ofrecer similares ni resultados por accesos residuales.

Trabajo relacionado — · Decisiones — · Hallazgos —


## RN19 · E02, E04

**Vigente · Backend y operación**

Precio informado con moneda y base o «a consultar» explícito. Pendiente impide publicación. Omitir financiación desconocida. Una ficha textual sin fotos requiere difusión autorizada por R.

Trabajo relacionado B05, B20, B77, B26, B28, B33 · Decisiones D04 · Hallazgos S07


## RN20 · E04

**Acotada · Backend y operación**

Mostrar sólo referencia y canal institucional de ensayo aprobado. No guardar consultas ni acreditar entregas.

Trabajo relacionado B14, B33, B37 · Decisiones D03, D06 · Hallazgos —


## RN21 · E04

**Vigente · Backend y operación**

El QR mantiene su referencia. Imprimir sólo datos públicos habilitados desde el navegador. Una retirada invalida nuevas impresiones y ofrece respuesta neutra en el enlace anterior, sin recuperar copias ya distribuidas.

Trabajo relacionado B36, B89 · Decisiones D05 · Hallazgos S14


## RN22 · E04

**Acotada · Backend y operación**

La vista previa exige texto y URL con operación, estado, precio y base o consulta expresa, zona permitida y referencia. Usar sólo un saludo genérico local, nunca transmitirlo. Una modificación pública exige nueva preparación.

Trabajo relacionado B06, B07, B33, B37, B38 · Decisiones D05, D10 · Hallazgos S10, S11


## RN23 · E04, E05, E06, ET

**Acotada · Backend y operación**

Ficha, mapa, QR, preparación y descarga requieren elegibilidad. En recuperación y antes de habilitar, releer en el primario versión, permisos y disponibilidad. Ante cambio caducar y omitir texto y URL. Ante incertidumbre, bloquear salida.

Trabajo relacionado B06, B07, B89, B38, B39, B81 · Decisiones D04, D05, D08, D10 · Hallazgos S10


## RN24 · E04, E06, E09

**Acotada · Backend y operación**

E04_06 recibe únicamente accion copiar o cancelar. Rechazar saludo, destinatario, pedido, teléfono y apertura de canal. Habilitar no acredita envío, lectura o recepción. Cancelar no devuelve texto ni enlace.

Trabajo relacionado B37, B38 · Decisiones D06, D05, D10, D17 · Hallazgos S11


## RN25 · E05

**Vigente · Backend y operación**

Sólo reservar publicada y disponible, por R u O. No vence automáticamente. Sólo R libera con motivo o cierra. Permitir cierre directo respaldado sólo en publicada disponible. Una reserva en publicada u oculta se consume al cerrar o se libera antes de retirar. Retirada terminal.

Trabajo relacionado B04, B07, B16, B30, B31, B32 · Decisiones D01, D03, D05 · Hallazgos S18


## RN26 · E05, E08

**Vigente · Backend y operación**

Sólo R registra cierre compatible con fecha efectiva no futura. Sólo en venta, importe privado opcional positivo inferior a USD 1.000 millones. Completar o corregir añade versión con motivo. Mantener antecedentes y reofertar con otra referencia, sin heredar reserva.

Trabajo relacionado B03, B04, B16, B31 · Decisiones D01, D03, D05 · Hallazgos S15


## RN27 · E02, E05

**Vigente · Backend y operación**

Leer formato argentino y mostrar antes de confirmar. USD 12.500,00 se normaliza a 12500.00. Ante convención dudosa pedir cotejo, nunca inferir ni transformar faltantes en cero.

Trabajo relacionado B03, B20, B31 · Decisiones D01, D04 · Hallazgos S15


## RN28 · E06

**Postergada · Sin ejecución**

Sólo casos reconstruidos sin identificadores de compradores, ni combinaciones que los revelen. Definir custodio, acceso por función y retiro comprobado de cada conjunto. CRM requiere D06 completa y B44.

Trabajo relacionado B13, B17 · Decisiones D06, D17 · Hallazgos S11


## RN29 · E06

**Postergada · Sin ejecución**

Sin pedidos persistidos. La búsqueda del catálogo no crea un perfil. Mantener únicamente el código y la consigna de ensayo en el registro externo.

Trabajo relacionado — · Decisiones D06, D10 · Hallazgos —


## RN30 · E02, E03, E04, E06, E09

**Acotada · Cálculo del backend**

El backend conserva precisión decimal. Una hectárea equivale a 10.000 m². Usar superficie ofrecida confirmada y mantener cubierta y terreno separados. No habilitar pedidos.

Trabajo relacionado B05, B20, B34, B93 · Decisiones D04 · Hallazgos S17


## RN31 · E06, ET

**Postergada · ZEN inactivo**

Modelo inactivo en API y trabajador. No hay cruce de interesados ni explicación de coincidencias. B79 sigue diferida.

Trabajo relacionado B17 · Decisiones D06, D12 · Hallazgos —


## RN32 · E02, E04, E06

**Acotada · Cálculo del backend**

Total rural exacto = importe por ha × ofrecida_m2 / 10.000. Exigir moneda con max_total o max_ha. Sin conversión. Ambos topes se aplican juntos. Excluir bases incompatibles y consulta expresa del filtro monetario. Para mostrar, redondear a centavos con mitad hacia arriba. Omitir total subcentavo.

Trabajo relacionado B05, B20, B34, B90 · Decisiones D01, D04 · Hallazgos S17


## RN33 · E06, ET

**Postergada · ZEN inactivo**

Modelo inactivo. Sin novedades, avisos ni marcas por rebaja o reingreso. B80 sigue diferida.

Trabajo relacionado B17 · Decisiones D06, D12 · Hallazgos —


## RN34 · E04, E07

**Acotada · Backend y operación**

Una autorización de foto no habilita el original. Revisar la preparación ante cambio de permiso, precio o estado. Preservar la salida textual autorizada sin video.

Trabajo relacionado B88, B26 · Decisiones D04, D05 · Hallazgos —


## RN35 · E07

**Opcional · Sin ejecución**

Plantilla opcional aplazada. Sin generación ni publicación.

Trabajo relacionado — · Decisiones — · Hallazgos —


## RN36 · E07

**Opcional · Sin ejecución**

Sin exportación o guardado de un video. El estado de la copia fotográfica se controla por separado.

Trabajo relacionado — · Decisiones — · Hallazgos —


## RN37 · E02, E03

**Acotada · Backend y operación**

Identidad, oferta, referencia y disponibilidad independientes por lote. Reservar el lote 7 no reserva el 8. No inferir stock del plano.

Trabajo relacionado B02, B25 · Decisiones D04, D05 · Hallazgos —


## RN38 · E03, E07

**Acotada · Backend y operación**

Mover contorno no mueve entrada. Un nuevo acceso invalida la confirmación previa. Ante riesgo, ocultar y registrar proteger_ubicacion incluso con ZEN caído. Reabrir sólo con sucesora aproximada aprobada. Una nueva precisión exacta requiere permiso posterior.

Trabajo relacionado B08, B12, B22, B23, B27, B29, B32, B33 · Decisiones D02, D04 · Hallazgos S04


## RN39 · E02, E03

**Vigente · Backend y operación**

Antes de publicar el lote confirmar la fracción, su superficie ofrecida y, si hay imagen, permiso de uso. La parcela sugerida permanece tentativa hasta su revisión.

Trabajo relacionado B08, B24, B25, B77 · Decisiones D04, D12 · Hallazgos S03


## RN40 · E05, E08

**Acotada · Backend y operación**

Conservar tipo, fecha y cierre en E05. Un monto no informado queda pendiente. Una reoferta no sobrescribe la venta ni genera un informe mensual.

Trabajo relacionado B03, B31 · Decisiones D01, D05 · Hallazgos S15


## RN41 · E08

**Postergada · Sin ejecución**

La muestra sólo compara métodos de respuesta. No acredita demanda del mercado ni conversión, ni habilita un tablero comercial.

Trabajo relacionado B64 · Decisiones D10 · Hallazgos —


## RN42 · E05, E08, ET

**Acotada · Persistencia interna**

Registrar la actividad de negocio junto al comando, fecha, actor y recurso cuando corresponda. Las comparaciones en sombra no producen actividad comercial. Un clic no constituye un negocio.

Trabajo relacionado B87, B29, B30, B31, B82 · Decisiones D03, D12 · Hallazgos —


## RN43 · E09

**Manual · Romero y Coevo**

Registrar por referencia y canal titular, suplente, plazo, momento y constancia. La baja local no acredita la externa. Sin responsable se bloquea el canal y sin comprobante se mantiene pendiente.

Trabajo relacionado B32, B60a, B93, B60b, B64 · Decisiones D07, D08 · Hallazgos —


## RN44 · E06, E09

**Postergada · Sin ejecución**

El formulario público y la captura de pedidos siguen deshabilitados. La simulación se limita a consultas reconstruidas y no recibe mensajes reales.

Trabajo relacionado — · Decisiones D06, D17 · Hallazgos —


## RN45 · E06, E09

**Manual · Romero y Coevo**

Conciliar once referencias, fuente, fecha, estado, importes, fotos y derechos. Mantener oculta la de 188 ha mientras haya dudas. Probar retorno a planilla en dos canales sin reactivar bajas ni importar personas.

Trabajo relacionado B01, B02, B60a, B93, B56, B60b, B64 · Decisiones D01, D02, D06, D07, D08, D17 · Hallazgos —


## RN46 · E01, ET

**Acotada · Backend y operación**

NGINX, web, API y trabajador separados en Docker, PostgreSQL con PostGIS privado. RN08 local con lote compatible por agencia y réplica. Sin acceso del navegador al motor ni a SQL.

Trabajo relacionado B10, B12, B11, B83, B84, B85, B75, B91, B55, B92, B93 · Decisiones D02, D12 · Hallazgos S09


## RN47 · E01, E02, E08, ET

**Vigente · Backend y operación**

Detener ante cruce de agencias, dato privado, precio incorrecto u oferta retirada difundida. Conservar incidente. Exigir candidata y evidencia de ocho críticos, 43 pruebas y 18 evaluaciones. Sin B94 conciliado o con discrepancias no avanzar.

Trabajo relacionado B09, B11, B83, B84, B85, B17, B75, B76, B78, B87, B91, B82, B48, B55, B92, B94, B57, B59, B61, B63, B64 · Decisiones D02, D06, D08, D10, D12, D17 · Hallazgos S05, S13, S19, S20


## RN48 · E02, E05, E09, ET

**Acotada · Backend y operación**

Conciliar con ET_01 antes de reintentar con igual clave e intención. Restaurar SQL, archivos, permisos, trabajos y RN08 en conjunto. Contrastar pérdida, paso a manual y tiempo de recuperación contra metas acordadas.

Trabajo relacionado B12, B83, B84, B76, B78, B87, B88, B81, B48, B54, B55, B92, B93, B94, B57, B59 · Decisiones D02, D08, D12 · Hallazgos S05, S09


## RN49 · E04, E07, ET

**Vigente · Backend y operación**

Original privado. Identidad inmutable por agencia, revisión de origen y archivo. Una revocación corta toda descarga nueva del archivo, incluso tras recuperación. Para reautorizar, cargar otro archivo. No se recuperan copias previas.

Trabajo relacionado B86, B88, B26, B27, B89, B81, B54, B93, B94, B57, B59 · Decisiones D02, D04, D08 · Hallazgos S01, S02


## RN50 · ET

**Postergada · Sin ejecución**

B57 exige B94 y B60b. B59 acepta la candidata con D08 y D12. D10 se acuerda antes de la doble conformidad D17. B61 verifica versión, fechas, alcance, firmas y soporte antes de B63. Cambiar candidata obliga a revalidar. Producción exige otra etapa y D18.

Trabajo relacionado B59, B61 · Decisiones D17 · Hallazgos S05, S08, S20
