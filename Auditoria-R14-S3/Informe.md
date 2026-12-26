# Auditoría documental de Coevo R14-S3

Piloto Romero · Arquitectura R3 · Revisión independiente del paquete Especificacion-MVP-R14-S3

[Informe PDF](Auditoria-R14-S3.pdf) · [Criterios originales y dictamen](Cierre-12.csv) · [Hallazgos y pruebas de cierre](Hallazgos-9.csv) · [Cómo reproducir](evidencia/LEEME.md)

## Dictamen

S05 se cierra en los escenarios documentados. De N01 a N11, diez quedan cerrados en diseño. N06 supera los ejemplos originales, pero su cierre es parcial al ampliar la prueba de cronología. Se identificaron nueve hallazgos, tres P1, cinco P2 y uno P3. H01 explica el saldo de N06 y se cuenta una única vez.

Recomiendo resolver los tres P1 antes de congelar la especificación. El paquete permite continuar el análisis funcional. La salida con Romero sigue pendiente de validación y de pruebas en producto. Las once decisiones siguen abiertas y ninguna simulación sustituye las firmas D17.

**Criterio de revisión.** Un cierre en diseño exige que el escenario original tenga una respuesta coherente entre especificación, regla, datos, backlog y prueba aplicable. Una observación nueva sobre la implementación no reabre automáticamente el defecto anterior. Un contraejemplo que afecta el resultado medido deja el punto parcial. Los doce registros de aceptación real de S3 permanecen pendientes.

**Prioridades propuestas.** P1 afecta la validez de la medición o la definición de un permiso o una operación esencial. P2 implica una ambigüedad de implementación, evidencia o prueba. P3 limita la consulta documental. No se detectó un nuevo P0 dentro del alcance revisado.

## S05 y los once hallazgos anteriores

| ID | Tema | Veredicto | Prueba y fundamento | Verificación restante |
| --- | --- | --- | --- | --- |
| S05 | Evidencia de versión y lotes | Cerrado en diseño | X04, X06–08, X41, X43, X51–54, Y05, Y11, Y41–44. La versión y los lotes A y B se cotejan con cinco actas. Un bloqueo de B94, una firma faltante o repetida y una renovación parcial impiden avanzar. Diferencia declarada detiene. | Comprobar originales, vigencia, alcance y autoridad de ambos firmantes. Una discrepancia real se declara en L. |
| N01 | Custodia y autorización vigentes | Cerrado en diseño | RN28, RN50 · B17/B61 · AC1 y Y25. Las dos reglas son manuales y están vigentes para el piloto. B17 exige custodia y retiro. Sin la segunda conformidad D17 el resultado queda pendiente. CRM y D18 siguen fuera. | Adjuntar retiro de muestras y doble aceptación con alcance y vigencia. |
| N02 | Origen correcto ante caída de ZEN | Cerrado en diseño | PR22 · E02_13 · Pruebas-dominio 1–2. Se prueban cuatro ofertas independientes. Mostrar desde Oculta exige RN08 y falla con 503 si está indisponible. Ocultar, retirar y proteger parten de Publicada y esperan 200 sin motor. | Inducir la caída en integración y cotejar estados, versiones y registro de cada acción. |
| N03 | Caducidad después de copiar | Cerrado en diseño | PR10, AC7 · E04_05/06 · Q14–17, Q31–32. La máquina E04 admite Habilitada a Caducada. GET propio devuelve 200 sin material y copiar de nuevo exige 409, incluso con la clave previa. La forma de respuesta caducada es verificable. | Probar cambios, expiración, pérdida de derechos y reintentos en la API. Precisar qué versión se compara en H05. |
| N04 | Descarte sin revisión ficticia | Cerrado en diseño | AC9 · E02_13 · Q01–03 · RN15/25/42. Descartar usa retirar con motivo. Sin revisión hay comando y actividad, sin publicación ficticia. Con borrador se conserva el evento. Revisión pendiente de decisión da 422. | Probar unicidad, inmutabilidad, respuesta pública e idempotencia. Completar vínculo del motivo en H08. |
| N05 | Base monetaria de casa | Cerrado en diseño | PR11, PR21, PR24 · Q10, Q33–35. La casa por hectárea puede quedar en borrador y no se difunde con o sin superficie ofrecida. Ficha rechaza ambas variantes. Total y consulta son admisibles. RN08 no decide el precio. | Ratificar D04 con Romero y comprobar previa, 422 al enviar, redondeo y paridad en mapa y lista. |
| N06 | Cronometraje y jornadas | Parcial | X40, X44, X55–57 · Y14–15, Y32–35, Y45. Faltan pares si la evidencia se repite. Nueve fechas no acreditan diez días. La repetición conserva errores y la sustitución exige motivo. Tres rondas fuera de orden reciben señal favorable. | Resolver H01, repetir los controles con D10 acordada y comprobar la equivalencia de consignas. |
| N07 | Preparación de dos revisiones | Cerrado en diseño | PR36, AC8, PR21, PR39 · foto_revision. R07 usa una aprobada histórica y un único borrador. R08 prueba aprobación y copia. R09 verifica el retiro de la imagen compartida. La asociación cruzada queda prohibida. | Ejecutar el ciclo, contar objetos y asociaciones y verificar revocación. Separar la evidencia de integración según H06. |
| N08 | Prioridad de errores de ubicación | Cerrado en diseño | PR08, PR23 · Errores-ubicacion · Q12–13, Q21–23. Se distingue 400 por forma, 403 por rol, 409 por versión y 422 por dominio. Exacta autorizada sin navegación admite 200 sin llegada. La matriz corrige la prioridad original. | Definir de dónde se lee el permiso en H02 y ensayar las respuestas con distintos actores. |
| N09 | Evidencia de enlaces públicos | Cerrado en diseño | B30/B31, B33/B89, B57 · PR04 y PR40. R08 comprueba la proyección interna. R09 comprueba 410 al retirar, 404 al ocultar y antecedente mínimo al reservar o cerrar, con la otra agencia intacta. B57 pide PR40. | Ejecutar con referencias homónimas y conservar evidencia HTTP de ambos enlaces y de la reoferta. |
| N10 | Cambio de perfil activo | Cerrado en diseño | E01_13 · RN06 · AC5 y PR02 · T-S3-10/11. Cambiar perfil conserva Activa. Se exige perfil, motivo y versión. Se distinguen 400, 409 y 422. Se contempla degradación simultánea de los últimos responsables. | Ejecutar las dos transacciones y comprobar que queda un R activo y el perfil rige en la acción siguiente. |
| N11 | Evidencia adecuada a cada cierre | Cerrado en diseño | Resolucion-20 · control/Evidencias.csv · Agenda. S05 tiene controles de lotes y firmas, S06 tiene mediciones y S08 tiene agenda y disponibilidad. PR46 sólo acredita recuperación. AC3 sólo cubre el retorno manual y los canales. | Asociar cada resultado al expediente de su candidata, confirmar reservas de tiempo y documentar la ejecución. |

## S05 · Candidata, lotes y firmas

| Caso | Cambio sobre la base | C15 | C24 |
| --- | --- | --- | --- |
| X03 | Controles completos y datos sintéticos V7, A1, B1 | Revisar acta | Evaluar con Romero |
| X04 / Y42 | B94 bloqueado o sin aceptación | Pendiente | Falta evidencia |
| X41 | V8 con críticos y pruebas renovados. Queda evidencia anterior. | Pendiente | Corregir datos |
| Y11 | V8 también en jornadas e intentos, pero las actas siguen en V7. | Pendiente | Falta evidencia |
| X43 / Y05 | Se cambia A o B y sus nueve resultados, con actas anteriores | Pendiente | Falta evidencia |
| X51 / X52 | Sólo se renuevan D12 o D12 y B59 | Pendiente | Falta evidencia |
| X54 / Y03 | Las firmas sólo difieren por un espacio final | Pendiente | Falta evidencia |
| Y25 / Y41 | Falta la segunda firma o se repite una referencia de D12 | Pendiente | Falta evidencia |
| X33 / Y06 | Código incompatible, aún declarado Conforme | Pendiente | Falta evidencia |
| X08 / Y44 | Discrepancia declarada en RN08 | Detener | Detener |

Y06 y Y44 distinguen un código inconsistente de una diferencia declarada. El primero impide avanzar. La marca Diferencia activa Detener. Conviene mostrar el desacuerdo al responsable tan pronto se detecte y exigir conciliación.

Y10 sustituye el lote en todas las declaraciones, incluidas las cinco actas transcritas, sin renovar los folios. La hoja no puede identificar por sí sola qué dice el original externo. Control.md exige comprobarlo. Y43 admite un mismo lote para A y B, coherente con la asignación del manifiesto.

## N06 · La secuencia de las rondas

| Caso | Variación del ensayo | Señal en C24 |
| --- | --- | --- |
| X55 | C16 declara diez jornadas. Sólo se acreditan nueve. | Falta evidencia |
| X44 | Dos constancias de par sólo difieren por un espacio. | Faltan pares |
| X40 | Reintento posterior con error. El error previo se suma. | Revisar |
| X56 | Repetición sin motivo en las dos filas. | Corregir datos |
| Y15 | Los dos métodos de una misma ronda se solapan. | Corregir datos |
| Y32 | Sustitución a las 05:33. La ronda inicial empieza a las 08:20 del mismo día. | Evaluar con Romero |
| Y33 | Repetición anterior a la primera ronda con un error por método. | Evaluar con Romero |
| Y35 | La segunda ronda corresponde al día anterior a la primera. | Evaluar con Romero |
| Y45 | Segunda ronda posterior en la misma fecha. Control válido. | Evaluar con Romero |

En Y35, C01 empieza a las 08:20 del día 2. La segunda ronda se registra a las 11:06:40 del día 1. Ambas fechas son jornadas acreditadas y las duraciones internas son correctas. Las fórmulas de Intentos L31 y L32 validan el orden de carga y la duración, pero omiten la precedencia entre rondas. El resultado conserva 12 pares y una reducción del 30 %. La última ronda debe empezar después o en el mismo instante en que termina la anterior del mismo caso. No se presupone que otros casos sean atendidos por la misma persona.

## Nueve hallazgos nuevos

| ID | Prioridad | Tema | Naturaleza | Área |
| --- | --- | --- | --- | --- |
| H01 | P1 | El libro admite rondas en orden inverso | Resultado reproducido | E09, ET · R13–R14 · B61, B63, B64 |
| H02 | P1 | La precisión exacta exige un permiso sin fuente definida | Definición incompleta | E03, E02, E04 · R05, R08, R09 · B22, B23, B29, B33 |
| H03 | P1 | La regla de agencia activa deja ambigua la reactivación | Conflicto de alcance | E01, ET · R03–R04, R09 · B13, B14, B16, B17 |
| H04 | P2 | Un campo obligatorio puede contener sólo espacios | Límite comprobado de esquema | E01, E02, E07 · R04, R07, R08 · B16, B26, B29, B32 |
| H05 | P2 | La preparación no identifica qué versión compara | Ambigüedad de datos | E02, E04, E05, E07 · R08–R10 · B29, B37, B38 |
| H06 | P2 | R08 mezcla entrega de tareas y prueba integrada | Dependencia de aceptación | E02, E07, ET · R08 · B28, B29, B32 |
| H07 | P2 | Dos pruebas de reserva necesitan pasos adicionales | Pruebas incompletas | E02, E05, ET · R08, R13 · B30, B32, B57 |
| H08 | P2 | El respaldo externo del descarte necesita una clave operativa | Trazabilidad incompleta | E02, E08, ET · R03, R08 · B18, B29, B32 |
| H09 | P3 | El filtro por módulo omite participantes de las pruebas | Cobertura de la matriz | E01–E05, E07, E09, ET · R04–R13 · B57 |

### H01 · P1 · El libro admite rondas en orden inverso

**Resultado reproducido** · E09, ET · R13–R14 · B61, B63, B64 · Responsable sugerido, Producto y QA.

Las filas controlan el número de ronda y el orden dentro de cada par. No comparan su inicio con el fin del par previo del mismo código. En Y35 la ronda 2 es del día anterior a la 1. El libro conserva doce pares y muestra «Evaluar con Romero».

**Impacto.** Una bitácora imposible puede sustentar la evaluación. El control humano sigue siendo necesario y la señal no autoriza el piloto.

**Corrección propuesta.** Comparar fecha e inicio del primer método de cada ronda con fecha y fin del último método de la anterior del mismo caso. Conservar intentos y marcar el caso para corregir si hay inversión o solape.

**Prueba de cierre.** Y32, Y33 y Y35 deben impedir la señal favorable. Y45 y X57 deben permanecer evaluables. X40 debe sumar el error previo.

**Fuentes.** Control.md 40–42 · RN02 · D10-04 · Intentos L31:L32 y O:Q · Control C24 · Y32, Y33, Y35

### H02 · P1 · La precisión exacta exige un permiso sin fuente definida

**Definición incompleta** · E03, E02, E04 · R05, R08, R09 · B22, B23, B29, B33 · Responsable sugerido, Producto, datos y API.

El mismo cuerpo válido de R da 422 sin permiso de precisión y 200 con él. Lugar recoge confirmación de entrada y navegación. El diccionario no identifica el respaldo específico de precisión. E02_10 confirma difusión en R08 y un cambio de lugar invalida esa autorización.

**Impacto.** No se puede preparar de modo inequívoco la diferencia entre ambos casos de R. La documentación sí distingue el permiso de navegación. No se observó exposición de datos.

**Corrección propuesta.** Definir la fuente local o externa que se consulta antes del PUT, su alcance por agencia y revisión, responsable, vigencia y revocación. Resolver el permiso sin deducirlo de confirmar_entrada o permitir_llegada.

**Prueba de cierre.** Con idéntico cuerpo y actor, respaldo ausente o vencido da 422 y vigente da 200. Con navegación desactivada no hay llegada. Revocar, proteger y consultar ficha y QR.

**Fuentes.** D04-06 · RN10/12/38 · E03.md 42–43 · E03_02 · Lugar · ubicacion y autorizacion · E02_10 · PR23 · Q13/Q21

### H03 · P1 · La regla de agencia activa deja ambigua la reactivación

**Conflicto de alcance** · E01, ET · R03–R04, R09 · B13, B14, B16, B17 · Responsable sugerido, Plataforma y API.

El contrato común exige agencia activa. La transición de plataforma P parte de Suspendida y requiere verificar permisos antes de reactivar. E01_03 necesita la versión vigente. No se especifica qué consultas administrativas admite la suspensión para P.

**Impacto.** Aplicar literalmente la regla común impediría recuperar el servicio. Una excepción genérica dejaría impreciso el límite con la cartera comercial.

**Corrección propuesta.** Acotar la precondición al contexto aplicable. Enumerar alta, lectura mínima de estado y versión, conciliación y reactivación por P. Mantener separadas las capacidades comerciales y las comprobaciones de responsables.

**Prueba de cierre.** Suspender A, perder la respuesta, conciliar y recuperar su versión como P. Probar que R, O, S y visitantes siguen bloqueados en A, B continúa operativa y P reactiva sólo tras el control requerido.

**Fuentes.** api/Contratos.md 53–57 · RN05 · E01.md 85 y 225 · E01A · E01_02/03/04 · AC4 y PR03

### H04 · P2 · Un campo obligatorio puede contener sólo espacios

**Límite comprobado de esquema** · E01, E02, E07 · R04, R07, R08 · B16, B26, B29, B32 · Responsable sugerido, API y QA.

Los cuatro cuerpos con motivo o evidencia de tres o cuatro espacios pasan el esquema. Texto exige longitud mínima 1. Las reglas exigen un motivo o respaldo, pero no se explicita un rechazo uniforme después de quitar blancos.

**Impacto.** La forma válida puede confundirse con una justificación de negocio. No se ejecutó una escritura contra un servicio.

**Corrección propuesta.** Exigir al menos un carácter significativo y definir el error para texto vacío normalizado. Validar además el respaldo según el dominio. Conservar los límites del contrato.

**Prueba de cierre.** Repetir Q27–30 con blancos, tabulaciones y referencias válidas. Los primeros deben rechazarse sin efectos en el nivel acordado y los últimos llegar al control de dominio.

**Fuentes.** openapi.json · Texto, EstadoAgencia, PermisoDifusion, PermisoArchivo y CambioVisibilidad · Q27–30

### H05 · P2 · La preparación no identifica qué versión compara

**Ambigüedad de datos** · E02, E04, E05, E07 · R08–R10 · B29, B37, B38 · Responsable sugerido, Producto y API.

Oferta expone version y version_comercial. La entrada, respuesta y tabla de preparación usan version_oferta. B38 invalida ante cualquier cambio de versión y RN22 exige nueva preparación ante un cambio público. No se vincula el campo a un contador concreto.

**Impacto.** Un borrador sin efecto público puede invalidar una respuesta en un cliente y conservarla en otro. Cambios de derechos y disponibilidad requieren comprobación adicional en cualquier caso.

**Corrección propuesta.** Fijar el contador para preparar y el que determina la vigencia al recuperar o copiar. Explicitar qué cambios lo incrementan. Separar la versión propia de la preparación en E04_06.

**Prueba de cierre.** Preparar con version 12 y version_comercial 7. Editar sólo un borrador y acordar resultado único. Luego publicar otro precio, reservar o revocar y exigir GET sin texto y copia 409.

**Fuentes.** datos/Modelo.md 71 · Diccionario.csv · Oferta, Preparar, Preparacion · RN22/23 · B38 · PR10

### H06 · P2 · R08 mezcla entrega de tareas y prueba integrada

**Dependencia de aceptación** · E02, E07, ET · R08 · B28, B29, B32 · Responsable sugerido, Coordinación y QA.

B29 depende de B28, cuyo criterio exige PR21 tras integrar B29. B29 también pide PR22, que Aceptacion-43 asigna a B32 y necesita E02_13. B32 depende de B29. N07 cita PR21 y omite B29 en su lista de tareas.

**Impacto.** Si se exige toda la evidencia para comenzar la tarea siguiente, R08 se bloquea. El grafo de dependencias declaradas es acíclico. La tensión aparece al aplicar los criterios de cierre.

**Corrección propuesta.** Separar el avance técnico de la aceptación integrada. B28 habilita B29 con la previa. B29 completa PR21 y habilita B32. B32 completa PR22. Actualizar N07 y la evidencia del cierre R08.

**Prueba de cierre.** Recorrer R08 sin pedir resultados de una tarea futura para iniciarla. Exigir PR21 y PR22 antes del cierre de R08 y repetir ambas en B57.

**Fuentes.** Calendario-14 R08 · Backlog-14 B28, B29 y B32 · PR21 y PR22 · Cierre-12 N07

### H07 · P2 · Dos pruebas de reserva necesitan pasos adicionales

**Pruebas incompletas** · E02, E05, ET · R08, R13 · B30, B32, B57 · Responsable sugerido, QA y API.

PR05 espera liberar sin desocultar, aunque parte de una reserva sobre Publicada y no indica ocultar. AC9 sí cubre esa variante. PR06 espera 409 al cambiar el contenido. Reservar sólo admite confirmado verdadero. Cambiarlo a falso o agregar un campo invalida la forma.

**Impacto.** PR05 puede aprobar sin comprobar Oculta. PR06 puede probar un 400 de cuerpo en lugar del conflicto de intención anunciado.

**Corrección propuesta.** Separar la carrera de la liberación en Oculta e invocar E02_13 o referir AC9. Para PR06 usar la misma clave, identidad y cuerpo válido sobre otra oferta de la misma agencia. La firma ya incluye la ruta.

**Prueba de cierre.** Probar la carrera 1 éxito y 1 conflicto, ocultar y liberar manteniendo Oculta. Repetir reserva idéntica y recuperar su ID. Cambiar la ruta válida debe dar 409 y el cuerpo inválido 400.

**Fuentes.** Aceptacion-43 PR05 y PR06 · AC9 · RN25/48 · Reservar · comando.firma · Q24–26

### H08 · P2 · El respaldo externo del descarte necesita una clave operativa

**Trazabilidad incompleta** · E02, E08, ET · R03, R08 · B18, B29, B32 · Responsable sugerido, Operación y datos.

Sin revisión, el motivo queda en un registro externo identificado por comando. El cliente conoce Idempotency-Key. E02_13 responde Oferta y ET_01 devuelve Resultado. No se precisa cómo vincula el operador la constancia con el identificador interno de comando ni quién la verifica.

**Impacto.** El diseño conserva el hecho y evita una publicación ficticia. Falta una instrucción reproducible para localizar el motivo sin trasladarlo al historial público o a telemetría.

**Corrección propuesta.** Definir en el procedimiento externo un identificador conciliable por agencia, autor y clave, o una referencia generada por el servicio. Acordar custodio y pasos ante respuesta perdida. Evitar copiar texto libre a actividad.

**Prueba de cierre.** Descartar sin revisión, simular pérdida de respuesta y conciliar. Un responsable debe localizar un único respaldo externo y una actividad por intención, sin usar una publicación ni acceder a otra agencia.

**Fuentes.** datos/Modelo.md 133 · RN42/48 · comando.id y clave · actividad.comando_id · E02_13 · ET_01 · AC9

### H09 · P3 · El filtro por módulo omite participantes de las pruebas

**Cobertura de la matriz** · E01–E05, E07, E09, ET · R04–R13 · B57 · Responsable sugerido, QA y documentación.

En 11 de 43 casos, al menos una operación pertenece a un módulo ausente de la columna Módulos. Son 12 combinaciones. PR40 invoca E05, PR21 y PR10 invocan E07. El contenido sí aparece en los documentos de esos módulos.

**Impacto.** Filtrar únicamente por Módulos puede excluir regresiones relevantes. La cobertura por operación sigue completa. La columna puede estar expresando responsabilidad funcional y no participación técnica.

**Corrección propuesta.** Conservar responsabilidad y añadir módulos de API derivados de las operaciones. Incorporar ambas dimensiones al filtro de regresión o definir explícitamente su diferencia.

**Prueba de cierre.** Al filtrar participación de E05 incluir PR40. Para E07 incluir PR10 y PR21. Conciliar las 161 referencias a operaciones y conservar AC1 como prueba de exclusiones.

**Fuentes.** Aceptacion-43 columna Módulos · Matriz-80 · Cobertura-80 · evidencia/Pruebas-43.csv

## R08 · Orden propuesto para entregar y verificar

B28 y B29 pueden habilitar las tareas siguientes cuando entreguen sus funciones. La prueba editorial requiere B29 y la de visibilidad requiere B32. El gráfico muestra sólo esas relaciones. B30 y B31 conservan el orden de Calendario-14. La secuencia es una recomendación para resolver H06.

```mermaid
flowchart LR
  A["B28 · Previa"] --> B["B29 · Aprobar"]
  B --> C["B32 · Visibilidad"]
  B --> D["PR21 · Foto"]
  C --> E["PR22 · Sin ZEN"]
  D --> F["Cerrar R08"]
  E --> F
  F --> G["B57 · Repetir"]
```

[Fuente Mermaid](diagramas/R08.mmd) · [Gráfico SVG](diagramas/R08.svg)

## Revisión de módulos y arquitectura

| Unidad | Horas propias | API activas | Contraste |
| --- | --- | --- | --- |
| E01 | 99 | 13 | H03, H04. Delimitar P y los motivos. AC5 y PR02 precisan el perfil y el último R. |
| E02 | 242 | 13 | H04–H08. Acotar versiones, evidencia de descarte y orden de aceptación. La casa por ha queda en borrador. |
| E03 | 104 | 3 | H02. El orden 400/403/409/422 es explícito. Falta identificar el origen del permiso exacto. |
| E04 | 265 | 6 | H02, H05. Verificar la retirada de ubicación, la versión de preparación y las respuestas caducadas. |
| E05 | 94 | 8 | H07, H09. Hacer reproducible la carrera, la liberación en Oculta y el conflicto de clave con otra oferta. |
| E06 | 0 | 0 | RN28 manual en B17. Exigir retiro comprobado. CRM, coincidencias y avisos están excluidos. |
| E07 | 106 | 5 | H04, H06, H09. Separar validación de respaldo, reutilización de foto y revocación por revisión. |
| E08 | 0 | 0 | H08. Sin API de actividad. El registro interno de oferta descartada debe admitir conciliación con el motivo externo. |
| E09 | 40 | 0 | H01. La comparación de doce pares y el cierre son operativos. B64 requiere decisión humana. |
| ET | 564 | 1 | H01, H03, H06, H08. Aplicar los controles en API, trabajador, recuperación y aceptación. |

R3 conserva NGINX, web, API y trabajador separados, Clerk, PostgreSQL/PostGIS, objetos privados, RN08 local y Redis opcional. El nombre RN08-S2.1 identifica un artefacto retenido expresamente. No indica mezcla de documentos. Una sola instalación no demuestra alta disponibilidad.

El esquema de salida de ZEN admite por forma cubierta_m2 junto a fraccion_confirmada. Publicacion.md ya exige el cotejo semántico por tipo y PR21 lo cubre. El motor local no emitió esa combinación. Tampoco se cuenta como error nuevo que la forma admita un importe mal calculado. PR11 exige comprobarlo en el backend.

## Revisión de los 14 sprints

Los 14 sprints suman 1.514 h, USD 45.865 de equipo y USD 743,99 de entorno. El total de USD 46.608,99 coincide con el libro. Es el presupuesto base de S3. No incluye una nueva estimación de las correcciones ni prueba disponibilidad efectiva de las personas.

| Sprint | Objetivo | Horas | USD total | Puntos comprobados o pendientes |
| --- | --- | --- | --- | --- |
| R01 | Cartera, precio y acceso | 112 | 3.390,00 | Confirmar las referencias y el criterio comercial. Los supuestos de Romero permanecen abiertos. |
| R02 | Cerrar críticos y preparar base | 101 | 3.132,23 | Ocho controles críticos definidos. La documentación no acredita ejecución ni carga real. |
| R03 | API, roles, CI/CD y trazas | 120 | 3.687,23 | H03, H08. Delimitar plataforma, conciliación y referencia de la constancia externa. |
| R04 | Clerk, aislamiento y alta | 117 | 3.617,23 | H03, H04. Verificar AC4 sobre suspensión y reactivación, motivos y retiro de muestras. |
| R05 | Precio, edición, mapa y lotes | 126 | 3.872,23 | H02. Definir la evidencia de precisión antes de integrar E03_02. Separar entrada y llegada. |
| R06 | ZEN y cola transaccional | 114 | 3.522,23 | RN08 coincide en dos instancias locales. D12 y las réplicas del servicio siguen pendientes. |
| R07 | Objetos y fotos privadas | 106 | 3.312,23 | H04. Rechazar respaldos vacíos. PR36 usa una histórica y un borrador. AC8 cubre el cruce. |
| R08 | Revisión y disponibilidad | 119 | 3.647,23 | H04–H08. Separar PR21 y PR22. Precisar descarte, conflictos de reserva y contadores. |
| R09 | Catálogo y QR por referencia | 108 | 3.337,23 | H02, H03, H09. Integrar PR03, PR08, PR39 y PR40 con las dos agencias. |
| R10 | PostGIS, cupos y respuesta | 111 | 3.452,23 | H05. Precisar version_oferta y verificar PR10 antes y después de habilitar una copia. |
| R11 | Prueba comercial y restauración | 110 | 3.387,23 | Validar costos de atención, fallos recuperables y retorno. No hay ensayo de operación real. |
| R12 | Fallas, alertas y recuperación | 111 | 3.422,23 | B94 y PR46 comprueban recuperación. Las actas y las firmas se cotejan por separado. |
| R13 | Transición, regresión y permiso | 116 | 3.552,23 | H01, H07, H09. Reservar turnos, repetir en B57 y acordar D10 antes de las dos firmas D17. |
| R14 | Prueba con Romero | 43 | 1.277,23 | H01. Revisar la secuencia temporal de cada caso. B64 requiere una ventana tras el corte. |

La agenda de R04 y R13 suma diez días de bloques por sprint. En R14 hay diez días de observación más una jornada posterior para B64. Plan.md ya lo explicita. Los turnos de Disponibilidad.csv están pendientes. No se infiere una fecha contractual de finalización.

## Orden recomendado

| Momento | Evidencia y decisión |
| --- | --- |
| Antes de R04 y R05 | Definir H03 y H02 con plataforma, producto y datos. Redactar las excepciones administrativas y la fuente de permiso exacto. No ampliar las facultades comerciales. |
| Antes de cerrar R08–R10 | Resolver H04–H08. Separar evidencia de tareas y pruebas finales, fijar versiones e incluir reintentos y motivos en QA. Mantener PR40 en la integración pública R09. |
| Antes de B61 | Resolver H01 y H09. Acordar D10, ejecutar B94 y B60b, repetir B57 sobre la candidata, aceptar D08 y D12 con B59, verificar dos conformidades D17 y disponibilidad. |
| Antes de B64 | Contrastar intentos contra la bitácora original. Rechazar rondas invertidas. Confirmar días hábiles, consignas equivalentes, errores, esfuerzo, compromiso y costos. Registrar el dictamen con Romero. |

## Método y límites

| Objeto | Verificación |
| --- | --- |
| Integridad | 110 archivos idénticos a los del ZIP. Se cotejaron 109 huellas del inventario, la del propio índice por separado y 13 referencias de procedencia. Los 382 enlaces locales resuelven. |
| Documentación | 23 Markdown, 38 CSV, 8 JSON, 19 fuentes Mermaid y 19 SVG, un DBML, un PDF y un libro. En el PDF de 42 páginas se buscaron los textos de las 50 reglas, los 67 criterios S3 de tareas, los 12 cambios y las 11 decisiones. |
| Relaciones | 44 historias, 67 tareas, 201 dependencias, 15 criterios, 58 transiciones, 274 pares regla–tarea. Son 221 comprobaciones obligatorias y 53 relaciones de contexto. Los 43 casos activos coinciden con su proyección desde 61. |
| API y datos | 80 operaciones consideradas. 49 incluidas o acotadas y 31 fuera. Se cotejaron permisos, rutas, errores y 161 vínculos desde casos. DBML coincide con 19 tablas, 198 columnas y 55 relaciones. Sin migraciones ni ejecución SQL. |
| Contrato | Se analizaron 84 esquemas, 354 ejemplos y 55 casos suministrados, más 36 variantes propias con Ajv 2020 y Swagger Parser. Las 12 pruebas de dominio siguen pendientes. Un cuerpo válido no acredita el comportamiento HTTP. |
| Libro | 18 hojas. Se cotejaron 3.618 celdas seleccionadas con las matrices. Se recalcularon 58 simulaciones y 46 ensayos adicionales en memoria con artifact-tool. No se utilizó Excel de escritorio. |
| ZEN | Se repitieron 18 casos del lote de referencia y las 8 combinaciones de hechos válidos en dos instancias locales. Se probaron 4 entradas inválidas y una fracción faltante. Falta ejecutar las réplicas reales. |

Los archivos de R14-S3 se revisaron en lectura. Las simulaciones usan datos ficticios. No se ejecutaron los servicios, bases, réplicas, restauraciones ni jornadas con Romero. Los códigos HTTP son expectativas del contrato. No se modificaron la versión original, el código ni el backlog.

La copia del informe puede circular separada de la documentación. Las referencias con rutas relativas al paquete S3 indican el nombre del archivo y, cuando corresponde, la línea o el identificador estable de fila. Los anexos propios están en [evidencia](evidencia/LEEME.md).
