# Reglas de negocio y aplicación · R14-S6

**Romero · Arquitectura R3 · Propuesta para validar.** Las once decisiones permanecen pendientes. Este documento no autoriza el piloto.

[Índice](LEEME.md) · [Resolución](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Verificación](Verificacion.md)

Las 50 reglas mantienen sus identificadores. Vigente, Acotada y Manual corresponden a controles del piloto. Los límites de funciones postergadas también se verifican. Sólo RN08 se ejecuta en ZEN. El backend verifica permisos, forma, vigencia, cálculos, versión y persistencia. [Reglas y antecedentes](trazabilidad/Reglas-50.csv) · [Relaciones por tarea](trazabilidad/Reglas-tareas.csv).

## RN01 · E04

**Acotada · Backend y operación**

R u O preparan texto y enlace vigentes. La medición del piloto concluye cuando E04_06 habilita ambos tras revalidar y son correctos. Incluir correcciones. No se exige copiar ni enviar.

Comprobar en B37, B38, B39, B63 · Contexto adicional B18, B25, B33, B34, B35, B56, B61

Decisiones D05, D10 · Revisiones S10, N03, N06, F08

## RN02 · E04, E06, E08, E09, ET

**Acotada · Medición externa**

Diez días hábiles y doce pares anónimos únicos, cuatro por tipo. Alternar el primer método. Preservar y sumar intentos, errores y minutos. Un cambio de consigna exige sustituir ambos métodos y dejar evidencia. Comparar medianas sobre los mismos pares. Conciliar diez jornadas hábiles completas o más con fechas, evidencia, inicio, fin y segundos. Normalizar referencias antes de verificar unicidad. Por código, cada ronda inicia al terminar la previa o después, aun con otros casos intercalados. Una inversión o solape invalida la medición hasta conciliarla. Comparar claves normalizadas por clase en Casos y Jornadas. Rechazar claves vacías o repetidas. Exigir evidencia en ambos intentos y motivos significativos en ambas filas de cada repetición. En pares y jornadas usar folios S6. En K y S exigir al menos una letra del alfabeto de control o una cifra.

Comprobar en B39, B57, B61, B63, B64 · Contexto adicional —

Decisiones D06, D10 · Revisiones S06, S08, N06, N11, H01

## RN03 · E08, E09

**Manual · Romero y Coevo**

Definir custodios, titular, suplente, horario, escalamiento y plazos por canal. Contar una sola vez alta, cambios, asistencia y consulta por equipo. Registrar alta, abono y soporte por separado, sin inferir compromiso.

Comprobar en B60a, B92, B60b, B61, B63, B64 · Contexto adicional B01, B13, B18, B25, B34, B35, B39, B56

Decisiones D01, D03, D06, D07, D08, D10, D17 · Revisiones S06, N06

## RN04 · E01

**Vigente · Backend y operación**

Dos agencias de prueba con identificador y dirección únicos. Una misma referencia en A y B nunca comparte contexto ni permisos.

Comprobar en B13, B14 · Contexto adicional B15, B16

Decisiones D03 · Revisiones —

## RN05 · E01, ET, E03

**Vigente · Backend y operación**

En acciones comerciales privadas la API exige sesión, agencia activa y vínculo local vigente. O prepara y reserva. R también gestiona vínculos, aprueba, oculta, libera, retira, cierra, reoferta y consulta importes privados. S sólo colabora donde fue asignado. Proteger al último R. P puede consultar estado mínimo, conciliar su acción administrativa y reactivar suspendidas tras verificar al responsable. No accede a cartera. En E01_04 sólo una agencia activa admite vista amplia para miembros habilitados. AC9 obtiene persona_id de E01_01 y verifica el autor en sesión. En agencia suspendida sólo cabe para R activo la excepción interna OP_P_BAJA, sin lectura comercial. P exige avisos conciliados.

Comprobar en B11, B13, B14, B15, B16, B17, B18, B76, B30, B32, B91, B33 · Contexto adicional —

Decisiones D03, D06, D05, D12 · Revisiones S13, S16, N10, H03, A05, A09, F02

## RN06 · E01, ET

**Vigente · Backend y operación**

Invitación aceptada genera vínculo pendiente. R usa activar para habilitar o reactivar y revocar para denegar o dar de baja. Revocada es terminal. Aplicar en la siguiente acción. Clerk verifica identidad. Excluir muestras de producción. Cambiar perfil conserva Activa. Exigir perfil, motivo y versión sin eliminar al último R. Motivos y referencias de evidencia requieren contenido significativo. Rechazar sólo blancos con 400 antes de escribir.

Comprobar en B02, B13, B15, B16, B17 · Contexto adicional B14, B60a, B60b

Decisiones D02, D03, D06 · Revisiones S16, N10, H04

## RN07 · E02

**Acotada · Backend y operación**

Alta manual con tipo y operación explícitos. El borrador admite incompletos. Excluir chats, texto de origen, sugerencias y valores comerciales implícitos.

Comprobar en B18 · Contexto adicional B20, B28

Decisiones D06, D04 · Revisiones S12

## RN08 · E02, E03, E07, ET, E09

**Acotada · API + RN08 + responsable**

ZEN devuelve todos los faltantes por tipo. Campo exige ofrecida confirmada, casa cubierta confirmada, lote fracción y ofrecida confirmadas. La foto no es entrada. Sólo R aprueba. El backend exige mínimos comunes, vigencia, derechos y permiso textual. Las restricciones de base monetaria las aplica la API fuera del motor. En B57 validar el JSON y cotejar literalmente resultado, versión y lote. Un error de transcripción bloquea. Una diferencia comprobada detiene.

Comprobar en B18, B76, B77, B78, B28, B29, B81, B82, B59, B57, B61 · Contexto adicional B20

Decisiones D04, D12 · Revisiones S03, S07, S12, N02, N05, H06, A02, F01

## RN09 · E02

**Acotada · Backend y operación**

Conservar seis tipos en inventario. Sólo campo, casa y lote individual pueden difundirse. Loteo es agrupador sin stock. Departamento y local sólo en registro privado. Un tipo válido fuera del piloto no se evalúa en ZEN.

Comprobar en B18, B25, B76, B77 · Contexto adicional —

Decisiones D04, D10 · Revisiones S12

## RN10 · E03, E04, E02, E01

**Vigente · Backend y operación**

Separar punto privado y zona pública independiente. Usar precisión aproximada salvo permiso expreso. Si se retira, R protege la ubicación de inmediato por E02_13. Un borrador no corta la publicación anterior. Antes de aceptar exacta cotejar en primario permiso_precision de agencia, revisión y entrada. Sin respaldo vigente, denegar. Revocación o vencimiento impiden difundir la ubicación. Integrar OP-P baja en B32 y recuperar su barrera en B94. Una sucesora enviada no suspende la protección. En suspensión conservar el bloqueo hasta conciliar los avisos de baja pendientes por OP_P_BAJA.

Comprobar en B08, B12, B22, B23, B29, B32, B33, B35, B89, B90, B38, B94, B16 · Contexto adicional —

Decisiones D02, D04 · Revisiones S04, N08, H02, A03, A06, A07, F02

## RN11 · E03

**Vigente · Backend y operación**

Mantener fuente y revisión del contorno. Si falla el proveedor, corregir manualmente. El dibujo privado no se difunde ni determina el área ofrecida.

Comprobar en B22, B24 · Contexto adicional —

Decisiones D02, D04 · Revisiones —

## RN12 · E03, E04

**Vigente · Backend y operación**

Indicar llegada sólo con entrada confirmada, precisión exacta y autorización de R. El centro del polígono nunca es una entrada confirmada. Una exacta confirmada sin permitir_llegada puede guardarse con permiso de precisión. No proyectar navegación. El permiso de precisión se acredita antes del PUT. Confirmar entrada, autorizar llegada y permitir difusión son decisiones separadas.

Comprobar en B08, B22, B23, B27, B29, B35 · Contexto adicional —

Decisiones D02, D04 · Revisiones N08, H02

## RN13 · E02, E05, ET

**Vigente · Backend y operación**

Una referencia por agencia y oferta. Proteger nombres reservados. Si dos revisiones compiten, recargar tras conflicto. Otro negocio crea otra referencia sin redirigir la anterior. Sólo R puede reemplazar el borrador actual, aun incompleto. Cerrar como reemplazada y abrir una única sucesora sin alterar la publicación vigente ni la referencia. Devolver ReciboRelevo histórico y estable en la sustitución. Consultar la versión vigente aparte. Motivo significativo obligatorio.

Comprobar en B12, B18, B21, B29, B89, B11, B32, B57 · Contexto adicional —

Decisiones D01, D04, D05 · Revisiones N04, A02, F04, F07

## RN14 · E02, E04, E07

**Acotada · Backend y operación**

Máximo 30 fotos y 12 destacados por revisión. La carga requiere revisión de origen. Sólo derivados listos, autorizados y asociados a la revisión vigente. R puede revocar incluso en Pendiente. Texto autorizado admite cero imágenes. Toda evidencia de autorización o revocación exige contenido tras recortar blancos.

Comprobar en B12, B86, B88, B26, B27, B28, B33, B89 · Contexto adicional —

Decisiones D04, D12 · Revisiones S01, S02, S14, N07, H04

## RN15 · E02, E04, E05, E07, E09, E01

**Vigente · Backend y operación**

Sólo R aprueba con fecha, vigencia, autorización y versión. Editar no cambia la publicación. Aprobar no levanta ocultaciones. Ocultar, proteger ubicación o retirar no dependen de ZEN. Una barrera impide reexhibir la revisión afectada. Desde Borrador disponible, retirar equivale a descartar por R. Sin revisión no hay evento editorial ficticio. Exigir motivo no vacío tras normalización al retirar. Controlar la vigencia del permiso exacto antes de aprobar y mostrar. La presencia de una sucesora en decisión jamás impide proteger la vigente. La barrera se mantiene hasta nueva aprobación aproximada y orden expresa. En suspensión no reactivar con bajas pendientes. Con barrera, aprobar la exacta enviada da 422. Motivo sin letra ni cifra admitidas da 400.

Comprobar en B01, B06, B12, B16, B21, B78, B28, B29, B32, B33, B89, B56, B11, B34 · Contexto adicional B77

Decisiones D01, D03, D04, D05, D07, D12 · Revisiones S04, S07, S14, S18, N02, N04, H04, H06, A03, F05, F07

## RN16 · E02, E04, E05, ET

**Vigente · Backend y operación**

Ofrecer sólo revisión aprobada, publicada y disponible. Reserva o cierre dejan estado mínimo sin acción de oferta. Ante duda o baja discordante frenar la oferta y conciliar.

Comprobar en B01, B06, B07, B30, B31, B32, B33, B36, B89, B38, B55 · Contexto adicional B02, B34, B90, B91, B39

Decisiones D01, D05, D07, D08, D10 · Revisiones S18, N09

## RN17 · E03, E04

**Vigente · Backend y operación**

Más de excluye igualdad. Desde y hasta incluyen. min_m2 o max_m2 requieren medida. minimo_exclusivo exige min_m2. Rechazar rango invertido. Misma clase y orden en mapa y lista. Filtrar antes de redondear.

Comprobar en B20, B34, B35, B90 · Contexto adicional —

Decisiones D04, D10 · Revisiones S17

## RN18 · E04

**Postergada · Sin ejecución**

No ofrecer similares ni resultados por accesos residuales.

Sin tareas de comprobación asignadas

Decisiones — · Revisiones —

## RN19 · E02, E04

**Vigente · Backend y operación**

Precio informado con moneda y base o «a consultar» explícito. Pendiente impide publicación. Omitir financiación desconocida. Una ficha textual sin fotos requiere difusión autorizada por R. Bajo el supuesto D04, rechazar difusión de casa por ha incluso con superficie ofrecida. Un total calculado fuera del rango de RN32 impide difundir. Conservarlo como borrador con faltante.

Comprobar en B20, B77, B26, B28, B33 · Contexto adicional B05

Decisiones D04 · Revisiones S07, N05, A10

## RN20 · E04

**Acotada · Backend y operación**

Mostrar sólo referencia y canal institucional de ensayo aprobado. No guardar consultas ni acreditar entregas.

Comprobar en B14, B33, B37 · Contexto adicional —

Decisiones D03, D06 · Revisiones —

## RN21 · E04

**Vigente · Backend y operación**

El QR mantiene su referencia. Imprimir sólo datos públicos habilitados desde el navegador. Una retirada invalida nuevas impresiones y ofrece respuesta neutra en el enlace anterior, sin recuperar copias ya distribuidas. Comprobar 404 oculta y 410 retirada en PR04 y PR40 de R09.

Comprobar en B33, B36, B89 · Contexto adicional —

Decisiones D05 · Revisiones S14, N09

## RN22 · E04

**Acotada · Backend y operación**

La vista previa exige texto y URL con operación, estado, precio y base o consulta expresa, zona permitida y referencia. Usar sólo un saludo genérico local, nunca transmitirlo. Una modificación pública exige nueva preparación. Preparar.version_oferta toma Oferta.version_comercial. La edición privada de un borrador no invalida por sí sola una respuesta vigente. E04_04 sólo devuelve 201 con estado preparada, texto y url tras verificar elegibilidad. De 1 a 2.000 caracteres con contenido significativo. El texto y el enlace habilitados deben coincidir literalmente con los revisados.

Comprobar en B07, B29, B37, B38, B57 · Contexto adicional B06, B33

Decisiones D05, D10 · Revisiones S10, S11, N03, H05, A08, F08

## RN23 · E04, E05, E06, ET, E07, E09

**Acotada · Backend y operación**

Ficha, mapa, QR, preparación y descarga requieren elegibilidad. En recuperación y antes de habilitar, releer en el primario versión, permisos y disponibilidad. Ante cambio caducar y omitir texto y URL. Ante incertidumbre, bloquear salida. Habilitada también caduca. GET proyecta caducada sin escritura. El reintento de copia nunca restaura material vencido. Comparar la versión comercial capturada y la revisión pública. Revalidar permisos y canal incluso sin cambio de contador. E04_06 usa la versión propia de preparación. Al repetir E04_04, una preparación que dejó de estar preparada o vigente produce 409 sin material. Probar revocación y vencimiento de precisión por separado. Tras restaurar probar ambas proyecciones de AC7 mediante PR46 antes de aceptar B94.

Comprobar en B06, B89, B37, B38, B39, B81, B94, B57 · Contexto adicional B07

Decisiones D04, D05, D08, D10 · Revisiones S10, N03, H05, A07, A08, F06, F08

## RN24 · E04, E06, E09

**Acotada · Backend y operación**

E04_06 recibe únicamente accion copiar o cancelar. Rechazar saludo, destinatario, pedido, teléfono y apertura de canal. Habilitar no acredita envío, lectura o recepción. Cancelar no devuelve texto ni enlace. Texto de hasta 2.000 caracteres. La habilitación conserva el texto y URL de la preparación.

Comprobar en B37, B38 · Contexto adicional —

Decisiones D06, D05, D10, D17 · Revisiones S11, N03, F08

## RN25 · E05

**Vigente · Backend y operación**

Sólo reservar publicada y disponible, por R u O. No vence automáticamente. Sólo R libera con motivo o cierra. Permitir cierre directo respaldado sólo en publicada disponible. Una reserva en publicada u oculta se consume al cerrar o se libera antes de retirar. Retirada terminal. En borrador disponible se admite descarte por R. Sólo para descartar en Borrador, resolver antes la revisión enviada. Proteger la vigente sigue permitido. Para liberar conservando Oculta, ocultar la reservada antes de liberar. No reabrir con esa acción.

Comprobar en B04, B07, B16, B30, B31, B32 · Contexto adicional —

Decisiones D01, D03, D05 · Revisiones S18, N04, N09, H07, A03

## RN26 · E05, E08

**Vigente · Backend y operación**

Sólo R registra cierre compatible con fecha efectiva no futura. Sólo en venta, importe privado opcional positivo inferior a USD 1.000 millones. Completar o corregir añade versión con motivo. Mantener antecedentes y reofertar con otra referencia, sin heredar reserva.

Comprobar en B04, B16, B31 · Contexto adicional B03

Decisiones D01, D03, D05 · Revisiones S15

## RN27 · E02, E05

**Vigente · Backend y operación**

Leer formato argentino y mostrar antes de confirmar. USD 12.500,00 se normaliza a 12500.00. Ante convención dudosa pedir cotejo, nunca inferir ni transformar faltantes en cero.

Comprobar en B03, B20, B31 · Contexto adicional —

Decisiones D01, D04 · Revisiones S15

## RN28 · E01, E06, ET

**Manual · Responsables del piloto**

Custodiar sólo muestras reconstruidas sin identificadores ni combinaciones que revelen compradores. Registrar custodio, acceso por función y retiro comprobado. Sin evidencia no cerrar B17. CRM diferido a B44 con D06 completa.

Comprobar en B13, B17 · Contexto adicional —

Decisiones D06, D17 · Revisiones S11, N01

## RN29 · E06

**Postergada · Sin ejecución**

Sin pedidos persistidos. La búsqueda del catálogo no crea un perfil. Mantener únicamente el código y la consigna de ensayo en el registro externo.

Sin tareas de comprobación asignadas

Decisiones D06, D10 · Revisiones —

## RN30 · E02, E03, E04, E06, E09

**Acotada · Cálculo del backend**

El backend conserva precisión decimal. Una hectárea equivale a 10.000 m². Usar superficie ofrecida confirmada y mantener cubierta y terreno separados. No habilitar pedidos.

Comprobar en B05, B20, B34 · Contexto adicional B93

Decisiones D04 · Revisiones S17, N05, A10

## RN31 · E06, ET

**Postergada · ZEN inactivo**

Modelo inactivo en API y trabajador. No hay cruce de interesados ni explicación de coincidencias. B79 sigue diferida.

Comprobar en B17 · Contexto adicional —

Decisiones D06, D12 · Revisiones —

## RN32 · E02, E04, E06

**Acotada · Cálculo del backend**

Total rural exacto = importe por ha × ofrecida_m2 / 10.000. Exigir moneda con max_total o max_ha. Sin conversión. Ambos topes se aplican juntos. Excluir bases incompatibles y consulta expresa del filtro monetario. Para mostrar, redondear a centavos con mitad hacia arriba. Omitir total subcentavo. D04 provisional. En casa sólo total o consulta, nunca base ha. No usar cubierta ni terreno para calcular el total. Si el total redondeado supera 9.999.999.999.999.999,99 bloquear envío, aprobación y muestra con 422. La previa informa total_fuera_rango y no entrega ficha. Para una oferta anterior con exceso, mostrar da 422. Excluirla también de mapa, ficha, lista y QR.

Comprobar en B05, B20, B29, B34, B90, B33 · Contexto adicional —

Decisiones D01, D04 · Revisiones S17, N05, A10, F05

## RN33 · E06, ET

**Postergada · ZEN inactivo**

Modelo inactivo. Sin novedades, avisos ni marcas por rebaja o reingreso. B80 sigue diferida.

Comprobar en B17 · Contexto adicional —

Decisiones D06, D12 · Revisiones —

## RN34 · E04, E07

**Acotada · Backend y operación**

Una autorización de foto no habilita el original. Revisar la preparación ante cambio de permiso, precio o estado. Preservar la salida textual autorizada sin video.

Comprobar en B88 · Contexto adicional B26

Decisiones D04, D05 · Revisiones —

## RN35 · E07

**Opcional · Sin ejecución**

Plantilla opcional aplazada. Sin generación ni publicación.

Sin tareas de comprobación asignadas

Decisiones — · Revisiones —

## RN36 · E07

**Opcional · Sin ejecución**

Sin exportación o guardado de un video. El estado de la copia fotográfica se controla por separado.

Sin tareas de comprobación asignadas

Decisiones — · Revisiones —

## RN37 · E02, E03

**Acotada · Backend y operación**

Identidad, oferta, referencia y disponibilidad independientes por lote. Reservar el lote 7 no reserva el 8. No inferir stock del plano.

Comprobar en B25 · Contexto adicional B02

Decisiones D04, D05 · Revisiones —

## RN38 · E03, E07, E02, E04, E01

**Acotada · Backend y operación**

Mover contorno no mueve entrada. Un nuevo acceso invalida la confirmación previa. Ante riesgo, ocultar y registrar proteger_ubicacion incluso con ZEN caído. Reabrir sólo con sucesora aproximada aprobada. Una nueva precisión exacta requiere permiso posterior. Un acceso distinto exige otra revisión si ya existe un respaldo. Nunca heredar el permiso de precisión. Con permiso ya registrado, cambiar la entrada requiere reemplazar el borrador o crear una sucesora. Proteger la vigente prevalece sobre la decisión editorial pendiente. En suspensión una baja sólo restringe. Verificar el cotejo y la persistencia del corte al reactivar.

Comprobar en B08, B12, B22, B23, B27, B29, B32, B33, B16 · Contexto adicional —

Decisiones D02, D04 · Revisiones S04, N08, H02, A02, A03, A06, A07, F02, F05

## RN39 · E02, E03

**Vigente · Backend y operación**

Antes de publicar el lote confirmar la fracción, su superficie ofrecida y, si hay imagen, permiso de uso. La parcela sugerida permanece tentativa hasta su revisión.

Comprobar en B24, B25, B77 · Contexto adicional B08

Decisiones D04, D12 · Revisiones S03

## RN40 · E05, E08

**Acotada · Backend y operación**

Conservar tipo, fecha y cierre en E05. Un monto no informado queda pendiente. Una reoferta no sobrescribe la venta ni genera un informe mensual.

Comprobar en B03, B31 · Contexto adicional —

Decisiones D01, D05 · Revisiones S15

## RN41 · E08

**Postergada · Sin ejecución**

La muestra sólo compara métodos de respuesta. No acredita demanda del mercado ni conversión, ni habilita un tablero comercial.

Comprobar en B64 · Contexto adicional —

Decisiones D10 · Revisiones —

## RN42 · E05, E08, ET, E02, E03

**Acotada · Persistencia interna**

Registrar la actividad de negocio junto al comando, fecha, actor y recurso cuando corresponda. Las comparaciones en sombra no producen actividad comercial. Un clic no constituye un negocio. Al descartar sin revisión registrar actividad de oferta y comando sin fila de publicacion. En descarte sin revisión exigir constancia externa por agencia, persona y clave de comando. Conservar el motivo fuera de actividad y telemetría. En reemplazo registrar una actividad de revisión. En B94 conciliar el folio OP-D con un comando y una actividad, sin repetir el efecto. En el relevo, la actividad enlaza v2 con el comando de la oferta. Rechazar motivos vacíos antes de escribir.

Comprobar en B18, B87, B29, B32, B82, B94, B12, B11, B22 · Contexto adicional B30, B31

Decisiones D03, D12 · Revisiones N04, H08, A02, A04, A06, A09, F03, F04, F07

## RN43 · E09

**Manual · Romero y Coevo**

Registrar por referencia y canal titular, suplente, plazo, momento y constancia. La baja local no acredita la externa. Sin responsable se bloquea el canal y sin comprobante se mantiene pendiente.

Comprobar en B32, B60a, B93, B60b · Contexto adicional B64

Decisiones D07, D08 · Revisiones N11

## RN44 · E06, E09

**Postergada · Sin ejecución**

El formulario público y la captura de pedidos siguen deshabilitados. La simulación se limita a consultas reconstruidas y no recibe mensajes reales.

Sin tareas de comprobación asignadas

Decisiones D06, D17 · Revisiones —

## RN45 · E06, E09

**Manual · Romero y Coevo**

Conciliar once referencias, fuente, fecha, estado, importes, fotos y derechos. Mantener oculta la de 188 ha mientras haya dudas. Probar retorno a planilla en dos canales sin reactivar bajas ni importar personas.

Comprobar en B01, B02, B60a, B56, B60b · Contexto adicional B93, B64

Decisiones D01, D02, D06, D07, D08, D17 · Revisiones —

## RN46 · E01, ET

**Acotada · Backend y operación**

NGINX, web, API y trabajador separados en Docker, PostgreSQL con PostGIS privado. RN08 local con lote compatible por agencia y réplica. Sin acceso del navegador al motor ni a SQL.

Comprobar en B10, B12, B11, B83, B84, B85, B75, B91, B92, B93 · Contexto adicional B55

Decisiones D02, D12 · Revisiones S09

## RN47 · E01, E02, E08, ET

**Vigente · Backend y operación**

Detener ante cruce de agencias, dato privado, precio incorrecto u oferta retirada difundida. Conservar incidente. Exigir candidata y evidencia de ocho críticos, 43 pruebas y 18 evaluaciones. Sin B94 conciliado o con discrepancias no avanzar. Cotejar actas independientes para versión y ambos lotes. Nunca inferir firmas. Controlar vigencia del paquete, trazas de PR46 y coincidencia literal de RN08 antes de aceptar B57.

Comprobar en B09, B11, B83, B85, B75, B76, B91, B82, B55, B92, B94, B57, B59, B61, B63, B64 · Contexto adicional B84, B17, B78, B87, B48

Decisiones D02, D06, D08, D10, D12, D17 · Revisiones S05, S13, S19, S20, N06, H01, H06, H09, S5-A01, F01, F06, F09

## RN48 · E02, E05, E09, ET, E04, E03

**Acotada · Backend y operación**

Conciliar con ET_01 antes de reintentar con igual clave e intención. Restaurar SQL, archivos, permisos, trabajos y RN08 en conjunto. Contrastar pérdida, paso a manual y tiempo de recuperación contra metas acordadas. La intención incluye ruta y cuerpo válido. Cambiar oferta con la misma clave y autor en una agencia da 409. Conciliar sin repetir el efecto. Para E02_13, E05_02 y E04_04 confirmados, conservar recurso_id, codigo y version_resultado originales. Revalidar contenido incluso al repetir. El catálogo de ET_01 sólo admite las mutaciones HTTP activas. Conciliar OP_P_ALTA y OP_P_BAJA por vía interna. Repetir el relevo devuelve su recibo inicial.

Comprobar en B12, B11, B84, B17, B78, B87, B88, B30, B32, B37, B38, B81, B48, B54, B55, B92, B93, B94, B57, B59, B22, B29 · Contexto adicional B83, B76

Decisiones D02, D08, D12 · Revisiones S05, S09, N11, H03, H07, H08, A04, A06, A08, A09, F03, F04, F06

## RN49 · E04, E07, ET

**Vigente · Backend y operación**

Original privado. Identidad inmutable por agencia, revisión de origen y archivo. Una revocación corta toda descarga nueva del archivo, incluso tras recuperación. Para reautorizar, cargar otro archivo. No se recuperan copias previas. La revisión de asociación puede diferir del origen dentro de la misma oferta.

Comprobar en B12, B86, B88, B26, B27, B89, B81, B54, B93, B94, B57, B59 · Contexto adicional —

Decisiones D02, D04, D08 · Revisiones S01, S02, N07

## RN50 · ET, E09

**Manual · Responsables del piloto**

B57 requiere B94 y B60b. B59 exige D08 y D12. Tras acordar D10, dos firmas D17 distintas y vigentes. B61 verifica alcance, versión y lotes contra actas externas. Cualquier cambio exige repetir evidencia y renovar actas antes de B63. Tráfico de producción reservado a D18. Comparar las cinco claves de acta normalizadas. Ningún carácter invisible acredita una firma. Bloquear B61 si los folios carecen de contenido o coinciden. Usar formato de folio S6. Comparar versiones y lotes con mayúsculas y minúsculas exactas.

Comprobar en B57, B59, B61, B76, B63, B64 · Contexto adicional —

Decisiones D17, D08, D10, D12 · Revisiones S05, S08, S20, N01, N11, S5-A01, F01


## Cierre de los tres P1

### N06 · Cronometraje y jornadas

D10 debe ratificar la convención propuesta para el piloto. Un folio admite letras A–Z, Ñ, vocales con tilde, Ü, sus minúsculas, cifras 0–9 y los separadores espacio ordinario, punto, guion, guion bajo y barra. Exigir una letra o cifra como mínimo. Los espacios sólo se admiten entre caracteres y sin repetir. No usar códigos con caracteres de formato, signos de interrogación o espacios no separables. Si la referencia externa no cabe, asignar un identificador visible y registrar la equivalencia en el expediente, sin reescribir la fuente. Evitar datos personales.

Preservar Casos S y Jornadas F. Las claves auxiliares T y J comparan en mayúsculas y reducen separadores. El control de formato se aplica al original. Si dos claves colisionan se excluyen ambas observaciones. Una entrada fuera del formato, aunque su clave difiera, queda sin acreditar. En Intentos K exigir constancia con al menos una letra o cifra del alfabeto de control. Al repetir o sustituir, S debe justificar las dos filas, con la misma exigencia de contenido. Los motivos libres conservan la puntuación. Una validación formal no garantiza que el contenido sea pertinente.

Mantener registro cronológico de cada intento de los dos métodos, aun al fallar. Acumular duración, errores y minutos. Una ronda posterior sólo puede comenzar al terminar la anterior del mismo código o después. Exigir doce códigos y al menos diez fechas hábiles acreditadas, en concordancia con Tarifas C16. Conservar el original y la corrección con su motivo. C24 sólo invita a evaluar.

### S5-A01 · Una firma puede quedar sin folio legible

Antes de B61 transcribir las cinco actas externas sin fórmulas de copia. Cotejar Actas F7:F11 contra Candidata D9, D10, D13, D15 y D16. Aplicar el formato de folio de N06 a las dos fuentes. Verificar cinco claves distintas en Actas I y la coincidencia de cada una en G. Para D17 usar dos referencias inequívocas, de Romero y del titular del servicio. Si se usa un documento común identificar las dos secciones. La misma referencia con una marca invisible no vale como segunda firma.

Comprobar versión y lotes literalmente. Las firmas se obtienen tras B59, retorno B60b y acuerdo D10. B61 verifica identidad, facultad, fecha, vigencia, soporte y alcance. Si cambian los lotes o la versión, abrir otra copia y renovar evidencia. En la base sintética completa, una firma inválida deja C15 en Pendiente y C24 en Falta evidencia. Un incidente crítico prevalece. No iniciar B63 sin autorización real.

### F01 · El control de RN08 admite códigos que ZEN rechaza

En B76 validar primero el objeto completo contra zen/Salida.json. Para decision CONFORME con lista vacía, transcribir CONFORME. Para COMPLETAR, transcribir los nombres de faltantes en el orden del caso aprobado, separados por una coma sin espacios. Mantener el JSON original como evidencia de API y trabajador por réplica, agencia, versión y lote. No reinterpretar una salida inválida ni corregirla automáticamente.

En la hoja RN08, M exige coincidencia literal de J con el resultado esperado de O y del caso, de I con la asignación y de N con la versión. Los identificadores de versión y lote distinguen mayúsculas y minúsculas en todas las comprobaciones del libro. Los folios siguen la política propia de N06. Una transcripción discordante mantiene pendiente el cotejo. Comparar contra el JSON original y documentar la rectificación. Si el resultado real difiere o no valida, marcar Diferencia en L y detener. El libro no ejecuta el esquema ni autentica el lote. B57 exige las 18 pruebas por candidata y la evidencia original.
