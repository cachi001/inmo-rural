# ET · Servicios transversales · S6

**R14 · S6 · Documento de trabajo.** Las once decisiones están pendientes de validación. Los resultados se expresan como condiciones que habrá que comprobar. No hay autorización de inicio.

[Supuestos y datos faltantes](../Supuestos.md) · [Reglas](../Reglas.md) · [Backlog](../Backlog.md) · [Casos de RN08](../Publicacion.md)

[Índice](../LEEME.md) · [Revisión de consistencia](../Resolucion.md) · [Contrato del piloto](../api/Contratos.md) · [Modelo de datos](../datos/Modelo.md) · [Plan](../Plan.md)

**Plataforma y verificación** · R02–R13 · transversal · 564 h propias · USD 17.170 de equipo.

Conservar la arquitectura R3 necesaria para el piloto y probar que un fallo parcial no autoriza una respuesta incorrecta ni duplica efectos.

El esfuerzo corresponde a los trabajos cuyo titular es ET. Las validaciones compartidas se presupuestan una sola vez en el módulo responsable. Cero horas propias significa que sólo hay controles en otros módulos.



## Cambios y criterios de S6

La vigencia de S6, la conciliación interna, la recuperación y la verificación literal de RN08 son condiciones de salida. Ninguna fórmula sustituye la firma.

| Corrección | Tareas vinculadas | Comprobación |
| --- | --- | --- |
| N06 | B57, B61, B63, B64 | X55–57, W18–19, W34–38, U12–14, U40–43 |
| S5-A01 | B57, B59, B61, B63, B64 | W20, W33, U02–11, U44–45, L01–14 |
| F01 | B76, B57, B59, B61 | U20–22, U32–38, L15–16 y L21 |
| F02 | B16, B32, B33, B57 | AC4 y PR03 |
| F03 | B11, B22, B32, B94 | PR23, PR22, PR46 y K04–11 |
| F04 | B12, B21, B29, B57 | AC6 y K01–03 |
| F05 | B29, B32, B33, B34 | PR22 y PR11 |
| F06 | B38, B94, B57 | AC7 y PR46 |
| F07 | B11, B29, B32 | AC6, AC9 y K12–25 |
| F08 | B37, B38, B57 | PR10 y K26–35 |
| F09 | B57 | Inventario y procedencia |

[Resolución](../Resolucion.md) · [Participación](../trazabilidad/Participacion-43.csv) · [Aceptación](../trazabilidad/Aceptacion-43.csv)

## Condiciones de S6

Conservar NGINX, web, API, trabajador y datos privados de R3. D02 identifica la ficha de carga antes de B93, con alertas probadas en B92. D08 exige metas y mediciones de pérdida, paso a manual y recuperación. B94 concilia cortes posteriores al respaldo y lote en API y trabajador antes de B57. D17 requiere dos conformidades válidas para la misma candidata. Ver [arquitectura y operación](../Arquitectura-R3.md).

## Aplicación de los supuestos

Preparar datos sintéticos y comprobar los ocho críticos antes de B10. Mantener la arquitectura R3 y RN08 embebida. Verificar la misma política en API y trabajador para cada agencia.

D08 exige objetivos y pruebas de pérdida, retorno manual y recuperación. D12 acepta sólo el lote verificado. D17 exige dos firmas expresas posteriores a B59 y B60b. Un supuesto nunca las reemplaza.

**Caso de control S6** · Si se probó la versión V7 y el entorno cambió a V8, reabrir regresión y aceptación. Sin evidencia coincidente mantener B61 y B63 bloqueados, aunque las horas planificadas estén consumidas.

## Quién puede intervenir

Operaciones delimita el entorno D02 y registra las evidencias. R, O, S asignado y P consultan sólo el comando que originaron y que siguen autorizados a conocer. El titular y Romero deciden D17.

## Recorrido del piloto

1. **Cerrar los ocho críticos.** B09 verifica B01–B08 antes de B10. En R02 levantar servicios propios con Docker y habilitar PostgreSQL con PostGIS. En R03 separar NGINX, frontend y API e instrumentar entrega, conexiones y trazas.
2. **Versionar reglas.** En R06 empaquetar la misma versión de RN08 en API y trabajador. Mantener manifiesto por agencia y poder volver al lote anterior. El motor no toma decisiones sobre permisos o escrituras.
3. **Recuperar tareas.** Persistir comando, hecho y tarea aplicable en la misma transacción. Reclamar una copia con intento creciente y vencimiento. Una confirmación antigua no modifica el nuevo intento. Conciliar el resultado incierto antes de insistir.
4. **Probar continuidad.** En R11–R12 ensayar restauración de datos, objetos y lote JDM, comprobar alertas y capacidad de retiro bajo carga. No asumir conmutación ni objetivos numéricos sin evidencia aprobada en D08.
5. **Autorizar el alcance.** El registro del piloto exige completar controles, validar la candidata y documentar D17. D17 no habilita producción. Las pruebas distribuidas y D18 quedan pendientes.

**Ejemplo de aceptación.** Se pierde la respuesta tras confirmar una reserva. ET_01 consulta su resultado. Si hay confirmación, no repetir. Ante duda conservar el estado pendiente y conciliar sin usar una clave nueva.

## Qué se posterga

Fuera del costo inicial quedan distribución B66–B74 y B95–B97. PgBouncer, CDN y Redis B98–B101 son opciones sujetas a evidencia. Los datos de disponibilidad se verifican en el primario.

**Para incorporarlo.** La salida distribuida requiere B64 favorable, D11, pruebas de pérdida de nodo y reversión, y D18 antes del tráfico. Un resultado sintético no demuestra un nivel de servicio.



## Reglas de negocio

| ID | Alcance | Ejecución | Regla vigente de diseño |
| --- | --- | --- | --- |
| RN02 | Acotada | Medición externa | Diez días hábiles y doce pares anónimos únicos, cuatro por tipo. Alternar el primer método. Preservar y sumar intentos, errores y minutos. Un cambio de consigna exige sustituir ambos métodos y dejar evidencia. Comparar medianas sobre los mismos pares. Conciliar diez jornadas hábiles completas o más con fechas, evidencia, inicio, fin y segundos. Normalizar referencias antes de verificar unicidad. Por código, cada ronda inicia al terminar la previa o después, aun con otros casos intercalados. Una inversión o solape invalida la medición hasta conciliarla. Comparar claves normalizadas por clase en Casos y Jornadas. Rechazar claves vacías o repetidas. Exigir evidencia en ambos intentos y motivos significativos en ambas filas de cada repetición. En pares y jornadas usar folios S6. En K y S exigir al menos una letra del alfabeto de control o una cifra. |
| RN05 | Vigente | Backend y operación | En acciones comerciales privadas la API exige sesión, agencia activa y vínculo local vigente. O prepara y reserva. R también gestiona vínculos, aprueba, oculta, libera, retira, cierra, reoferta y consulta importes privados. S sólo colabora donde fue asignado. Proteger al último R. P puede consultar estado mínimo, conciliar su acción administrativa y reactivar suspendidas tras verificar al responsable. No accede a cartera. En E01_04 sólo una agencia activa admite vista amplia para miembros habilitados. AC9 obtiene persona_id de E01_01 y verifica el autor en sesión. En agencia suspendida sólo cabe para R activo la excepción interna OP_P_BAJA, sin lectura comercial. P exige avisos conciliados. |
| RN06 | Vigente | Backend y operación | Invitación aceptada genera vínculo pendiente. R usa activar para habilitar o reactivar y revocar para denegar o dar de baja. Revocada es terminal. Aplicar en la siguiente acción. Clerk verifica identidad. Excluir muestras de producción. Cambiar perfil conserva Activa. Exigir perfil, motivo y versión sin eliminar al último R. Motivos y referencias de evidencia requieren contenido significativo. Rechazar sólo blancos con 400 antes de escribir. |
| RN08 | Acotada | API + RN08 + responsable | ZEN devuelve todos los faltantes por tipo. Campo exige ofrecida confirmada, casa cubierta confirmada, lote fracción y ofrecida confirmadas. La foto no es entrada. Sólo R aprueba. El backend exige mínimos comunes, vigencia, derechos y permiso textual. Las restricciones de base monetaria las aplica la API fuera del motor. En B57 validar el JSON y cotejar literalmente resultado, versión y lote. Un error de transcripción bloquea. Una diferencia comprobada detiene. |
| RN13 | Vigente | Backend y operación | Una referencia por agencia y oferta. Proteger nombres reservados. Si dos revisiones compiten, recargar tras conflicto. Otro negocio crea otra referencia sin redirigir la anterior. Sólo R puede reemplazar el borrador actual, aun incompleto. Cerrar como reemplazada y abrir una única sucesora sin alterar la publicación vigente ni la referencia. Devolver ReciboRelevo histórico y estable en la sustitución. Consultar la versión vigente aparte. Motivo significativo obligatorio. |
| RN16 | Vigente | Backend y operación | Ofrecer sólo revisión aprobada, publicada y disponible. Reserva o cierre dejan estado mínimo sin acción de oferta. Ante duda o baja discordante frenar la oferta y conciliar. |
| RN23 | Acotada | Backend y operación | Ficha, mapa, QR, preparación y descarga requieren elegibilidad. En recuperación y antes de habilitar, releer en el primario versión, permisos y disponibilidad. Ante cambio caducar y omitir texto y URL. Ante incertidumbre, bloquear salida. Habilitada también caduca. GET proyecta caducada sin escritura. El reintento de copia nunca restaura material vencido. Comparar la versión comercial capturada y la revisión pública. Revalidar permisos y canal incluso sin cambio de contador. E04_06 usa la versión propia de preparación. Al repetir E04_04, una preparación que dejó de estar preparada o vigente produce 409 sin material. Probar revocación y vencimiento de precisión por separado. Tras restaurar probar ambas proyecciones de AC7 mediante PR46 antes de aceptar B94. |
| RN28 | Manual | Responsables del piloto | Custodiar sólo muestras reconstruidas sin identificadores ni combinaciones que revelen compradores. Registrar custodio, acceso por función y retiro comprobado. Sin evidencia no cerrar B17. CRM diferido a B44 con D06 completa. |
| RN31 | Postergada | ZEN inactivo | Modelo inactivo en API y trabajador. No hay cruce de interesados ni explicación de coincidencias. B79 sigue diferida. |
| RN33 | Postergada | ZEN inactivo | Modelo inactivo. Sin novedades, avisos ni marcas por rebaja o reingreso. B80 sigue diferida. |
| RN42 | Acotada | Persistencia interna | Registrar la actividad de negocio junto al comando, fecha, actor y recurso cuando corresponda. Las comparaciones en sombra no producen actividad comercial. Un clic no constituye un negocio. Al descartar sin revisión registrar actividad de oferta y comando sin fila de publicacion. En descarte sin revisión exigir constancia externa por agencia, persona y clave de comando. Conservar el motivo fuera de actividad y telemetría. En reemplazo registrar una actividad de revisión. En B94 conciliar el folio OP-D con un comando y una actividad, sin repetir el efecto. En el relevo, la actividad enlaza v2 con el comando de la oferta. Rechazar motivos vacíos antes de escribir. |
| RN46 | Acotada | Backend y operación | NGINX, web, API y trabajador separados en Docker, PostgreSQL con PostGIS privado. RN08 local con lote compatible por agencia y réplica. Sin acceso del navegador al motor ni a SQL. |
| RN47 | Vigente | Backend y operación | Detener ante cruce de agencias, dato privado, precio incorrecto u oferta retirada difundida. Conservar incidente. Exigir candidata y evidencia de ocho críticos, 43 pruebas y 18 evaluaciones. Sin B94 conciliado o con discrepancias no avanzar. Cotejar actas independientes para versión y ambos lotes. Nunca inferir firmas. Controlar vigencia del paquete, trazas de PR46 y coincidencia literal de RN08 antes de aceptar B57. |
| RN48 | Acotada | Backend y operación | Conciliar con ET_01 antes de reintentar con igual clave e intención. Restaurar SQL, archivos, permisos, trabajos y RN08 en conjunto. Contrastar pérdida, paso a manual y tiempo de recuperación contra metas acordadas. La intención incluye ruta y cuerpo válido. Cambiar oferta con la misma clave y autor en una agencia da 409. Conciliar sin repetir el efecto. Para E02_13, E05_02 y E04_04 confirmados, conservar recurso_id, codigo y version_resultado originales. Revalidar contenido incluso al repetir. El catálogo de ET_01 sólo admite las mutaciones HTTP activas. Conciliar OP_P_ALTA y OP_P_BAJA por vía interna. Repetir el relevo devuelve su recibo inicial. |
| RN49 | Vigente | Backend y operación | Original privado. Identidad inmutable por agencia, revisión de origen y archivo. Una revocación corta toda descarga nueva del archivo, incluso tras recuperación. Para reautorizar, cargar otro archivo. No se recuperan copias previas. La revisión de asociación puede diferir del origen dentro de la misma oferta. |
| RN50 | Manual | Responsables del piloto | B57 requiere B94 y B60b. B59 exige D08 y D12. Tras acordar D10, dos firmas D17 distintas y vigentes. B61 verifica alcance, versión y lotes contra actas externas. Cualquier cambio exige repetir evidencia y renovar actas antes de B63. Tráfico de producción reservado a D18. Comparar las cinco claves de acta normalizadas. Ningún carácter invisible acredita una firma. Bloquear B61 si los folios carecen de contenido o coinciden. Usar formato de folio S6. Comparar versiones y lotes con mayúsculas y minúsculas exactas. |

## API y permisos

| ID | Sprint | Perfiles | Método y ruta | Entrada → salida | Condición |
| --- | --- | --- | --- | --- | --- |
| ET_01 | R03 | R O S P | GET /api/v1/agencias/{agenciaId}/comandos/{clave} | - → 200 Resultado | Sólo autor autenticado y autorizado para el recurso original. Ausencia no prueba que falló la operación. Reintentar con la misma clave. En suspensión sólo P concilia sus comandos E01_02 y E01_03 de esa agencia, sin datos comerciales. En confirmado de E02_13 y E05_02 exigir ID, versión y código 200. En E04_04 confirmado exigir ID y versión de la preparación y código 201. En pendiente pueden faltar. Aceptar sólo el operationId exacto entre las 24 mutaciones HTTP. E02_12 confirmado exige ID de oferta, versión y 200. OP-P se concilia en privado, fuera de esta ruta. |


## Modelo de datos

[Modelo completo](../datos/Modelo.md) · [Relaciones](../datos/Relaciones.csv) · [Contrato OpenAPI](../api/openapi.json)

### comando

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| persona_id | uuid | No | FK | Autor autenticado. |
| clave | uuid | No |  | Clave del cliente. Con agencia_id y persona_id identifica la intención y el respaldo OP-D. |
| operacion | text | No |  | Identificador literal de una de 24 mutaciones HTTP o de OP_P_ALTA u OP_P_BAJA para uso interno. |
| firma | text | No |  | Identidad de operación, destino, versión e intención validada. Incluir ruta HTTP o destino interno de OP-P. |
| estado | text | No |  | pendiente, confirmado o rechazado. |
| recurso_id | uuid | Sí |  | En E02_12 y E02_13 identificar oferta. En E05_02 reserva y en E04_04 preparación. En OP-P identificar permiso. |
| codigo | integer | Sí |  | Al confirmar E02_12, E02_13 o E05_02 exigir 200. En E04_04 exigir 201. OP-P registra confirmación interna sin código HTTP. |
| version_resultado | bigint | Sí |  | Al confirmar E02_12, E02_13, E05_02 u OP-P exigir versión resultante de oferta. En E04_04 versión inicial de preparación. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |
| politicas | jsonb | Sí |  | Sólo la decisión activa RN08 cuando corresponde, con versión y motivo. Sin hechos privados ni ejecuciones en sombra. |

### trabajo

| Atributo | Tipo | Nulo | Clave | Uso |
| --- | --- | --- | --- | --- |
| agencia_id | uuid | No | PK FK | Límite de propiedad. Se resuelve desde la solicitud autorizada. |
| id | uuid | No | PK  | Identificador estable interno asignado por el servicio. |
| comando_id | uuid | No | FK | Operación que generó la tarea. |
| tipo | text | No |  | Únicamente preparar_copia. No generar tareas de CRM, portales o planilla. |
| recurso_id | uuid | No |  | Archivo de la misma agencia verificado por el trabajador. No aceptar otros tipos de recurso. |
| estado | text | No |  | pendiente, procesando, completo o revision. |
| intentos | integer | No |  | Número de concesión creciente. Inicia en cero y aumenta en cada adquisición, incluso tras una expiración. |
| disponible_en | timestamptz | No |  | Fecha del próximo intento o vencimiento de la concesión si está procesando. |
| creado_en | timestamptz | No |  | Instante de alta asignado por el servidor. |


## Relaciones de salida

| Tabla | Campos | Destino | Referencia |
| --- | --- | --- | --- |
| comando | agencia_id | agencia | id |
| comando | persona_id | persona | id |
| trabajo | agencia_id | agencia | id |
| trabajo | agencia_id, comando_id | comando | agencia_id, id |


## Estados y recorrido


[Mermaid editable](../diagramas/ET.mmd) · [Gráfico](../diagramas/ET.svg)

```mermaid
flowchart TD
  A["Carga validada"] --> B["Archivo y tarea en una transacción"]
  B --> C["Reclamar con intento creciente"]
  C --> D{"Intento vigente y copia válida"}
  D -->|Sí| E["Confirmar una copia privada"]
  D -->|No| F["Rechazar confirmación antigua y conciliar"]
  F --> G{"Admite reintento"}
  G -->|Sí| C
  G -->|No| H["Revisión humana"]
```



## Trabajo propio y compartido

Se imputa el esfuerzo una vez al titular de la tarea. Ver los [tres criterios de cada tarea](../Backlog.md).

| Trabajo | Titular | Sprint | P | Horas | Criterio de S6 |
| --- | --- | --- | --- | --- | --- |
| B01 · Decidir las once referencias | E02 | R01 | P0 | 17 | Clasificar las once referencias como verificadas para revisión u ocultas con motivo. Exigir fuente y fecha. Las 188 ha siguen ocultas ante duda. |
| B02 · Aislar las muestras | E04 | R01 | P0 | 10 | Separar ejemplos sintéticos de material de cartera. Sin conexión, las rutas de muestra no reaparecen ni sustituyen al catálogo. |
| B06 · Bloquear fichas ocultas | E02 | R02 | P0 | 16 | Una ocultación bloquea las vías de oferta y descarga controladas incluso desde una selección previa. Conservar gestión autorizada. |
| B07 · Frenar ofertas cerradas | E04 | R02 | P0 | 16 | Una reserva o cierre impide preparar y copiar. En el enlace visible sólo permanece el antecedente mínimo, sin monto privado. |
| B09 · Aceptar la contención inicial | ET | R02 | P0 | 18 | Exigir resultado, entrada, versión y constancia por los ocho críticos antes de B10. Los supuestos no son evidencia de contención. Bloquear estimaciones con ID, sprint u horas inválidas. Identificar la versión documental vigente. |
| B10 · Arrancar los servicios en Docker | ET | R02 | P0 | 27 | Verificar separación de NGINX, web, API y base privada. La autorización de cambios sensibles sigue siendo humana. |
| B12 · Ensayar el esquema de datos | ET | R02 | P0 | 24 | Cotejar 20 tablas, 209 campos, 59 relaciones y seis índices parciales. Probar integridad de archivo.revision_origen_id y persistencia del corte de acceso. Preparar el conjunto aislado de PR36 con una revisión histórica aprobada y un borrador. Verificar índice parcial y origen distinto de asociación. Ensayar estado reemplazada y unicidad del borrador durante el relevo. Cotejar el vínculo entre relevo, actividad y sucesora. Probar reconstrucción tras v4. |
| B11 · Separar la API del frontend | ET | R03 | P0 | 26 | Comprobar el recorrido por NGINX. Una API no disponible no habilita contenido simulado ni expone la base al navegador. Diferenciar respuesta de alta, confirmación y vista activa en OpenAPI. Probar Z01–09. Limitar Resultado a comandos HTTP definidos. Exigir texto significativo. Validar la respuesta condicional de relevo. |
| B13 · Acordar roles y casos de referencia | E01 | R03 | P1 | 12 | Acordar acciones por rol y dos agencias, alcance anónimo, custodio y retiro por conjunto. Sin aval, sólo casos ficticios y privilegios denegados. Documentar custodia de muestras y cambio de perfil de Activa a Activa. Delimitar las excepciones de plataforma, invitación e identidad. P no opera la cartera. |
| B83 · Automatizar entregas y reversión | ET | R03 | P0 | 28 | Registrar versión y vuelta a la última entrega sana. Tras incorporar RN08, incluir su manifiesto en la misma verificación. |
| B84 · Limitar conexiones y separar capacidad | ET | R03 | P0 | 27 | Verificar capacidad reservada de escritura y operación. Documentar el pico de conexiones y el margen real sin inventar cupos. |
| B85 · Instrumentar rutas y estado de las réplicas | ET | R03 | P0 | 27 | Correlacionar eventos por código opaco. Revisar que diagnóstico y trazas excluyan compradores, mensajes y coordenadas privadas. |
| B14 · Configurar dos agencias de ensayo | E01 | R04 | P1 | 20 | Preparar nombre, dirección propia y canal institucional de ensayo por agencia. Repetir C-01 en dos agencias sin cruce. Reservar la dedicación diaria indicada en Agenda de S6. Incluir recuperación de A suspendida, sin exponer su marca a P mediante E01_04. P sólo ve la proyección mínima. Rechazar vista ampliada suspendida. |
| B15 · Entrar al panel con Clerk | E01 | R04 | P0 | 29 | Tras autorización técnica, demostrar que sesión Clerk sin vínculo activo no abre el panel. Probar invitación aceptada pendiente y revocación. |
| B16 · Autorizar en la API por agencia | E01 | R04 | P0 | 27 | Traducir reactivación a activar y denegación a revocar. Rechazar origen incompatible. Revocada exige nueva invitación. Proteger al último R aun con concurrencia. Aplicar perfil con motivo y versión. Proteger al último R incluso ante dos degradaciones. P lee sólo ID, estado y versión. En suspensión limitar a E01_03/04 y ET_01 propios de administración. 400 si el motivo sólo contiene blancos. Validar E01_04 por estado y perfil antes y después de reactivar. Ensayar con aviso simulado el bloqueo de reactivación y el límite de facultades de P. Integrar la baja en R08. |
| B17 · Probar el aislamiento de forma continua | E01 | R04 | P0 | 11 | Verificar PR01 y PR02, dos agencias y último responsable. Repetir AC1 al integrar cada recurso. Cero accesos de CRM o avisos. Reservar la dedicación diaria indicada en Agenda de S6. Sin custodio, alcance y retiro comprobado de las muestras no aceptar. Ejecutar AC5 y PR02. AC4 pierde respuesta, concilia por clave y reactiva con versión tras verificar responsable y permisos. Mantener B operativa. Preparar E01_01 en dos agencias para AC9 de R08. |
| B18 · Crear un inmueble y su primera oferta | E02 | R04 | P1 | 30 | Permitir alta de los seis tipos. Loteo sólo agrupador sin oferta propia. Local y departamento admiten borrador privado. Probar tipo desconocido y prohibición de publicación. Permitir oferta inicialmente sin revisión. Especificar su referencia ocupada y el descarte integrado en R08. Definir respaldo externo por agencia, autor y clave para descarte sin revisión. Resolver persona_id en sesión y cotejarlo con E01_01. |
| B21 · Detectar ediciones simultáneas | E02 | R05 | P1 | 14 | Dos cambios concurrentes no sustituyen la versión difundida. Corregir precio, zona o fotos obliga a revisar nuevamente. Simular relevo v2 → v3 sin alterar v1. R08 integra E02_12. Distinguir el recibo histórico del estado editable. Usar ejemplo de contrato hasta B29. |
| B22 · Separar punto privado y zona pública | E03 | R05 | P1 | 27 | Separar zona de punto privado. Registrar en primario el permiso preciso por agencia, revisión y entrada mediante OP-P. Probar ausencia, vigencia, baja y vencimiento. Diseñar la barrera E02_13 para R08. No mover una entrada respaldada en la misma revisión. Registrar OP_P_ALTA con identidad canónica y conciliar el mismo comando sin ruta pública. |
| B23 · Verificar la entrada real | E03 | R05 | P0 | 19 | R confirma entrada. Distinguir 400, 403, 409 y 422. Con el mismo cuerpo y permiso vigente dar 200 sin llegada si está desactivada. Ensayar contrato en R05, barrera en R08 y lecturas en R09. O y S escalan. Probar nueva revisión sin arrastre del permiso. |
| B75 · Empaquetar ZEN en la API y el trabajador | ET | R06 | P0 | 23 | Comprobar localmente el mismo paquete RN08 en API y trabajador. Mantener RN31 y RN33 sin ejecución. |
| B76 · Aislar y versionar las decisiones | ET | R06 | P0 | 23 | Separar error estructural 400, tipo válido no difundible 422 al escribir y dependencia de política no disponible 503. Persistir sólo huella, versión y códigos. Exigir validación de salida y cotejo literal de los códigos, lotes y versiones de ambas agencias. |
| B77 · Modelar mínimos por tipo en RN08 | E02 | R06 | P0 | 22 | Validar Entrada y Salida de RN08-S2.1. Z05 pide cubierta aun con foto, Z06 admite texto, Z08 lista fracción y ofrecida, Z09 sólo ofrecida. Ensayar 9 × 2 por agencia. |
| B78 · Ensayar fallas y reversión del paquete | ET | R06 | P0 | 16 | Ante error de RN08, bloquear exhibición dependiente. Probar reversión a lote sano sin impedir ocultar, rechazar o retirar con controles propios. Preparar en adaptador los cuatro escenarios de PR22. Completar con E02_13 en R08. |
| B87 · Reclamar trabajos pendientes en forma atómica | ET | R06 | P0 | 30 | Un único trabajo de copia por intención y revisión. Un intento vencido no confirma. Registrar efecto y comando juntos. |
| B86 · Preparar almacenamiento privado de objetos | E07 | R07 | P0 | 29 | E07_01 exige X-Revision-Id. Validar borrador, agencia y oferta. Repetir clave y contenido no duplica. Otra revisión con la misma clave da 409. Distinguir revisión de origen y de destino sin alterar la histórica de PR36. |
| B88 · Preparar derivados en segundo plano | E07 | R07 | P1 | 21 | Confirmar sólo el intento vigente, sin baja, de la revisión de origen. Si R revocó en Pendiente, el intento actual y el vencido quedan sin efecto. Una copia y varios destinos de la misma oferta. Verificar ambos permisos al revocar. |
| B26 · Preparar fotos y portada | E07 | R07 | P1 | 26 | Vincular dos revisiones de una oferta al mismo archivo. Rechazar cruce de oferta o agencia. Revocar afecta a ambas. No confundir listo con autorizado. PR36 usa la histórica y el único borrador precargados en B12. Asociar la foto histórica al borrador. PR21 completa en R08 y PR39 en R09. Rechazar evidencia vacía o de blancos en E07_05. |
| B27 · Restringir la descarga de archivos | E07 | R07 | P0 | 30 | Comprobar acceso en adaptador y anulación pendiente. PR14 y PR39 verifican descarga anterior mediante E04_03 en R09. |
| B28 · Revisar la vista previa | E02 | R08 | P1 | 28 | Entregar previa con faltantes sin ficha, texto sin foto cuando proceda y bloqueo de casa por ha. La validación no equivale a rechazo editorial. Esta entrega habilita B29 sin esperar PR21 completo. |
| B29 · Publicar una versión aprobada | E02 | R08 | P0 | 28 | Completar PR21 con dos revisiones y una foto, autorización, RN08 y barrera de aprobación. Rechazo sin ZEN. Validar evidencia, versión comercial y permiso de precisión. Habilitar B32 sin exigir PR22. HTTP público en R09. Integrar reemplazar_borrador por R en AC6. Verificar máximo RN32 y aprobación tras barrera. AC6 verifica recibo de v3 tras v4 y motivo legible. PR22 prueba rechazo de exacta con barrera al restablecer ZEN. |
| B30 · Reservar y liberar | E05 | R08 | P0 | 25 | Sólo publicada disponible admite reserva por R u O. Ocultar no libera. En oculta reservada, R puede liberar o consumir al cerrar. No retirar con reserva. En R08 comprobar internamente el estado mínimo. PR40 abre el enlace real en R09. Probar PR06 con otra ruta válida. PR05 verifica carrera aquí y se completa en B32. No exigir E02_13 para habilitar B31. Confirmación E05_02 con ID de reserva, código y versión. |
| B32 · Retirar la publicación | E02 | R08 | P0 | 13 | Retirar o proteger sin ZEN. Resolver la reserva antes de retirar. Probar descarte sin revisión y con borrador, registro externo y clave única. Completar PR22 y liberación en Oculta de PR05. Cerrar R08 con PR21 y PR22. HTTP en B89. OP-P baja con sucesora enviada prevalece. AC9 obtiene persona_id por E01_01 y concilia el resultado completo. Ejecutar OP_P_BAJA en suspensión con R activo. Reconciliar antes de reactivar. Verificar 422 bajo barrera y motivo invisible 400. |
| B33 · Abrir una ficha con marca propia | E04 | R09 | P1 | 28 | Completar PR03, PR04 y PR08 sobre E04_01/02. Contrastar versión, protección, reserva, cierre, 404 oculta y 410 retirada. Cerrar la lectura pública de reservas, cierres y reofertas de B30/B31 con PR40 en B89. Comprobar corte al vencer o revocar precisión y continuidad de B tras suspensión de A. PR08 sólo consulta catálogo, QR, ficha y descarga pública. Verificar corte con sucesora enviada. PR03 comprueba baja en suspensión y aislamiento tras reactivar. PR11 excluye una oferta heredada con exceso. |
| B34 · Filtrar el catálogo | E04 | R09 | P1 | 28 | 400 ante tope sin moneda, superficie sin clase, rango invertido o exclusivo sin mínimo. Probar doble tope y sin conversión. Excluir casas por ha. Filtrar casas por total sólo con precio total informado. Mantener paridad de resultados. En PR11 excluir total fuera de rango sin alterar la comparación exacta. Incluir E02_13 en PR11. Mostrar dato heredado fuera de rango da 422 sin exposición. |
| B36 · Conservar QR e impresión existentes | E04 | R09 | P1 | 11 | Impresión de navegador sólo desde oferta elegible. El QR no redirige a la reoferta. Una retirada bloquea una impresión comercial nueva. |
| B89 · Demostrar acceso puntual y vigencia del QR | E04 | R09 | P0 | 21 | Cerrar pruebas públicas diferidas de B27, B29 y B32 mediante PR03/04/08/14/39/40. Conservar enlaces previos y evidencia de descarga tras revocar. Repetir en B57. Adjuntar PR40 con 410 retirado, 404 oculto, estados mínimos y reoferta. Incluir PR08 y repetir en B57. Completar PR08 con descarga E04_03. Posponer la preparación comercial a R10. |
| B91 · Controlar presión por agencia y ruta | ET | R10 | P0 | 27 | Una agencia saturada no agota el margen para bloquear una oferta ni impide operar a la otra. Conservar evidencia del ensayo. |
| B37 · Armar la respuesta | E04 | R10 | P1 | 27 | Vista previa completa con texto y url. El saludo de catálogo es sólo local y queda fuera del cuerpo y de las trazas. El 201 no detiene el reloj. Caducar también una respuesta ya habilitada. Releer nunca entrega contenido previo tras invalidación. Capturar version_comercial y revisión pública. Un cambio de borrador aislado conserva la respuesta. 201 sólo preparada. Repetir la clave tras invalidación da 409 sin material. Texto significativo de hasta 2.000 caracteres. Definir proyección reproducible sin guardar datos del comprador. |
| B38 · Comprobar vigencia al salir | E04 | R10 | P0 | 25 | Releer antes de recuperar o copiar. PR10 usa versión 12, comercial 7 y borrador sin cambio público. Cambio comercial, de derechos, estado o precisión invalida. GET 200 caducada y copia 409 aun con clave anterior, sin material. Cancelar sin contenido. Medir hasta la primera habilitación correcta. PR10 separa vencimiento, baja OP-P y pérdida del 201. Verificar ET_01 y ambas claves. PR10 compara texto y URL exactos, alta con clave nueva y extremos 2.000 y 2.001. Conservar los dos estados iniciales de AC7 para PR46. |
| B39 · Demostrar el circuito comercial | E04 | R11 | P1 | 22 | Recorrer campo, casa y lote individual en dos teléfonos. Los tres ejemplos no cuentan automáticamente como los doce pares de B63. |
| B81 · Revalidar trabajos y cambios de versión | ET | R11 | P0 | 18 | Simular revocación de pendiente y vencer la concesión. Tanto el intento demorado como el sustituido deben fallar. Al revertir RN08 no usar una decisión vieja. |
| B82 · Comparar resultados en modo sombra | ET | R11 | P0 | 15 | Comparar las 18 filas con el lote asignado y la candidata. API y trabajador deben coincidir. Sombra sin escrituras comerciales. Toda diferencia bloquea B59. |
| B48 · Recuperar tareas sin repetir efectos | ET | R11 | P0 | 16 | Reclamar tras vencimiento y conservar un solo efecto válido. Dejar a conciliación los resultados inciertos, sin crear otra intención. |
| B54 · Restaurar base y archivos | ET | R11 | P0 | 29 | Acordar umbrales antes de aceptar el ensayo. Restaurar base y versiones de objetos aisladas. Medir pérdida y tiempo, cotejar permisos y diferencias. |
| B55 · Simular fallos parciales | ET | R12 | P0 | 29 | Cronometrar retorno manual y recuperación. Una reserva incierta se consulta por ET_01 antes de repetir con igual clave. Sin confirmación no ofrecer. |
| B92 · Crear paneles y alertas operativas | ET | R12 | P0 | 24 | Adjuntar ficha de carga D02 para B93 con umbrales por ruta, canal, guardia y evidencia. Medir p50/p95/p99, CPU, errores, espera, filas, bytes, edad, intentos, pérdida de concesión y última restauración. |
| B93 · Ensayar saturación y recuperación de colas | ET | R12 | P0 | 30 | Exigir ficha de carga D02 aprobada antes de medir. Probar aislamiento de cupos, latencia de baja en A, lectura de B, 429/503, reintentos con límite y recuperación de cola. Sin límites registrar pendiente. |
| B94 · Verificar una recuperación integral del piloto | ET | R12 | P0 | 28 | Medir contra tres límites D08 y conciliar copias, cola y versión RN08, revocaciones y barreras de ubicación con el registro posterior al respaldo. Ante duda mantener aislamiento y bloquear B57. PR46 sólo acredita recuperación. Asociar resultado y D08 a la misma versión de B59. Restituir y conciliar también bajas y vencimientos de permiso_precision antes de reabrir. PR46 coteja OP-D con folio, clave, comando y una actividad sin publicación ficticia. Toda discrepancia bloquea B57. Repetir AC7 con E04_05 y E04_06 tras restaurar. Adjuntar constancias de caducidad y copias denegadas por estado inicial. |
| B60b · Ensayar operación y vuelta al circuito manual | E09 | R13 | P1 | 12 | Tras B56 repetir alta, cambio, baja y retorno en dos canales simulados. Un comprobante faltante queda pendiente. Adjuntar AC3 antes de B57. Reservar la dedicación diaria indicada en Agenda de S6. AC3 acredita sólo once referencias, dos canales y vuelta manual. |
| B57 · Regresión del piloto de respuestas | ET | R13 | P0 | 29 | Misma candidata en los ocho críticos, A01–A10, 43 casos con AC3 y 18 evaluaciones RN08. Exigir B94 conciliado y evidencia de las 49 operaciones. Bloquear diferencias. Adjuntar resultados PR40, AC5, PR22 y PR10 ampliados. AC3 sólo prueba retorno manual. Diferenciar comprobaciones del libro y de disponibilidad. Repetir PR21, PR05 y PR06. Filtrar por participación funcional o API y cubrir AC1 por separado. Repetir AC6, AC9 con E01, PR08, PR10, PR11, PR22 y PR46. Adjuntar pruebas de folios S5. Sumar F01–09, N06 y S5-A01. Comprobar 270 controles locales, PR46 completo y fuente S6. Exigir JSON válido y coincidencia literal de lotes y códigos. |
| B59 · Aceptar la candidata del piloto acotado | ET | R13 | P0 | 31 | Acta única por candidata con B57/B94 y retorno B60b. Conciliar D08 y lote D12 por agencia en API y trabajador. Cambiar candidata invalida el cierre anterior. Cotejar Actas D12 y B59 contra versión y ambos lotes. Cualquier diferencia exige regresión y actas nuevas. Verificar expediente, versión y claves de las actas disponibles antes de firmar. Revisar cinco folios y contraste literal de versión y lotes del manifiesto. |
| B61 · Autorizar el ensayo con Romero | ET | R13 | P1 | 19 | Exigir soporte y fechas, D10 cerrado antes de firmar, B59 y B60b aceptados y dos referencias D17 de Romero y titular para la candidata vigente. Sin ellas no iniciar B63. Cotejar las cinco filas de Actas y dos firmas normalizadas distintas. Definir jornadas y horas en D10 antes de las firmas. Revisar disponibilidad. Acordar en D10 el reloj local, segundos y orden entre rondas antes de D17. Rechazar firmas invisibles o equivalentes, incluso si coinciden entre hojas. Controlar firmas distinguibles y cotejar resultados originales por agencia. Detener ante diferencia real. |
| B63 · Comparar doce respuestas | E04 | R14 | P1 | 25 | Doce códigos únicos, cuatro por tipo y alternancia. Durante diez días hábiles registrar ambos métodos por intento, tiempos positivos, referencias, errores y minutos incluso fallidos. Un incidente crítico detiene la prueba. Jornadas distintas con evidencia. Registrar fecha, inicio y fin. Comprobar segundos y referencias normalizadas, sustituciones y repeticiones. Por código, comparar inicio con todos los fines previos. Una inversión o un solape invalida. Admitir igualdad. Verificar Casos T y Jornadas J. Exigir constancia y motivos con contenido real. Rechazar folios ajenos al formato S6 y constancias o motivos sin letra ni cifra admitida. |
| B64 · Decidir la continuidad | E09 | R14 | P1 | 18 | Con B63 aceptado, cotejar intentos, doce pares y días. Anotar por separado alta, abono y soporte. Decidir con Romero después del corte. Sin evidencia suficiente diferir el dictamen. Verificar al menos diez días hábiles completos coincidentes con la bitácora y las fechas de los intentos. Sin evidencia no decidir favorablemente. Bloquear si hay cronología inválida. Cotejar Y32, Y33, Y35, Y45 y Y47–Y50. No evaluar ante colisión de claves, evidencia vacía o firmas sin cotejo. Revisar exclusiones y actas vigentes antes de decidir. Sin evidencia suficiente no concluir. |

## Pruebas de aceptación

| Caso | Sprint | Preparación | Resultado |
| --- | --- | --- | --- |
| PR06 · Confirmación perdida | R08 | Perder la respuesta tras reservar. Conciliar por ET_01 y repetir con misma clave, ruta, versión y confirmado verdadero. Con el mismo actor y agencia, reutilizar clave y cuerpo sobre otra oferta válida y disponible de igual versión. Probar falso y campo extra con claves nuevas. Consultar también la confirmación mínima. | Recuperar el mismo ID sin repetir el efecto. Segunda ruta válida da 409 y queda libre. Cuerpo inválido da 400 sin escritura. ET_01 identifica la reserva, el 200 y la versión de oferta resultante. |
| PR10 · Reserva durante la respuesta | R10 | Preparar con oferta versión 12, comercial 7. Editar sólo borrador. Releer antes y después de copiar. Por separado publicar otro precio, reservar, revocar imagen, proteger o esperar vencimiento. Reintentar la copia con clave previa y nueva. Separar baja OP-P con sucesora enviada y expiración del permiso. Perder el 201, conciliar y repetir el alta antes y después de invalidar. Comparar texto y URL al habilitar. Probar límites y una nueva clave de alta con versión comercial actual. | Borrador aislado conserva comercial 7 y contenido elegible. Ante invalidación, GET propio 200 caducada sin texto ni url y copia 409 sin contenido con ambas claves. Exigir nueva preparación y sumar correcciones. Reservada no admite preparar. ET_01 identifica la preparación y su versión inicial. Reintento vigente aún preparada da 201 y mismo ID. Caducada da 409 sin material, aun con la clave original. 2.000 válidos, blancos o 2.001 rechazados. Salida idéntica o bloqueo. Una alta nueva sólo si es elegible. |
| PR20 · Política aislada | R11 | Agencias A y B comparten una referencia. Alternar contextos en la misma conexión y revocar el vínculo en A. | Se deniega la consulta en A. B sólo usa su lote asignado. |
| PR22 · Denegación y salida segura | R08 | R con versión vigente y RN08 ilegible. Una oculta para mostrar, tres publicadas independientes sin reserva para ocultar, retirar y proteger ubicación. Sin barrera previa. Agregar una exacta con reserva y sucesora enviada antes de la caída. Revocar OP-P y repetir la intención. Repetir en A suspendida. En otro caso restaurar ZEN e intentar aprobar v2 exacta enviada, con permiso propio y barrera de v1. | Mostrar da 503 y sigue oculta. Las otras tres dan 200 sin llamar a ZEN y quedan oculta, retirada y oculta con barrera. Comparar versiones y traza. Corte sin ZEN, una barrera, reserva intacta y sucesora aún en decisión. No confundir con descarte. Una baja por intención. R inactivo no opera. Aprobar v2 exacta da 422. Reserva, contadores y barrera intactos. |
| PR30 · Modo sombra | R11 | Comparar en sombra los casos de RN08 para ambas agencias con versión registrada. Introducir una discrepancia controlada. | Registrar diferencia técnica sin actividad comercial. Resolverla antes de D12. No ejecutar RN31 ni RN33. |
| PR32 · Promoción y reversión | R08 | Interrumpir la promoción del lote RN08 y verificar retorno. Probar adaptador en R06 y confirmar con API en R08. | Paquete RN08 incompatible. Detener promoción y volver al lote anterior. Repetir con los otros modelos al reincorporarlos. |
| PR33 · Entrega defectuosa | R03 | Versión candidata y anterior estable Inyectar fallo de contrato o lote al promover | El tráfico se mantiene en la versión sana y se documenta reversión |
| PR34 · Reutilización de conexión | R04 | Usar un recurso real de prueba homónimo en A y B. Reutilizar conexión, revocar en A y consultar ambos perfiles y recursos. | Denegar el recurso de A tras revocar. Conservar el de B sin contaminación del ámbito. |
| PR35 · Exportador fuera de servicio | R12 | Desconectar el colector durante una escritura y revisar por clave. El panel comercial está fuera de alcance. | Detener el exportador y verificar escritura con ET_01. Sin datos personales ni efectos duplicados. Repetir con el panel y Loki al incorporarlos. |
| PR36 · Original y copia | R07 | Precargar aprobada histórica con foto autorizada y un único borrador de la misma oferta. Asociar esa foto al borrador. En otra carga usar X-Revision-Id, interrumpir y repetir, omitir cabecera, probar ajena y clave con intención distinta. | 400 si falta cabecera. Rechazo sin efectos si es ajena. 409 al cambiar intención. Un origen y una copia privada, ninguna exposición del original. Conciliar huérfanos y comprobar límites de asociación. No modificar la histórica. Completar flujo real en PR21. |
| PR37 · Atomicidad | R08 | Abortar una carga antes de confirmar la tarea de copia. Repetir la prueba con la aprobación y su actividad. | Abortar la transacción que registra una carga y su tarea de copia. Repetir con éxito una sola vez. Verificar también la atomicidad de publicación y actividad. |
| PR38 · Concesión vencida | R11 | Vencer la concesión de un derivado y reclamarlo de nuevo. Intentar completar primero con el intento vencido. | Reclamar dos veces el trabajo de una imagen tras vencer la concesión. El primer intento no confirma y queda una sola copia. |
| PR39 · Revocación durante procesamiento | R09 | Pausar copia en Pendiente. R revoca con evidencia. Reanudar intento y simular confirmación vencida. Repetir con archivo autorizado usado en dos revisiones. | Ambos intentos pierden la confirmación. Estado Revocado terminal. Ningún enlace sirve imagen, incluso el anterior. Mantener sólo texto elegible. |
| PR43 · Agencia saturada | R10 | El cupo de búsquedas de A está agotado Consultar en B y reservar o retirar en A | Se controla el exceso con 429. La capacidad reservada permite las escrituras habilitadas y la lectura en B |
| PR44 · Guardia y métricas | R12 | Se conoce la línea base Atrasar la cola y agotar conexiones de lectura de prueba | Se correlaciona el incidente, se activa la alerta y se acredita la recuperación sin exponer datos del usuario |
| PR45 · Carga interrumpida | R12 | Exigir ficha D02 vigente y alertas B92. Saturar cargas de A, ocultar en A, consultar en B, interrumpir trabajador y recuperar concesión. | Comparar tiempos con ficha. 429 por cupo y 503 ante dependencia indispensable. La baja conserva capacidad. Un intento vencido no confirma. Guardar métricas antes, durante y después. |
| PR46 · Restauración conjunta | R12 | Restaurar copia previa a revocación y protección de acceso. Conciliar registro de bajas posterior, archivos, permisos, cola y manifiesto. Medir tres umbrales D08. Recuperar desde antes de una baja OP-P y un descarte OP-D. Probar ausencia de folio y duplicación. Repetir AC7 tras la recuperación con una preparada y una habilitada. Leer y copiar como autor vigente con clave anterior y nueva cuando proceda. | Antes de abrir, verificar que no aparecen copias revocadas, ubicaciones protegidas ni versiones inconsistentes. Sin registro suficiente o metas aprobadas no cerrar B94. Baja y barrera conservadas, folio único con comando y actividad, sin publicación de descarte. Bloquear B57 si hay diferencia. Ambos GET 200 caducada, sin material. Copiar da 409 sin texto con clave previa de la habilitada y claves nuevas. Dos constancias obligatorias. |
| AC1 · Acceso a funciones aplazadas | R04 | Verificar que las 31 operaciones excluidas y las tareas aplazadas estén fuera de servicio incluso por acceso directo. Repetir al integrar y en R13. | Probar accesos directos y tareas de seguimiento, importación, avisos y video. No se aceptan, ni se guardan contactos ni se envían mensajes. |
| AC2 · Salida sin pedido | R10 | Intentar por separado pedido, destinatario, canal y saludo en copia y cancelación. Probar una salida habilitada válida y otra cancelada. | 400 para campos adicionales. Copiar sólo con texto y enlace tras releer. Cancelar omite ambos. Sin saludo en red ni trazas y sin emitir contacto. |
| AC3 · Planilla y canal manual | R13 | Ensayar alta, cambio, baja y retorno con once referencias y dos canales de prueba. Una baja sin evidencia permanece pendiente. | Verificar once referencias en dos canales de prueba. Identificar titular, suplente, plazo y evidencia de cada baja. Una sin constancia sigue pendiente. Volver sin reactivar ofertas. |
| AC4 · Crear, configurar y suspender | R04 | P crea A con primer R y repite alta. R edita marca. P lee estado, suspende y pierde la respuesta. Conciliar con ET_01. Recuperar versión con E01_04. Probar versión vieja, controles incompletos y reactivación válida. Contrastar B. Probar motivo con espacios. Repetir E01_04 con P y miembros en ambos estados. Simular aviso de baja pendiente en A suspendida. | Sin duplicación. P sólo lee ID, estado y versión. A sin comercio ni acceso público, B operativa. 409 por versión vieja, 422 si faltan controles. Tras verificarlos, reactivar 200. Sin acceso de P a cartera. Repetir vía pública en PR03. Sólo blancos da 400. Sólo estado mínimo para P. Con suspensión, sin vista amplia para ningún perfil. Aviso no conciliado da 422 y comprobación incierta 503. Sin lectura comercial de P. |
| AC6 · Inventario y tipos no publicables | R08 | Crear los seis tipos, listar y consultar activos y ofertas con códigos iguales en A y B. Repetir primera oferta y referencia reservada. Abrir borrador, recuperar versión previa, intentar enviar y mostrar. Con v1 pública y v2 incompleta con permiso, R cambia de acceso. Reemplazar v2 con ZEN detenido, repetir y competir. Perder el 200 del relevo, crear v4 mediante otro relevo y repetir la primera clave. Probar motivo invisible. | Sin cruce ni referencia duplicada. Loteo no abre oferta. Local y departamento sólo privados. Tipo desconocido 400, tipo fuera de piloto 422 al difundir, política no disponible 503. Conservar versión previa. v2 reemplazada y v3 sin punto ni permiso. v1 intacta. Misma clave no duplica y versión perdida da 409. El primer recibo identifica v2 y v3. E02_06 da v4. Con motivo invisible 400 sin efecto. |
| AC9 · Visibilidad y cierre | R08 | Probar cada fila de la matriz comercial. Ocultar una reservada e intentar retirarla. Repetir liberando o consumiendo la reserva. Intentar cierre directo en cada visibilidad. Descartar con retirar antes de E02_08 y con borrador. Repetir con igual clave. Perder respuesta, conciliar ET_01 y localizar el respaldo externo por agencia, persona y clave. Probar motivo de blancos. Consultar E01_01 y usar persona_id de la sesión en OP-D. Contrastar una segunda agencia. Con rol y versión válidos probar K14, K16, K18 y K20. | Sin retiro con reserva. Sólo R libera o cierra, no se desoculta al cerrar. Cierre directo únicamente publicada y disponible con respaldo. Retirada terminal. Reoferta en borrador con referencia nueva. Una actividad por oferta descartada. Evento editorial sólo si había revisión. Sin FK ficticia ni referencia reutilizable. Un respaldo por intención sin revisión. Sólo blancos da 400 sin efectos. ET_01 confirma oferta, 200 y versión resultante. No se acepta un folio de otra agencia. Motivos sin letra ni cifra admitida dan 400 sin actividad. |

## Decisiones pendientes

| ID | Ventana | Decide | Qué confirmar |
| --- | --- | --- | --- |
| D01 | R01 | Producto y Romero | Verificar las once fichas, en especial la de 188 ha, el evento de reserva, los responsables y el respaldo de cierre. No se supone que las fichas estén vigentes. |
| D02 | R01 | Responsable técnico | Responsable técnico debe identificar recursos, aprobar cambios sensibles y adjuntar las pruebas de aislamiento y recuperación. No se presume acceso ni entorno listo. Aprobar antes de B93 la ficha de carga por agencia, operación y versión. |
| D03 | R03 | Romero y Coevo | Completar canal, nombre, identificadores, matriz por persona, suplente y autorización técnica de acceso. Comprobar revocación y protección del último R. Validar quién controla identidad, permisos y reactivación. |
| D06 | R03 | Romero y Coevo | Acordar finalidad, campos, custodio, repositorio, acceso, fecha de retiro y comprobación sobre copias. Hasta entonces sólo casos sintéticos internos. Identificar custodio, permisos y evidencia de retiro comprobado. |
| D04 | R04 | Romero y producto | Romero y Producto deben ratificar mínimos, etiquetas, monedas y bases, derechos, precisión y ejemplos por tipo. No inferir autorización sobre ninguna ficha individual. Acordar seis tipos, retiro de acceso, revisión de origen, redondeo y filtros. Ratificar exclusión por ha en casa y tratamiento de exacta sin llegada. Definir emisor, alcance, vencimiento y baja del respaldo. |
| D05 | R08 | Responsable comercial | Validar texto por estado, hechos y respaldo de cierre directo, rol, liberación, impresión y límite de salida. Un supuesto de diseño no autoriza cierres reales. Validar matriz comercial, cierre sólo en publicada disponible si es directo y saludo local. |
| D07 | R11 | Operación de Coevo | Operaciones confirma con Romero la fuente, dos canales de ensayo, responsables, suplencias, plazos y comprobantes. Canal sin dueño o sin verificación queda pendiente. |
| D08 | R11 | Responsable del servicio | Faltan los tres umbrales, horario, contacto de soporte, suplente, escalamiento, mediciones y aceptación del servicio. Sin límites ratificados no se declara cumplimiento. |
| D10 | R13 | Producto y Romero | Acordar casos, sustituciones, orden, criterio de error, meta, agenda y decisor económico. Los importes, las mediciones y la voluntad de pago siguen desconocidos. Ratificar reloj hasta E04_06 y ventana posterior al corte. Ratificar días completos, feriados, protocolo de sustitución y cronometraje. Acordar reloj local, precisión al segundo y conciliación de solapes. |
| D12 | R13 | Producto, Romero y técnica | Faltan lote y versión por agencia, cotejo de casos, prueba de retorno y conformidad de Producto, Romero y técnica. B59 requiere aceptación real del lote. El ejemplo RN08-S2.1 queda pendiente de ensayos en ambos servicios. Acreditar cada lote de API y trabajador, con ambas asignaciones en el acta. |
| D17 | R13 | Romero y titular del servicio | No hay firmas ni permiso de inicio en esta edición. Faltan actas de D08, D10 y D12, alcance, fechas, suplentes, autoridad de detención y dos conformidades. Sólo ensayos internos autorizados. Exigir ambas conformidades para la misma versión y período. Renovar la aprobación al cambiar versión o lote. Exigir referencias normalizadas distintas. |

## Aplicación operativa de la revisión

Mantener Módulos como unión de responsabilidad funcional y unidades que aportan operaciones. La primera se conserva del caso de origen. La segunda se deriva por ID de Matriz-80. En la hoja Pruebas filtrar E para regresión, Q para función o R para API. La columna Integración prevista manda sobre el sprint de la tarea de referencia cuando son diferentes. AC1 conserva su prueba de exclusión aunque no invoque una ruta habilitada. Repetir los 43 casos en B57 y guardar versión, responsable, resultado y evidencia de la misma candidata.

El control común de membresía activa y agencia activa aplica a R, O y S en acciones comerciales. Clerk prueba identidad. El backend resuelve el contexto por acción, sin herencia entre perfiles. U sólo puede consultar su identidad y gestionar la propia invitación según su contrato. V consulta las tres rutas públicas de ensayo y no recibe contenido de una suspendida. La suspensión corta el acceso comercial, el procesamiento ordinario y las preparaciones. Sólo permite la baja restrictiva interna de F02, además del control administrativo. Ninguna nueva lectura puede servir una respuesta vieja.

P requiere identidad verificada y facultad administrativa de plataforma sobre la agencia. E01_02 admite alta sin agencia previa. E01_04 responde a P exclusivamente con EstadoPlataforma, incluso en Activa. E01_03 devuelve la misma vista. Durante la suspensión sólo se admiten para P la lectura mínima, la conciliación ET_01 sobre sus propias E01_02 o E01_03 y el restablecimiento mediante E01_03. Mantener aislados los demás comandos HTTP y la cartera. La excepción privada de baja OP_P_BAJA se limita a R activo y no habilita rutas comerciales. R, O y S sólo reciben Agencia en E01_04 cuando la agencia y su vínculo están activos.

Si se pierde la respuesta a la suspensión, P consulta ET_01 con la clave original. Ausencia no prueba fallo. Reconciliar o repetir la intención antes de una orden distinta. Consultar E01_04 para obtener la versión vigente y luego pedir estado activa con motivo, clave nueva y X-Version-Esperada. La plataforma verifica localmente una identidad responsable habilitada con vínculo R vigente, permisos revisados y constancia del control. P no consulta cartera ni listados comerciales. Responder 409 por versión vieja, 422 si falta un requisito o 503 si la comprobación es incierta. Sólo después del control correcto pasar a Activa con 200. Recalcular elegibilidad por recurso, sin reabrir lo oculto, retirado o vencido ni restaurar preparaciones caducadas. La agencia B no cambia.


## Procedimientos conservados y actualizados

### N06 · Cronometraje y jornadas

Registrar las referencias originales sin alterarlas. El libro compara una clave calculada en mayúsculas. Convierte tabulación, salto de línea, retorno, U+0085, U+00A0 y U+202F en espacios normales. Elimina U+200B, U+200C, U+200D, U+2060 y U+FEFF. Recorta los extremos y reduce espacios interiores consecutivos. No se alteran las fechas, los números de ronda ni los registros de origen.

Casos S conserva la referencia y T calcula la clave. P exige una sola ocurrencia entre T7:T18. Si dos claves coinciden se excluyen las dos filas hasta corregir la evidencia, sin decidir automáticamente cuál era la válida. En Jornadas, F es el folio, J la clave y H comprueba su unicidad en J7:J36. Una jornada duplicada o inválida impide evaluar. En Intentos, K requiere contenido y desde la segunda ronda S exige motivo en las dos filas. Una justificación puede repetirse. Se conserva la comparación de cada inicio contra todos los fines previos del mismo código.

Se exige clave no vacía. Para folios, si la normalización cambia la longitud, se pide revisar la entrada original. Un espacio interior no separable puede conservar la longitud y por eso la comparación se realiza sobre la clave, incluso en ese caso. Los controles no prueban equivalencia semántica de dos nombres de expediente. Una duda se concilia con la bitácora. Conservar la versión anterior y repetir ambos métodos cuando cambie la consigna. Un incidente crítico prevalece y detiene el ensayo.

### S5-A01 · Una firma puede quedar sin folio legible

Transcribir los cinco folios de Actas F7:F11 desde los documentos externos, sin fórmulas que copien la declaración de Candidata. Actas I calcula las claves. G compara cada una con la referencia correspondiente de Candidata D9, D10, D13, D15 o D16 y exige unicidad entre las cinco. La versión y las asignaciones de lote deben concordar. D17 exige dos referencias independientes y significativas, de Romero y del titular del servicio. Conservar las verificaciones de D12, B59, B60b y D10. La misma sección del mismo documento no vale como dos firmas.

Ejemplo de ensayo. Si el segundo folio es Acta15 seguido de U+200B y el primero es Acta15, o si el segundo sólo contiene U+200B, C15 queda en Pendiente y C24 en Falta evidencia sobre el resto de la base válida. No iniciar B63. Antes de aceptar B61, cotejar identidad, facultad, fecha, versión, alcance, vigencia y lotes de cada acta. C15 sólo invita a revisar. B64 sigue siendo una decisión humana.

### S5-A03 · La protección urgente y el 422 se superponen

Separar los estados de la oferta y de la revisión. Tras verificar identidad, agencia, rol, cuerpo, clave y versión, E02_13 con proteger_ubicacion sobre Publicada u Oculta tiene prioridad sobre la condición de revisión enviada. R puede proteger aunque la sucesora esté en decisión o la oferta reservada. La baja OP-P sobre la precisión vigente aplica la misma barrera en el commit. No requiere ZEN, Redis ni expediente OP-D. La barrera urgente también puede preceder a la baja formal. Conciliar una misma intención sin duplicar efectos.

Mantener la sucesora en decisión y la reserva intactas. Ocultar, marcar la revisión pública afectada, incrementar los contadores aplicables una vez e invalidar preparaciones en la misma transacción. La barrera exige una sucesora aprobada aproximada, sin llegada, y una orden posterior de mostrar. Si la enviada era exacta, bloquear su aprobación con 422 mientras rija la barrera. R puede rechazarla y crear una aproximada. No levantar el corte por aprobar, liberar la reserva, reiniciar ZEN ni restaurar una copia.

La restricción de 422 por revisión en decisión se aplica al descarte de oferta en Borrador mediante retirar. Las demás restricciones de retiro, incluido resolver antes la reserva, permanecen vigentes. Ante 409 recargar y conciliar. Ante incertidumbre esencial cortar entrega y responder 503. Si se comunica una baja durante la suspensión, mantener la entrega bloqueada y tramitar OP_P_BAJA según F02. Antes de reactivar, cotejar permisos y constancias. Si falta certeza, conservar la suspensión y escalar a operación. No habilitar OP-P a un vínculo inactivo. P no recibe ni modifica la cartera.

### S5-A04 · La confirmación puede omitir datos de cotejo

ET_01 devuelve 200 Resultado al consultar un comando accesible. El campo operacion identifica el comando HTTP y codigo conserva su estado HTTP original. Para E02_12 y E02_13 exigir ID de oferta, código 200 y versión resultante de oferta. Para E05_02 exigir ID de reserva, código 200 y versión resultante de oferta. Para E04_04 exigir ID de preparación, código 201 y versión propia inicial. El identificador de operación es el operationId registrado por el servicio. La confirmación de estas cuatro operaciones requiere los tres campos no nulos y versión positiva. En pendiente pueden faltar. No imponerlos indiscriminadamente al resto de operaciones.

La invariante se verifica al confirmar comando en la misma transacción. Un confirmado incompleto tras restauración bloquea la conciliación. No inventar una versión con el estado actual. Si el resultado indispensable no se puede verificar, 503 sin contenido y revisión operativa. Ausencia no demuestra ausencia del efecto. Mantener comprobación de autor, pertenencia e intención y excluir motivos, coordenadas y textos comerciales de la respuesta.

### S5-A05 · El esquema admite una agencia suspendida completa

E01_04 usa VistaAgencia con dos ramas. EstadoPlataforma contiene sólo id, estado y version. Agencia en esta unión sólo admite estado activa. Mantener el tipo general de otros usos. El backend elige la rama por acción y perfil. P recibe exclusivamente la mínima, incluso cuando A está activa. Un miembro de A sólo obtiene la amplia con permiso vigente y agencia activa. En suspensión, sin respuesta amplia. Verificar que B no cambia. La validación JSON no sustituye el control por perfil.

### S5-A06 · Faltan vínculos de baja y recuperación

H02 incluye explícitamente B32 en R08 para integrar la baja OP-P. H08 incluye B94 en R12 para conciliar el descarte OP-D. PR46 parte de una copia anterior a ambos hechos y del registro posterior bajo custodia. Verificar que la revocación, la barrera, el corte de descarga y la caducidad sobreviven a la restauración. Para el descarte sin revisión localizar por agencia, persona y clave un único folio, un comando confirmado y una actividad de oferta descartada, sin evento de publicación. Cotejar oferta, acción, código y versión, sin duplicar la operación.

Repetir con el folio faltante, duplicado, de otra agencia o con versión discordante. Mantener aislamiento y retorno manual mientras exista una diferencia. B94 exige además los tres objetivos D08 acordados y medidos. Sin conciliación completa B57 queda bloqueado. AC3 comprueba el retorno manual por separado. Registrar sólo referencias de prueba en Conciliacion-PR46.csv.

### S5-A08 · Falta decidir el reintento de preparación

Al perder un 201 de E04_04, consultar ET_01 con la identidad y clave originales. Antes de aplicar una orden nueva, comprobar acceso e intención, incluida oferta y versión comercial solicitada. Otra intención con la misma clave devuelve 409. Para la misma intención confirmada verificar la preparación original y la elegibilidad actual en el primario. Sólo si sigue preparada y vigente repetir 201 PreparacionCreada con el mismo ID, texto y url sin otra creación. No reiniciar el vencimiento. Si es caducada, cancelada, habilitada o ya no elegible, devolver 409 sin contenido. Acceso perdido sigue la denegación del contrato. Lectura esencial incierta da 503.

Conservar el 201 original en la conciliación aun si el reintento actual resulta 409. Una clave nueva crea otra intención y requiere versión comercial actual y elegibilidad. GET de la propia preparación usa Preparacion, que sí admite proyección caducada sin contenido. E04_06 usa la versión de la preparación. La medición termina al habilitar una respuesta correcta, sin acreditar envío.

### S5-A09 · AC9 no explicita el origen de persona_id

Antes de OP-D en AC9, la identidad autenticada U invoca E01_01. La persona habilitada como R en la agencia prepara el folio con su persona_id verificado, la agencia y la clave de la intención. La API deriva el autor de la sesión y comprueba su vínculo. No se incorpora persona_id al cuerpo de E02_13. Probar otra agencia y otro autor. Una constancia ajena no satisface la intención. Se incorpora E01 a la participación API de AC9 y se conserva su responsabilidad funcional en E02 y E05.


## Controles específicos de R14-S6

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

### F02 · Una baja durante la suspensión carece de salida operativa

Propuesta para D03. Ante un aviso en una agencia suspendida, operación registra fecha, referencia reservada, agencia y responsable en el expediente restringido. Deja la comprobación de reactivación pendiente. El canal debe serializar la recepción de avisos y la comprobación de reapertura por agencia. Si no puede demostrar que revisó el último aviso, mantener suspensión. La planilla sólo documenta el ensayo.

Excepción limitada a la baja interna OP_P_BAJA. Sólo R identificado y con vínculo local vigente puede solicitar el corte usando la referencia del aviso verificado. El adaptador resuelve permiso y versión en el primario sin entregar inventario a R. Exigir motivo, clave y versión confirmada por el procedimiento. No conceder acceso comercial, consulta pública, alta de permisos ni otras mutaciones. Una discrepancia de versión requiere cotejo y nueva confirmación. Un vínculo inactivo jamás opera. Si no hay R habilitado o el aviso no está identificado, operación conserva el bloqueo y escala al titular.

El primario registra revocación y actividad y, cuando afecta a la revisión pública exacta, barrera, ocultación y caducidad en un único cambio. Conciliar por el canal interno y cotejar el expediente. P recibe sólo el resultado del control administrativo. E01_03 devuelve 422 si falta una constancia o queda un aviso pendiente y 503 si la comprobación es incierta. Con los requisitos completos puede reactivar. Recalcular entrega por recurso sin levantar la barrera. Verificar que B permanece independiente.

### F03 · La identidad del comando no está cerrada

El conjunto OperacionConciliable se deriva de las 24 mutaciones HTTP incluidas. Coincidencia literal, sin recorte ni alias. Un código mal formado invalida el resultado. Un cliente no debe interpretar una respuesta inválida como confirmación ni iniciar una intención distinta. El productor debe rechazar su propia proyección inconsistente con 503, sin material. Al confirmar E02_12 y E02_13 usar ID y versión resultante de oferta con código 200. E05_02 usa ID de reserva y versión de oferta con 200. E04_04 usa ID y versión inicial de preparación con 201.

OP_P_ALTA y OP_P_BAJA son identificadores internos de comando. La conciliación se realiza por el adaptador privado, previa verificación de autor, agencia y facultad vigente. El ámbito de unicidad sigue siendo agencia, persona y clave. La firma de intención vincula operación, destino, versión y contenido validado. Una clave reutilizada para otro propósito genera conflicto, sin efecto. ET_01 nunca devuelve esos nombres. Ante intento de consultar una clave exclusivamente interna por HTTP, aplicar las denegaciones de acceso y, sin recurso HTTP visible, 404 neutro.

Ante pérdida de confirmación recuperar primero el estado interno con la misma clave. Confirmado exige ID de permiso y versión resultante de la oferta. Pendiente mantiene la espera, sin una segunda escritura. Ante ausencia verificar antes de repetir la intención exacta. Si no se puede conciliar, bloquear y escalar. En suspensión sólo se permite conciliar la propia baja restrictiva. No transportar el punto, motivo ni documento en la confirmación.

### F04 · El reintento tardío del relevo queda ambiguo

Cambio contractual de ensayo. E02_12 devuelve 200 ResultadoRevision. Enviar, aprobar y rechazar devuelven Oferta. Sólo reemplazar_borrador devuelve ReciboRelevo. La operación de relevo no devuelve una instantánea de la oferta. El recibo registra accion, oferta_id, revision_reemplazada_id de v2, revision_trabajo_id de la sucesora v3 al confirmar y version_resultado de oferta en ese momento.

En la misma transacción conservar comando.recurso_id de la oferta, codigo 200 y version_resultado. La actividad revision_reemplazada de ese comando identifica v2. La sucesora corresponde a la misma agencia y oferta con número de v2 más uno. Exigir una única coincidencia y dos ID distintos. Validar estos invariantes en dominio y tras restauración. Si no se pueden reconstruir, bloquear con 503 y conciliar sin recrear el relevo. No añadir una tabla ni copiar motivos en el recibo.

Al perder la respuesta, consultar ET_01. Con acceso vigente, repetir exactamente la intención, incluida la versión inicial, antes de comparar con la versión actual. El resultado repetido identifica v3 aun si v4 ya existe. E02_06 determina la revisión editable y versión vigentes. Para otra intención con versión perdida responder 409. Comprobar en el cliente la rama correspondiente a la acción.

### F05 · Dos rechazos 422 quedan sin prueba dirigida

PR22 se ejecuta en B32. Usar una oferta con v1 exacta, reserva y v2 enviada exacta con permiso propio vigente. Activar la barrera, recuperar ZEN, releer versión y aislar la barrera como única causa de rechazo. E02_12 aprobar debe dar 422 sin tocar la versión, reserva ni decisión pendiente. Tras rechazar v2, aprobar otra aproximada sin llegada mantiene Oculta. Sólo una orden de mostrar con los demás controles válidos permite volver a exhibir.

PR11 en R09 utiliza una oferta anterior, oculta, disponible y válida en todo salvo un total por encima de 9.999.999.999.999.999,99 tras redondeo. Con permisos y ZEN vigentes E02_13 mostrar da 422 sin mutación. E04_01 la excluye de lista y mapa. E04_02 da 404 para ficha y QR. Conservar las comprobaciones de envío y aprobación de RN32. No confundir estos dos rechazos con el descarte de AC9.

### F06 · La restauración no exige repetir toda la consulta

B38 y AC7 definen en R10 dos casos, uno con preparación todavía preparada y otro ya habilitado. Conservar ID, autor, agencia, versión y clave de habilitación cuando exista. B94 repite los casos con la candidata de recuperación en R12. Partir de una copia anterior a la baja, reconciliar primero los hechos posteriores y mantener aislamiento durante la comprobación.

En PR46 recuperar como autor vigente mediante E04_05. Exigir 200 caducada sin texto ni URL en ambos casos. E04_06 copiar con clave nueva devuelve 409 sin material. Para la que había sido habilitada repetir además la clave original con el mismo resultado de denegación. Verificar ausencia de nuevos efectos. Adjuntar las dos constancias a Conciliacion-PR46 junto con el expediente de baja y descarte. Cualquier omisión o diferencia bloquea B94 y B57. Comparar además las tres medidas D08 y renovar evidencia al cambiar de candidata.

### F07 · Un motivo puede carecer de texto legible

Texto exige de 1 a 500 caracteres y al menos una letra A–Z, Ñ, vocal acentuada, Ü, su minúscula o una cifra 0–9. Los espacios, controles invisibles y signos solos no justifican una acción. Conservar el texto legítimo, incluidas tildes y puntuación. Este criterio lingüístico es una propuesta para el piloto en castellano. Antes de ampliar idiomas revisar el alfabeto de control.

Con identidad y acceso válidos, rechazar un motivo inválido con 400 antes de mutar, consumir la intención o crear actividad de negocio. Validar en E02_12 rechazar y reemplazar_borrador y en E02_13 retirar. Mantener los controles de pertinencia, autoridad y expediente en el dominio. La prueba estructural no acredita estos últimos.

### F08 · El texto revisado y el habilitado tienen límites distintos

Usar TextoComercial en Preparacion, su alta y Habilitacion. De 1 a 2.000 caracteres, con la misma comprobación de contenido significativo que los motivos. Revisar también operación, estado, precio o consulta, moneda y base cuando corresponda, zona y referencia. El saludo local no integra el material. La URL revisada debe ser exactamente el enlace habilitado. No truncar, agregar texto ni transformar separadores al copiar.

Fijar una única composición determinista por versión de candidata, revisión y canal. Antes de cambiar plantilla o canal, invalidar las preparaciones afectadas. Releer en primario y contrastar con la proyección revisada. Ante cambio de material caducar y devolver 409 sin contenido. Ante datos esenciales inciertos o una proyección interna inválida devolver 503 sin material. El cliente rechaza una salida que no coincida con su revisión. Incluir las correcciones en el reloj hasta habilitar una respuesta correcta.

Tras invalidar, la misma clave del alta no restaura contenido. La clave nueva de copia tampoco revive la anterior. Una clave nueva de alta con versión comercial vigente y oferta elegible puede crear otra preparación con ID distinto. Cancelar sigue sin entregar material.

### F09 · La tabla de procedencia dirige a la versión anterior

Para implementar usar exclusivamente las vistas R14-S6 de esta carpeta. Las rutas y huellas de las entregas anteriores se conservan como antecedentes sin vigencia operativa. En caso de desacuerdo dentro de S6 detener el caso y corregir todas las vistas antes de aceptarlo. El inventario incluye cada archivo salvo el propio índice. Verificar la integridad del ZIP por archivo.
