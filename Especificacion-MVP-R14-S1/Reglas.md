# Reglas de negocio · R14 S1

**R14 · S1 · Documento de trabajo.** Las once decisiones están pendientes de validación. Los resultados se expresan como condiciones que habrá que comprobar. No hay autorización de inicio.

[Supuestos y datos faltantes](Supuestos.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Casos de RN08](Publicacion.md)

Esta es la referencia de trabajo de las 50 reglas. La columna de estado conserva el alcance de R14, no una aprobación. Las condiciones de 47 reglas se precisan para S1. RN18, RN35 y RN36 conservan sus exclusiones previas. No se activa el CRM, el panel comercial, los portales ni el video.

[Comparar R3, R14 y S1](trazabilidad/Reglas-50.csv) · [Casos RN08](Publicacion.md) · [Efecto en las pruebas](trazabilidad/Aceptacion-37.csv)

ZEN sólo identifica faltantes de RN08. Los permisos, cálculo decimal, datos privados, estados, unicidad, recuperación y efectos de las operaciones siguen en el backend o el procedimiento humano. Las decisiones de pago y de inicio quedan fuera de ZEN. La ejecución bajo un supuesto en ensayo no habilita producción.

## E01 · Agencias, usuarios y permisos

| Regla | Estado | Ejecuta | Condición S1 | Decisiones | Tareas |
| --- | --- | --- | --- | --- | --- |
| RN04 | Vigente | Backend y operación | Dos agencias de prueba con identificador y dirección únicos. Una misma referencia en A y B nunca comparte contexto ni permisos. | D03 | B13, B14, B15, B16 |
| RN05 | Vigente | Backend y operación | La API verifica sesión, agencia y vínculo activo por acción. O prepara y reserva. R también gestiona vínculos, aprueba, oculta, libera, retira, cierra, reoferta y consulta importes privados. S sólo colabora donde fue asignado. Proteger al último R. | D03, D06, D05, D12 | B13, B15, B16, B17, B76, B30, B91 |
| RN06 | Vigente | Backend y operación | Invitación aceptada deja vínculo pendiente. Clerk verifica identidad y R activa el vínculo. Revocación efectiva en la siguiente acción. Mantener muestras fuera del entorno público. | D02, D03, D06 | B02, B13, B14, B15, B17, B60a, B60b |

## E02 · Inventario y publicación

| Regla | Estado | Ejecuta | Condición S1 | Decisiones | Tareas |
| --- | --- | --- | --- | --- | --- |
| RN07 | Acotada | Backend y operación | Alta manual con tipo y operación explícitos. El borrador admite incompletos. Excluir chats, texto de origen, sugerencias y valores comerciales implícitos. | D06, D04 | B18, B20, B28 |
| RN08 | Acotada | API + RN08 + responsable | ZEN informa faltantes por agencia, tipo y versión. Campo requiere ofrecida confirmada, casa cubierta y lote individual fracción y ofrecida confirmadas. Admitir modalidad textual autorizada. La API aplica mínimos comunes, precio, permisos y vigencia. Sólo R aprueba. | D04, D12 | B18, B20, B76, B77, B78, B28, B29, B81, B82, B59 |
| RN09 | Acotada | Backend y operación | Conservar los tipos y límites de R3. Medir campo, casa y lote individual. El loteo agrupador no representa stock ni sustituye la ficha de la fracción. | D04, D10 | B18, B25 |
| RN13 | Vigente | Backend y operación | Una referencia por agencia y oferta. Proteger nombres reservados. Si dos revisiones compiten, recargar tras conflicto. Otro negocio crea otra referencia sin redirigir la anterior. | D01, D04, D05 | B18, B21, B29, B89 |
| RN15 | Vigente | Backend y operación | R aprueba una revisión concreta con fecha, autorización de difusión y versión. Editar no cambia la publicación vigente. Aprobar no levanta una ocultación. Ocultar sigue disponible con ZEN caído. | D01, D03, D04, D05, D07, D12 | B01, B06, B16, B21, B77, B78, B28, B29, B32, B89, B56 |
| RN19 | Vigente | Backend y operación | Precio informado con moneda y base o «a consultar» explícito. Pendiente impide publicación. Omitir financiación desconocida. Una ficha textual sin fotos requiere difusión autorizada por R. | D04 | B05, B20, B77, B26, B28, B33 |

## E03 · Ubicación y lotes

| Regla | Estado | Ejecuta | Condición S1 | Decisiones | Tareas |
| --- | --- | --- | --- | --- | --- |
| RN10 | Vigente | Backend y operación | Separar entrada privada y representación pública. Aplicar precisión aproximada salvo permiso exacto. Nunca derivar acceso ni superficie de un radio. | D02, D04 | B08, B22, B35, B90 |
| RN11 | Vigente | Backend y operación | Mantener fuente y revisión del contorno. Si falla el proveedor, corregir manualmente. El dibujo privado no se difunde ni determina el área ofrecida. | D02, D04 | B22, B24 |
| RN12 | Vigente | Backend y operación | Indicar llegada sólo con entrada confirmada, precisión exacta y autorización de R. El centro del polígono nunca es una entrada confirmada. | D02, D04 | B08, B23, B27, B35 |
| RN37 | Acotada | Backend y operación | Identidad, oferta, referencia y disponibilidad independientes por lote. Reservar el lote 7 no reserva el 8. No inferir stock del plano. | D04, D05 | B02, B25 |
| RN38 | Acotada | Backend y operación | Mover un contorno no desplaza el acceso. R confirma la entrada y permite precisión exacta. Si cambia la entrada, volver a validarla. | D02, D04 | B08, B23, B27 |
| RN39 | Vigente | Backend y operación | Antes de publicar el lote confirmar la fracción, su superficie ofrecida y, si hay imagen, permiso de uso. La parcela sugerida permanece tentativa hasta su revisión. | D04, D12 | B08, B24, B25, B77 |

## E04 · Catálogo y respuesta comercial

| Regla | Estado | Ejecuta | Condición S1 | Decisiones | Tareas |
| --- | --- | --- | --- | --- | --- |
| RN01 | Acotada | Backend y operación | R u O preparan texto y enlace de la última revisión elegible. Se mide hasta que ambos sean correctos y estén listos para copiar, sin envío real. | D05, D10 | B18, B25, B33, B34, B35, B37, B39, B56, B61, B63 |
| RN17 | Vigente | Backend y operación | «Más de» excluye igualdad y «desde» o «hasta» la incluyen. Comparar la clase correcta, sin sustituir cubierta por terreno ni redondear antes de filtrar. Mismos resultados en mapa y lista. | D04, D10 | B20, B34, B35, B90 |
| RN18 | Postergada | Sin ejecución | No ofrecer similares ni resultados por accesos residuales. | — | — |
| RN20 | Acotada | Backend y operación | Mostrar sólo referencia y canal institucional de ensayo aprobado. No guardar consultas ni acreditar entregas. | D03, D06 | B14, B33, B37 |
| RN21 | Vigente | Backend y operación | El QR mantiene su referencia. Imprimir sólo datos públicos habilitados desde el navegador. Una retirada invalida nuevas impresiones y ofrece respuesta neutra en el enlace anterior, sin recuperar copias ya distribuidas. | D05 | B36, B89 |
| RN22 | Acotada | Backend y operación | Preparar operación, estado, precio con unidad o consulta expresa, zona permitida, referencia y enlace. Sólo adaptar el saludo genérico local. Un cambio de precio requiere nueva revisión. | D05, D10 | B06, B07, B33, B37, B38 |
| RN23 | Acotada | Backend y operación | Aplicar elegibilidad común en ficha, mapa, QR, copia y descarga. Antes de copiar releer versión, disponibilidad y derechos en el primario. Si cambió o no puede confirmarse, frenar y preparar de nuevo. | D04, D05, D08, D10 | B06, B07, B89, B38, B39, B81 |
| RN24 | Acotada | Backend y operación | La salida sólo permite copiar localmente o cancelar. No aceptar pedido, teléfono, destinatario ni apertura de WhatsApp. Una copia no acredita envío, aviso, lectura ni recepción. | D06, D05, D10, D17 | B37, B38 |

## E05 · Disponibilidad y operaciones

| Regla | Estado | Ejecuta | Condición S1 | Decisiones | Tareas |
| --- | --- | --- | --- | --- | --- |
| RN16 | Vigente | Backend y operación | Ofrecer sólo revisión aprobada, publicada y disponible. Reserva o cierre dejan estado mínimo sin acción de oferta. Ante duda o baja discordante frenar la oferta y conciliar. | D01, D05, D07, D08, D10 | B01, B02, B06, B07, B32, B33, B34, B36, B89, B90, B91, B38, B39, B55 |
| RN25 | Vigente | Backend y operación | R u O confirman una reserva que bloquea, sin expiración automática. Sólo R libera con motivo. Resolver antes de retirar. Sólo R cierra la operación compatible. Admitir cierre directo respaldado como caso de ensayo. Consumir la reserva si existe. | D01, D03, D05 | B04, B07, B16, B30, B31 |
| RN26 | Vigente | Backend y operación | R registra cierre con fecha efectiva no futura. Sólo venta admite importe privado opcional positivo inferior a USD 1.000 millones. Rectificar por nueva versión con motivo. Una reoferta conserva inmueble e historial sin arrastrar la reserva. | D01, D03, D05 | B03, B04, B16, B31 |
| RN27 | Vigente | Backend y operación | Leer formato argentino y mostrar antes de confirmar. USD 12.500,00 se normaliza a 12500.00. Ante convención dudosa pedir cotejo, nunca inferir ni transformar faltantes en cero. | D01, D04 | B03, B20, B31 |

## E06 · Interesados y seguimiento

| Regla | Estado | Ejecuta | Condición S1 | Decisiones | Tareas |
| --- | --- | --- | --- | --- | --- |
| RN02 | Acotada | Medición externa | Doce consultas anónimas emparejadas, cuatro por tipo, diez días hábiles. Alternar inicio, incluir correcciones y preservar intentos. Medir medianas sobre idénticos casos, fallos y minutos de ambos equipos fuera del producto. | D06, D10 | B39, B61, B63, B64 |
| RN28 | Postergada | Sin ejecución | Sólo casos reconstruidos sin identificadores de compradores, ni combinaciones que los revelen. Definir custodio, acceso por función y retiro comprobado de cada conjunto. CRM requiere D06 completa y B44. | D06, D17 | B13, B17 |
| RN29 | Postergada | Sin ejecución | Sin pedidos persistidos. La búsqueda del catálogo no crea un perfil. Mantener únicamente el código y la consigna de ensayo en el registro externo. | D06, D10 | — |
| RN30 | Acotada | Cálculo del backend | El backend conserva precisión decimal. Una hectárea equivale a 10.000 m². Usar superficie ofrecida confirmada y mantener cubierta y terreno separados. No habilitar pedidos. | D04 | B05, B20, B34, B93 |
| RN31 | Postergada | ZEN inactivo | Modelo inactivo en API y trabajador. No hay cruce de interesados ni explicación de coincidencias. B79 sigue diferida. | D06, D12 | B17 |
| RN32 | Acotada | Cálculo del backend | Calcular total por ha con superficie ofrecida confirmada, sin conversión automática de moneda. Comparar bases compatibles en USD o ARS. Un precio a consultar carece de total comparable y no vale cero. | D01, D04 | B05, B20, B34, B90 |
| RN33 | Postergada | ZEN inactivo | Modelo inactivo. Sin novedades, avisos ni marcas por rebaja o reingreso. B80 sigue diferida. | D06, D12 | B17 |
| RN44 | Postergada | Sin ejecución | El formulario público y la captura de pedidos siguen deshabilitados. La simulación se limita a consultas reconstruidas y no recibe mensajes reales. | D06, D17 | — |

## E07 · Contenido y archivos

| Regla | Estado | Ejecuta | Condición S1 | Decisiones | Tareas |
| --- | --- | --- | --- | --- | --- |
| RN14 | Acotada | Backend y operación | Hasta 30 fotos y 12 destacados. Sólo derivados listos, autorizados y de esa revisión. Revocar corta descargas. Cero fotos es válido para una ficha textual autorizada. Una foto no apta jamás se muestra ni se cuenta. | D04, D12 | B86, B88, B26, B27, B33 |
| RN34 | Acotada | Backend y operación | Una autorización de foto no habilita el original. Revisar la preparación ante cambio de permiso, precio o estado. Preservar la salida textual autorizada sin video. | D04, D05 | B88, B26 |
| RN35 | Opcional | Sin ejecución | Plantilla opcional aplazada. Sin generación ni publicación. | — | — |
| RN36 | Opcional | Sin ejecución | Sin exportación o guardado de un video. El estado de la copia fotográfica se controla por separado. | — | — |
| RN49 | Vigente | Backend y operación | Original privado. Sólo copia autorizada sin ubicación incrustada. Una revocación corta todas las nuevas descargas controladas y se conserva al restaurar. No prometer eliminar descargas previas. | D02, D04, D08 | B86, B88, B27, B54, B93, B94, B57, B59 |

## E08 · Panel de control

| Regla | Estado | Ejecuta | Condición S1 | Decisiones | Tareas |
| --- | --- | --- | --- | --- | --- |
| RN40 | Acotada | Backend y operación | Conservar tipo, fecha y cierre en E05. Un monto no informado queda pendiente. Una reoferta no sobrescribe la venta ni genera un informe mensual. | D01, D05 | B03, B31 |
| RN41 | Postergada | Sin ejecución | La muestra sólo compara métodos de respuesta. No acredita demanda del mercado ni conversión, ni habilita un tablero comercial. | D10 | B64 |
| RN42 | Acotada | Persistencia interna | Registrar la actividad de negocio junto al comando, fecha, actor y recurso cuando corresponda. Las comparaciones en sombra no producen actividad comercial. Un clic no constituye un negocio. | D03, D12 | B87, B29, B30, B31, B82 |

## E09 · Operación asistida y portales

| Regla | Estado | Ejecuta | Condición S1 | Decisiones | Tareas |
| --- | --- | --- | --- | --- | --- |
| RN03 | Manual | Romero y Coevo | Definir custodios, titular, suplente, horario, escalamiento y plazos por canal. Contar una sola vez alta, cambios, asistencia y consulta por equipo. Registrar alta, abono y soporte por separado, sin inferir compromiso. | D01, D03, D06, D07, D08, D10, D17 | B01, B13, B18, B25, B34, B35, B39, B60a, B92, B56, B60b, B61, B63, B64 |
| RN43 | Manual | Romero y Coevo | Registrar por referencia y canal titular, suplente, plazo, momento y constancia. La baja local no acredita la externa. Sin responsable se bloquea el canal y sin comprobante se mantiene pendiente. | D07, D08 | B32, B60a, B93, B60b, B64 |
| RN45 | Manual | Romero y Coevo | Conciliar once referencias, fuente, fecha, estado, importes, fotos y derechos. Mantener oculta la de 188 ha mientras haya dudas. Probar retorno a planilla en dos canales sin reactivar bajas ni importar personas. | D01, D02, D06, D07, D08, D17 | B01, B02, B60a, B93, B56, B60b, B64 |

## ET · Servicios transversales

| Regla | Estado | Ejecuta | Condición S1 | Decisiones | Tareas |
| --- | --- | --- | --- | --- | --- |
| RN46 | Acotada | Backend y operación | NGINX, web, API y trabajador separados en Docker, PostgreSQL con PostGIS privado. RN08 local con lote compatible por agencia y réplica. Sin acceso del navegador al motor ni a SQL. | D02, D12 | B10, B12, B11, B83, B84, B85, B75, B91, B55 |
| RN47 | Vigente | Backend y operación | Exigir evidencia por caso y versión. Detener ante precio incorrecto, exposición privada, cruce de agencias u oferta retirada como vigente. Preservar incidente. Ninguna discrepancia bloqueante o control de recuperación sin verificar habilita el ensayo. | D02, D06, D08, D10, D12, D17 | B09, B11, B83, B84, B85, B17, B75, B76, B78, B87, B91, B82, B48, B55, B92, B94, B57, B59, B61, B63, B64 |
| RN48 | Acotada | Backend y operación | Conciliar con ET_01 antes de reintentar con igual clave e intención. Restaurar SQL, archivos, permisos, trabajos y RN08 en conjunto. Contrastar pérdida, paso a manual y tiempo de recuperación contra metas acordadas. | D02, D08, D12 | B12, B83, B84, B76, B78, B87, B88, B81, B48, B54, B55, B92, B93, B94, B57, B59 |
| RN50 | Postergada | Sin ejecución | Sólo iniciar el ensayo acotado tras B59, B60b, D08, D10 y D12 vigentes, doble conformidad D17 y verificación B61. Sin firmas, sólo trabajo interno autorizado. Producción y pruebas distribuidas requieren una etapa distinta con D18 para el tráfico. | D17 | B61 |

