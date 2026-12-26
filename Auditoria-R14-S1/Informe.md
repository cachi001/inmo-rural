# Auditoría de consistencia de R14-S1

**Coevo Inmobiliarias · Romero · Referencia 21a9866 · 25 de diciembre de 2026**

El presupuesto y las referencias principales son coherentes. Recomiendo mantener R14-S1 como base interna de trabajo y condicionar la aceptación de los bloques afectados a cuatro definiciones. La salida con Romero sigue pendiente de las once decisiones y de la evidencia de la candidata.

**20 hallazgos.** P0 identifica cuatro definiciones que condicionan la aceptación técnica. P1 reúne ocho correcciones para la integración y el ensayo. P2 reúne ocho precisiones de cobertura, planificación y mantenimiento. Estas prioridades son de auditoría. Los ocho críticos originales B01–B08 se mantienen como una lista distinta.

Se revisó la documentación, se ejecutó el ejemplo local de RN08 y se probaron los esquemas y el libro en memoria. No se desplegó el producto ni se ejecutaron los 37 escenarios de la aplicación. Los resultados no certifican aislamiento, privacidad, disponibilidad o recuperación.

## Orden recomendado

1. R05 · Definir cómo retirar la ubicación exacta de una versión ya publicada. Ver S04.
2. R06 · Sustituir el ejemplo de RN08 por un contrato compatible con S1. Ver S03.
3. R07 · Acordar qué identifica el derivado y cómo se cancela mientras está pendiente. Resolver S01 y S02 juntos.
4. Antes de B57 y B59 · Completar las pruebas de lectura, carga y restauración con evidencia de la candidata. Reservar disponibilidad de QA y producto para R04 y R13.
5. Antes de B63 · Verificar D10 y las dos conformidades vigentes de D17 en B61. Una fórmula no habilita el ensayo.

## Comprobaciones

| Cruce | Resultado |
| --- | --- |
| Paquete | 79 archivos idénticos por SHA-256 al ZIP. 21 Markdown, 21 CSV con 1.423 filas de datos, 16 Mermaid, 16 SVG, 2 JSON, PDF, DBML y XLSX. 268 enlaces locales resueltos. |
| Documentos | 16 fuentes Mermaid coinciden con Markdown. Los SVG se pudieron leer como XML. Las 53 transiciones coinciden en origen, destino y acción con sus diagramas. El PDF de 36 páginas contiene las 50 condiciones de regla, los 67 criterios adicionales y los 11 supuestos principales tras normalizar el texto. |
| Origen R3 | 101 trabajos con horas y costos originales. 66 en piloto, 16 aplazados, 3 de video, 12 de producción y 4 opciones. B60 se divide en dos. Las 44 historias conservan texto y proceso con equivalencia M → E. 15 en piloto, 13 parciales, 14 postergadas y 2 opcionales. |
| Reglas | 54 recomendaciones de 162 opciones coinciden en elección, texto, impacto y sprints. Las 11 decisiones están pendientes. 47 reglas precisan su aplicación. RN18, RN35 y RN36 mantienen exclusiones. 243 vínculos de diseño incluyen 184 comprobaciones directas y 59 relaciones adicionales. |
| Planificación | 67 líneas y 194 dependencias de trabajo. Referencias previas válidas sin ciclos. Sumas por trabajo, sprint y perfil correctas. Ninguna decisión directa se programa después de su tarea. Usar un supuesto temprano no implica aprobación. |
| API | 80 operaciones. 38 incluidas y 11 acotadas, 28 aplazadas y 3 opcionales. Método, ruta, roles, códigos y parámetros coinciden en el perfil. OpenAPI válido, 84 esquemas, 354 ejemplos incluidos errores y 21 casos de perfil con resultado previsto. |
| Persistencia | 19 tablas, 197 columnas y 54 relaciones en DBML. Nombres, tipos y nulabilidad cotejados con el diccionario. Se conciliaron proyecciones de 301 campos, 81 relaciones y 100 transiciones. El DBML es diseño lógico. No se probó una migración. |
| Aceptación | 52 pruebas de origen y 3 adicionales. Selección de 21 íntegras, 13 adaptadas y 3 nuevas. Los 37 casos coinciden con Pruebas-55 y sólo citan operaciones disponibles al integrarlos. Los 15 criterios remiten a trabajos y casos existentes. |
| Libro | 13 hojas. Cotejo de trabajo, calendario, reglas, preguntas, supuestos, acuerdos y pruebas con los CSV. El original indica cero críticos, pruebas y acuerdos con evidencia en Control. Las simulaciones no modificaron el archivo. |

La condición específica S1 se usó como criterio del piloto. La arquitectura R3 rige en las capacidades conservadas. El cuestionario aporta hipótesis. Ninguna decisión se tomó como validada.

## Módulos

| Unidad | Horas | USD equipo | API citadas / activas | Revisión |
| --- | --- | --- | --- | --- |
| E01 | 99 | 2950 | 2 / 13 | Clerk acredita identidad. El vínculo local determina el permiso. Falta cerrar la traducción de acciones y la lectura de PR34. |
| E02 | 242 | 7280 | 6 / 13 | Distinguir guardar, enviar, rechazar y volver a mostrar. Adaptar RN08 y resolver el alcance de tipos. |
| E03 | 104 | 3175 | 2 / 3 | Las medidas comerciales siguen separadas del contorno. Definir la baja inmediata de la entrada exacta. |
| E04 | 265 | 7980 | 5 / 6 | Filtros y descarga dependen de vigencia. Completar la previa, el saludo local y el punto final de medición. |
| E05 | 94 | 2875 | 7 / 8 | Sólo R cierra y rectifica. Probar historia, reserva y combinaciones de visibilidad. El respaldo directo es externo. |
| E06 | 0 | 0 | 0 / 0 | CRM, pedidos y avisos excluidos. RN30 y RN32 se conservan en el backend. Evitar texto personal en E04. |
| E07 | 106 | 3255 | 4 / 5 | La carga y la revocación necesitan una sola definición compartida entre estados, API, almacenamiento y cola. |
| E08 | 0 | 0 | 0 / 0 | Se conserva actividad interna sin tablero. Los intentos del ensayo se registran externamente. |
| E09 | 40 | 1180 | 0 / 0 | Conciliación manual por canal. La baja local no acredita la externa. B60b debe preceder AC3. |
| ET | 564 | 17170 | 1 / 1 | NGINX, web, API y trabajador separados. Verificar la carga, recuperación y vigencia de la evidencia antes de D17. |

ET es transversal. La cita directa se cuenta según la columna API aplicable de Aceptacion-37. Un caso puede citar varias operaciones. La ausencia de cita no implica ausencia de pruebas.

## Compatibilidad con R3

| Área | Referencia | Resultado | Seguimiento |
| --- | --- | --- | --- |
| Acceso | RN04–06/46 · B10/B11/B14–B17/B84 | NGINX, web y API separados. Clerk identifica y la API comprueba membresía. ET_01 requiere autorización local. E01_10 tiene reintento especial con la misma clave. | S13, S16 |
| Datos y mapa | RN10/12/17/30/32 · B12/B22–B25/B90 | PostgreSQL y PostGIS privados. Claves compuestas y consulta al primario. Seis índices parciales quedan como comentarios de diseño. Verificarlos al implementar B12. | S04, S17 |
| Decisiones | RN08/31/33 · B75–B78/B81/B82 | Sólo se prevé activar RN08. Permisos y cálculos siguen en backend. El lote y su reversión requieren D12. | S03, S07, S12 |
| Objetos y cola | RN14/34/48/49 · B86–B88/B48 | Almacén privado compatible con S3. Trabajo transaccional con vencimiento. Conciliar efectos inciertos. Definir clave por revisión y revocación. | S01, S02 |
| Saturación | B84/B89–B93 · B98–B101 | El piloto usa SQL directo. PgBouncer, CDN, límites coordinados con Redis y caché quedan como opciones. Demostrar cupos y reserva para bajas. | S09, S14 |
| Recuperación | RN47/48/50 · B54/B55/B92–B94 | Definir pérdida tolerable, tiempo a manual y plazo de recuperación. Restaurar base, objetos, permisos, trabajos y lote. La etapa distribuida y D18 están fuera del piloto. | S04, S05, S09 |
| Operación | RN01–03/22–24/43/45 · B37/B38/B60a/b/B63/B64 | Sólo copiar o cancelar. Mantener control manual de bajas por canal e intentos. Separar pago por alta, abono y soporte en el acta. | S06, S10, S11 |

## Presupuesto y secuencia por sprint

El plan comprende 966 h de desarrollo a USD 35, 329 de calidad a USD 20 y 219 de producto a USD 25. Son 1.514 h y USD 45.865 de equipo. Trece cargos de USD 57,23 de entorno desde R02 suman USD 743,99. Total de USD 46.608,99 con los supuestos de costo originales.

Se supusieron diez días hábiles y disponibilidad uniforme de 8 h de desarrollo, 2,8 h de calidad y 2 h de producto por día. Para cada trabajo se tomó el mayor tiempo entre los tres perfiles, permitiendo simultaneidad. Se sumaron trabajos encadenados por Requiere y se comparó la ruta más larga con el consumo total de cada perfil. Se usó el mayor valor como mínimo estimado. Los sprints previos se suponen terminados. B63 ocupa diez días de observación.

| Sprint | h D / QA / P | USD total | Días mínimos | Comprobación propuesta |
| --- | --- | --- | --- | --- |
| R01 | 70 / 22 / 20 | 3.390,00 | 10,00 | Aislar muestras, conciliar las once referencias y dejar oculto el caso de 188 ha ante duda. Producto consume las 20 h. |
| R02 | 66 / 22 / 13 | 3.132,23 | 9,36 | B09 antes de B10. Ensayar los seis índices parciales documentados como comentarios y el esquema de ubicación en B12. |
| R03 | 76 / 26 / 18 | 3.687,23 | 9,50 | Acordar topes y evidencia. PR33 debe repetirse al incorporar RN08. Respetar D03 y D06 antes de datos de ensayo. |
| R04 | 76 / 25 / 16 | 3.617,23 | 10,32 | Concentrar disponibilidad en la cadena B14–B18. Probar reactivación, último R y aislamiento con un recurso real. |
| R05 | 80 / 27 / 19 | 3.872,23 | 10,00 | Desarrollo ocupa 80 h. Cerrar retirada de permiso exacto, superficie por clase y precisión antes de implementar filtros. |
| R06 | 74 / 25 / 15 | 3.522,23 | 9,25 | Versionar el contrato RN08 para los tres tipos. Verificar Z05, Z06, Z08 y Z09 antes de promover B77. |
| R07 | 72 / 23 / 11 | 3.312,23 | 9,04 | Resolver clave por revisión y cancelación pendiente. Separar prueba privada de comprobación pública en R09. |
| R08 | 74 / 25 / 20 | 3.647,23 | 10,00 | Producto ocupa 20 h. Distinguir 422 de rechazo editorial, cubrir corrección de venta y retirada con reserva. |
| R09 | 70 / 24 / 14 | 3.337,23 | 8,75 | Completar PR03/04/14/39 con ficha pública, QR y descarga. Comparar mapa y lista sin redondear para filtrar. |
| R10 | 74 / 24 / 13 | 3.452,23 | 9,25 | Medir después de revalidar. Probar recuperación caducada y cancelación sin texto. Aislar cuota para bajas. |
| R11 | 70 / 24 / 16 | 3.387,23 | 8,75 | B82 compara los casos por agencia. B54 requiere umbrales D08. B60a define responsable y evidencia por canal. |
| R12 | 72 / 26 / 13 | 3.422,23 | 9,29 | Vincular ficha de carga a B93. En B94 conciliar bajas, permisos, geometría, copias y política tras restaurar. |
| R13 | 72 / 25 / 19 | 3.552,23 | 10,50 | B56 → B60b → B57 → B59 → B61. Reservar tiempo de firmas. Cerrar D10 antes de D17 y verificar candidata. |
| R14 | 20 / 11 / 12 | 1.277,23 | 13,00 | Mantener los diez días y los doce pares. Validar intentos y abrir ventana de análisis B64 después del corte. |

| Sprint | Cadena | Cálculo |
| --- | --- | --- |
| R04 | B14 → B15 → B16 → B17 → B18 | 2 + 2,5 + 2,25 + 1,0714 + 2,5 = 10,32 días redondeados. |
| R13 | B56 → B60b → B57 → B59 → B61 | 2 + 1 + 2,5 + 2,5 + 2,5 = 10,50 días antes de esperas externas. |
| R14 | B63 → B64 | 10 días de muestra y 3 de análisis si producto dedica 2 h diarias. Con dedicación completa, B64 necesita al menos un día tras el corte. Sus USD 510 están incluidos. |

El resultado depende de la agenda. Concentrar horas en días concretos puede cambiarlo. Un mínimo de diez días o menos tampoco garantiza viabilidad. No se suman desbordes ni se imputan costos nuevos. El plan ya advierte que B64 puede pasar de la semana 28.

## Revocación de fotos

Las líneas continuas reproducen acciones documentadas. El trazo punteado indica la pregunta de PR39 y no constituye una transición aprobada. [Fuente editable](diagramas/Revocacion.mmd) · [Versión gráfica](diagramas/Revocacion.svg)

```mermaid
flowchart TB
    A["E07_01 · Carga privada"] --> P["Pendiente"]
    P -->|Procesar| L["Listo"]
    P -->|Fallar| F["Fallido"]
    L -->|Autorizar| U["Autorizado"]
    L -->|Descartar| X["Revocado"]
    U -->|Revocar| X
    P -.-> Q["PR39 · Revocar durante el proceso"]
    Q -.-> W["Falta definir la transición y el resultado del intento"]
    classDef gap fill:#fff1d7,stroke:#b56b10,color:#673b0c
    class Q,W gap
```

## Hallazgos y criterios de cierre

### S01 · La revocación durante el proceso carece de transición

**P0 · Contradicción interna · E07 · ET**  
R07 · B27/B88 · Responsable sugerido · Backend y QA

PR39 exige revocar mientras se genera el derivado. Desde Pendiente sólo se puede pasar a Listo o Fallido. Revocado se alcanza desde Listo o Autorizado. El paso 2 pide verificar el derecho antes de confirmar la copia y el paso 3 lo concede después.

La primera carga no ofrece una secuencia reproducible para PR39. Dos equipos podrían resolver de forma opuesta una baja con un trabajador en curso.

**Cambio propuesto**  
Separar la aptitud técnica de la autorización de difusión. Especificar la cancelación de una carga pendiente por R y su precedencia sobre todo intento. Si se pretendía regenerar una copia, documentar ese flujo y su estado inicial.

**Comprobación de cierre**  
Pausar antes de confirmar, cancelar, reanudar el intento actual y uno vencido. Ninguno habilita descarga. Repetir tras restaurar. Probar también una revocación posterior al permiso.

**Referencias** · modulos/E07.md · pasos 1–3 y caso S1 | Transiciones.csv E07 | E07_05 | PR39 · B81, B93 · RN14/49

### S02 · La carga desconoce la revisión que debe identificar

**P0 · Incompatibilidad entre capas · E02 · E07 · ET**  
R07 · B86/B88 · Responsable sugerido · Arquitectura y datos

B86 exige separar originales por agencia y revisión. E07_01 sólo recibe agencia, clave idempotente y bytes. La carga ya crea el trabajo. Archivo no identifica revisión. El vínculo foto_revision puede unir un archivo a varias revisiones después. B88 exige una salida por revisión y encargo.

La API no proporciona al trabajador la revisión al crear la clave. Queda ambiguo si revocar un archivo compartido corta el acceso en una o en todas las revisiones.

**Cambio propuesto**  
Acordar un diseño único. Se propone recepción privada por agencia y archivo, asociación explícita y derivado por revisión al vincular. Alternativamente exigir revisión en la carga. Fijar el alcance de la baja y ajustar B86, B88, API y claves juntos.

**Comprobación de cierre**  
Vincular una imagen a dos revisiones autorizadas. Repetir la carga y revocar con una tarea pendiente. Acreditar el número de copias y qué enlaces se invalidan en ambas revisiones.

**Referencias** · R3 Infraestructura.md § Objetos | B86, B88 | E07_01, E02_08, E07_05 | Diccionario.csv archivo, foto_revision, trabajo.recurso_id | RN14

### S03 · El modelo RN08 de R3 no satisface los casos de S1

**P0 · Incompatibilidad reproducida · E02 · E03 · E07 · ET**  
R06 · B75–B78 · Responsable sugerido · Producto y responsable de ZEN

El laboratorio ilustrativo de R3 acepta una casa con foto y sin cubierta y pide foto a la casa con cubierta de Z06. Z08 y Z09 se reducen a los mismos hechos y devuelven sólo superficie. En S1 el primero debe señalar también fracción. R3 ya advertía que había que ampliar el contrato.

Copiar el ejemplo de R3 invertiría dos decisiones de casa y perdería un motivo del lote. S1 especifica resultados, pero el paquete revisado no contiene un modelo sustitutivo ejecutable.

**Cambio propuesto**  
Versionar el contrato S1 con tipo, medida confirmada de la clase correcta y fracción confirmada cuando corresponda. Devolver una lista de faltantes. Mantener en backend autorización, vigencia, precios y aprobación. Registrar lote por agencia.

**Comprobación de cierre**  
Comparar los nueve casos en A y B con la misma asignación en API y trabajador. Z06 debe admitir texto, Z08 listar dos motivos y Z09 sólo uno. Ensayar reversión y caída sin bloquear ocultación.

**Referencias** · R3 ZEN/Politicas.md § 1 y laboratorio/RN08.json, contratos.json | Publicacion.md Z05, Z06, Z08, Z09 | D04, D12 · PR21/23/30/32

### S04 · La reducción inmediata de precisión queda sin circuito

**P0 · Vacío operativo · E02 · E03 · E04**  
R05 y R08 · B22/B23/B29 · Responsable sugerido · Producto y backend

E03 pide ocultar la navegación de inmediato si hay riesgo. RN15 mantiene publicada la revisión anterior al editar. El lugar pertenece a una revisión y el permiso E02_10 se modifica en borrador. Existe ocultación inmediata de la oferta, pero falta exigirla o definir otro mecanismo para este caso.

Una edición correcta en el borrador podría dejar la entrada anterior visible hasta una nueva aprobación. El análisis identifica la ambigüedad documental, sin evidencia de exposición real.

**Cambio propuesto**  
Ante retiro del permiso exacto, usar la ocultación inmediata por R y bloquear volver a mostrar la versión anterior. Verificar permiso y versión en cada lectura. Reabrir con revisión depurada y aprobación explícita. Definir qué pasa si lo detecta O o S.

**Comprobación de cierre**  
Con dos teléfonos y ZEN fuera de servicio, reducir la precisión de una ficha publicada. Comprobar ficha, QR, mapa, preparación y descarga. Reintentar mostrar la versión vieja antes y después de restaurar.

**Referencias** · Transiciones.csv E03 Exacta → Aproximada, E02R | RN10/12/15/23/38 | E03_02, E02_10, E02_13 | A04, PR08 | ubicacion.revision_id

### S05 · La candidata no vincula toda la evidencia del ensayo

**P1 · Limitación reproducida · ET · E07 · E09**  
R11–R13 · B57/B59/B61 · Responsable sugerido · QA y responsable del servicio

La señal de revisión comprueba cinco tareas, ocho críticos, pruebas y acuerdos. En memoria llegó a «Evaluar con Romero» con B94 bloqueado y 18 versiones RN08 distintas. Al cambiar V7 a V8 se reinician conteos, pero actualizar sólo la versión de críticos y pruebas restablece la señal con las mismas actas.

El libro avisa que la revisión es humana. La señal favorable puede ocultar una contradicción entre recuperación, lote, versión y firmas. La planilla nunca otorga autorización.

**Cambio propuesto**  
Vincular candidata, lote esperado por agencia, acta, D08, D12, dos conformidades D17 y evidencias de B57/B59/B61. Un bloqueo de antecedentes o cambio de versión debe exigir conciliación. Mantener validación humana.

**Comprobación de cierre**  
Repetir V7 → V8 conservando las actas previas. Exigir pendiente si falta una firma, cambia un lote sin aceptación o B94 queda bloqueado. Una discrepancia RN08 debe seguir dando Detener.

**Referencias** · Plan.md § Uso del libro | Control C12:C15 y C24, Tarifas C20:C21, RN08 I:L, Trabajo R:S | RN47/48/50 · D08/D12/D17

### S06 · Los doce pares pueden quedar sin intentos trazables

**P1 · Limitación reproducida · E04 · E08 · E09**  
R13–R14 · B61/B63/B64 · Responsable sugerido · Producto y QA

La consolidación es manual. Con doce filas favorables y referencias, Intentos vacío no detuvo la señal. Repetir C01 en las doce filas también permitió evaluar. Doce tiempos piloto iguales a cero resultaron admisibles en otra simulación.

La mediana puede reflejar filas duplicadas, exclusiones invisibles o tiempos sin respaldo. Cero merece revisión explícita cuando significa un dato faltante.

**Cambio propuesto**  
Conciliar los identificadores únicos con el protocolo D10, cuatro por tipo, orden alternado e intentos de ambos métodos. Sumar errores y minutos de todos los intentos. Exigir explicación para valores atípicos y sustituciones.

**Comprobación de cierre**  
Introducir duplicado, omitir un método e incluir una repetición fallida seguida de éxito. Bloquear pares incompletos y conservar el tiempo, los fallos y el esfuerzo previos en el balance.

**Referencias** · RN02/03 · D10-01 a D10-08 | Plan.md § Uso del libro | Casos B7:S18, Intentos B7:K54, Control C16:C24

### S07 · Una previa con faltantes admite una ficha completa

**P1 · Brecha de contrato reproducida · E02 · E04**  
R08 · B28/B29 · Responsable sugerido · API y QA

E02_11 prohíbe devolver ficha con faltantes. El esquema permite simultáneamente faltantes con vigencia pendiente y una ficha. Ficha también valida una casa con terreno sin cubierta. Los ejemplos aportados pasan porque no prueban estas combinaciones.

Un cliente generado desde el contrato podría presentar como difundible un contenido incompleto. El backend puede imponerlo, pero el esquema no detecta la regresión.

**Cambio propuesto**  
Prohibir ficha cuando faltantes tenga elementos. Condicionar las medidas por tipo para la ficha elegible. Mantener borradores incompletos y validar la confirmación real en dominio. Distinguir el 422 de un rechazo editorial motivado.

**Comprobación de cierre**  
Z05 debe guardar borrador, devolver previa sin ficha y bloquear envío con 422 sin pasar a Rechazada. En Z06 la falta de fotos por sí sola no bloquea.

**Referencias** · E02_11, E02_12 | openapi.json VistaPrevia, Ficha | Publicacion.md y diagrama | RN08/15/19 | PR21 · T01/T02

### S08 · Las horas disponibles no garantizan el orden del plan

**P1 · Riesgo condicionado · E01 · E02 · ET · E09**  
R04, R13 y R14 · Responsable sugerido · Planificación y responsables de perfil

Con 8 h de desarrollo, 2,8 h de QA y 2 h de producto por día, la secuencia de R04 exige al menos 10,32 días y la de R13 10,50. R14 exige 10 días de observación y 3 para B64 a ese ritmo. El plan ya advierte del posible desborde de B64.

Los totales por sprint caben en los cupos. La fecha de inicio y el cierre comercial siguen condicionados a la agenda diaria, los relevos y el tiempo de las firmas.

**Cambio propuesto**  
Reservar bloques reales de QA y producto antes de fijar fecha. Recalcular con el calendario nominal, concentrar horas en B17 y B61 y reservar después del corte la ventana B64. Si no alcanza, reprogramar sin recortar controles.

**Comprobación de cierre**  
Resolver las cadenas con las disponibilidades confirmadas. Con ocho horas por perfil dedicadas al cierre, B64 aún necesita una jornada después del corte. Sus USD 510 ya están incluidos.

**Referencias** · Plan.md § Costos y condición para programar el cierre | Calendario-14.csv | Backlog-14.csv B14–B18, B56/B60b/B57/B59/B61, B63/B64

### S09 · La carga de aceptación carece de condición previa explícita

**P1 · Trazabilidad incompleta · ET · E04 · E07**  
R10–R12 · B91/B92/B93 · Responsable sugerido · Responsable técnico y operaciones

R3 exige documentar antes de B93 carga, cupos, vencimientos, umbrales por ruta, canal y responsable. B93 no figura entre los trabajos directos o adicionales de D02. Sus supuestos son D07 y D08. Hay pruebas de saturación y alertas, sin un vínculo explícito con esa ficha aprobada.

Dos ejecuciones con cargas distintas pueden parecer igualmente satisfactorias. Las tres metas de recuperación D08 no sustituyen el perfil de saturación.

**Cambio propuesto**  
Asignar a D02 una ficha de carga versionada y exigirla en B93. Acordar volumen por agencia, concurrencia, duración, cuotas, tiempos, reintentos, reserva para bajas y umbrales por ruta. Registrar canal y guardia con B92.

**Comprobación de cierre**  
Con la ficha aprobada, saturar A, pausar un consumidor, retirar en A y consultar en B. Comparar con límites, verificar 429/503, reclamación de trabajo y normalización. Sin ficha registrar pendiente.

**Referencias** · R3 Especificacion-funcional/Infraestructura.md § Configuración por aprobar | Decisiones.csv D02/D08 | B84, B87, B91–B94 | PR43/44/45

### S10 · La respuesta preparada puede omitir texto y enlace

**P1 · Brecha de contrato reproducida · E04 · E09**  
R10 y R14 · B37/B38/B63 · Responsable sugerido · Producto y API

B37 exige revisar texto y enlace. Preparacion acepta preparada o habilitada sin ambos campos. Habilitacion sí los exige al habilitar, con nombre enlace en lugar de url. Falta asociar inequívocamente el fin de la medición a la última comprobación.

Un cliente puede iniciar la medición con una previa incompleta o detenerla antes del control de vigencia. El tiempo ahorrado cambiaría entre evaluadores.

**Cambio propuesto**  
Exigir texto y URL en las respuestas válidas que sirven de previa, o definir su reconstrucción. Documentar el mapeo url/enlace. Para D10 se propone detener el reloj al obtener la habilitación vigente con ambos datos correctos, antes de cualquier envío.

**Comprobación de cierre**  
Preparar y cambiar el precio desde otro teléfono. E04_05 y E04_06 deben descartar contenido anterior. Incluir la corrección en el tiempo y cancelar sin texto ni enlace.

**Referencias** · RN01/22/23 · D10-02 | E04_04–06 | openapi.json Preparacion, Habilitacion | B37/B38 | PR10 · T03/T04/T13/T14

### S11 · El saludo local también viaja en el contrato de salida

**P1 · Contradicción de alcance · E04 · E06**  
R10 · B37/B38 · Responsable sugerido · Producto y API

B37 limita la adaptación del saludo al dispositivo. Salida acepta hasta 160 caracteres enviados al servidor, incluso al cancelar. Se validó una cadena sintética que imitaba un destinatario. La propiedad destinatario explícita sí se rechaza.

El esquema abre una vía innecesaria para transmitir texto que RN24 excluye. Que valide su forma no prueba que el servicio lo acepte, registre o conserve.

**Cambio propuesto**  
Retirar saludo del cuerpo en S1 y resolver un saludo predefinido localmente después de la revalidación. Si se necesita en servidor, acordar un catálogo cerrado y cambiar la regla de forma explícita.

**Comprobación de cierre**  
Extender AC2 con saludo en copiar y cancelar. Verificar que el flujo normal no envíe texto libre ni guarde datos de destinatarios en solicitud, trazas o actividad.

**Referencias** · RN22/24/28 · B37 C1 · AC2 | E04_06 Salida.saludo | modulos/E04.md | T05–T07

### S12 · Seis tipos admitidos y sólo tres decisiones de publicación

**P1 · Alcance sin resolver · E02 · E03 · ET**  
R04–R06 · B18/B76/B77 · Responsable sugerido · Producto y ZEN

El catálogo conserva campo, casa, lote, loteo, departamento y local. S1 modela sólo tres. B76 bloquea tipos inválidos, pero un tipo válido del catálogo sin regla de piloto no es necesariamente un dato inválido. El loteo es agrupador.

Backend y motor pueden discrepar entre admitir el borrador, devolver error de negocio y fallar por configuración ausente.

**Cambio propuesto**  
Documentar una tabla por tipo y acción. Se recomienda conservar los datos previos, impedir difusión fuera de los tres tipos y separar el agrupador. Diferenciar tipo fuera del piloto, dato inválido y paquete no disponible.

**Comprobación de cierre**  
Intentar alta, guardado, previa, envío y mostrar para los seis tipos. Verificar que un agrupador no produzca stock ni reciba por analogía las reglas de lote.

**Referencias** · RN08/09/37 | Publicacion.md | Tipo, AltaBien, Inmueble en Diccionario.csv | B76/B77 | PR21

### S13 · La aceptación sólo cita directamente 27 de 49 operaciones

**P2 · Cobertura documental · E01 · E02 · E03 · E04 · E05 · E07**  
R04–R13 · B17/B57 · Responsable sugerido · QA por módulo

De las 49 operaciones, 22 carecen de cita directa en los 37 casos. PR34 afirma denegar un recurso de A, pero cita sólo cambio de vínculo y sesión. PR08 modifica un contorno sin citar la lectura privada para comparar el acceso. PR01 sí aporta cobertura posterior de aislamiento.

Una precondición o una prueba de tarea puede cubrirlas indirectamente. El recuento de casos aprobados no permite saber cuál verificó el resultado de cada operación.

**Cambio propuesto**  
Crear un índice de evidencia por operación. Priorizar E01_03/10, E02_10, E03_02, E04_05 y E05_07. En PR34 agregar una lectura real en A y B. En PR08 verificar con E03_01 antes y después. Justificar cualquier exclusión.

**Comprobación de cierre**  
Repetir la matriz con enlaces a prueba, comprobación o exclusión motivada. El objetivo es demostrar las decisiones sensibles, sin crear necesariamente 22 pruebas independientes.

**Referencias** · Aceptacion-37.csv columna API aplicable | Matriz-80.csv | PR01/07/08/10/34 | A01/A04/A10

### S14 · Los criterios públicos llegan antes que sus rutas

**P2 · Secuencia de aceptación · E02 · E04 · E07**  
R07–R09 · B27/B29/B32/B33 · Responsable sugerido · Planificación y QA

B27 ya pide probar una dirección de descarga anterior. B29 exige observar la versión pública y B32 bloquear enlaces. La ficha y la descarga públicas se programan en R09. Las integraciones PR03, PR04, PR14 y PR39 ya esperan hasta ese sprint.

Las tareas tempranas pueden darse por aceptadas con pruebas internas aunque el recorrido público todavía no exista. El problema está en la definición de terminado.

**Cambio propuesto**  
Separar aceptación interna con adaptador de prueba y aceptación de extremo a extremo en R09. Hacer visible el saldo de verificaciones en B33/B89 y repetirlo en B57 sin duplicar estimaciones.

**Comprobación de cierre**  
Revocar, ocultar y retirar desde R sobre una publicación real de ensayo. Comprobar enlaces anteriores, caché, 404 y 410 según estado y ausencia del original.

**Referencias** · B27 R07, B29 y B32 R08 | E04_02, E04_03 R09 | PR03/04/14/36/39

### S15 · Las correcciones de importes quedan fuera de PR07

**P2 · Cobertura de negocio · E05 · E08**  
R08 · B31 · Responsable sugerido · Producto y QA

PR07 ensaya venta de USD 12.500, reoferta, consumo de reserva y consulta. No cita E05_07 ni pide una segunda versión con motivo. La especificación sí contempla completar una venta sin importe y rectificarla.

El historial podría perder su primera versión o aceptar una corrección sin motivo aunque PR07 resulte conforme.

**Cambio propuesto**  
Ampliar la batería de B31 con importe inicialmente ausente, corrección posterior y concurrencia. Mantener el respaldo de cierre directo en el acta externa prevista y el importe limitado a R.

**Comprobación de cierre**  
R agrega y rectifica una venta con motivo. Comprobar versiones, importe anterior y rechazo de una versión obsoleta. O no puede leer ni corregir y un alquiler no admite importe de venta.

**Referencias** · RN26/27/40 | modulos/E05.md paso 4 | E05_06/07 | importe_cierre | PR07, A10

### S16 · La vuelta de suspensión y la denegación usan otros verbos

**P2 · Ambigüedad de contrato · E01**  
R04 · B14/B16/B17 · Responsable sugerido · API y QA

El flujo usa reactivar desde Suspendida y denegar desde Pendiente. El contrato admite activar, suspender, revocar y perfil. La matriz no establece la equivalencia para esos dos estados.

Dos clientes pueden enviar verbos distintos para la misma acción o permitir que una revocación se deshaga como una suspensión.

**Cambio propuesto**  
Mapear explícitamente activar desde Suspendida a reactivar y revocar desde Pendiente a denegar, si producto acepta. Enumerar estados iniciales válidos, nuevo estado y rechazo. Mantener la protección del último R.

**Comprobación de cierre**  
Cubrir activación inicial, reactivación, denegación y revocación definitiva. Un vínculo revocado requiere nueva invitación. Probar dos cambios concurrentes del último R.

**Referencias** · Transiciones.csv E01 | E01_13 CambiarMiembro.accion | RN05/06 | PR01/02/34

### S17 · Falta cerrar los límites del cálculo y los filtros

**P2 · Decisión pendiente de precisión · E02 · E03 · E04**  
R05 y R09 · B20/B34/B35 · Responsable sugerido · Producto y datos

La comparación previa al redondeo está clara. El total de 15.000 m² a USD 100,01/ha es 150,015. Importe sólo admite dos decimales positivos. Falta fijar desempate y salida subcentavo. Los parámetros moneda y medida son opcionales incluso con topes.

Dos presentaciones pueden mostrar cifras distintas o aplicar clases incompatibles cuando faltan moneda y tipo de superficie. El ejemplo no implica un precio real de Romero.

**Cambio propuesto**  
Conservar el decimal preciso para filtros. Acordar con D04 redondeo de presentación, tratamiento de menos de un centavo y topes sin moneda o medida. Se propone exigir la unidad aplicable sin inferirla.

**Comprobación de cierre**  
El tope USD 150,01 excluye el ejemplo y USD 150,02 lo incluye. Probar también total 0,0001, monto a consultar, dos topes, clase ausente y paridad mapa/lista.

**Referencias** · RN17/30/32 · D04-04/05 | datos/Modelo.md § Precio | Importe, Area, Ficha.total, E04_01 | PR11/24 · T10–T12

### S18 · Los estados comerciales admiten combinaciones sin resolver

**P2 · Regla incompleta · E02 · E05**  
R08 · B29–B32 · Responsable sugerido · Producto y Romero

La oferta nace disponible y en borrador. El cierre directo parte de disponible, sin enumerar visibilidades. La retirada sólo modifica la visibilidad y es terminal. En Oculta → Retirada la fila tampoco repite la condición de resolver una reserva que sí exige la API.

No queda claro si una venta privada puede cerrar un borrador, una oculta o una ya retirada. La regla global exige resolver toda reserva antes de retirar, incluso si la oferta se ocultó.

**Cambio propuesto**  
Validar con Romero una matriz visibilidad × disponibilidad × acción. Hasta decidir, proponer bloqueo de cierres en borrador y retirada y tratamiento explícito de ocultas. Conservar la condición global de reserva.

**Comprobación de cierre**  
Intentar ocultar una reservada y luego retirarla sin liberar. Debe denegarse. Acordar y comprobar el resultado de un cierre directo respaldado para cada visibilidad y operación.

**Referencias** · Transiciones.csv E02, E05 y E05R | RN15/16/25 | E02_13, E05_04 | D01/D05 | PR05/07

### S19 · Una fila incompleta reduce el costo sin advertencia

**P2 · Limitación reproducida · ET · planificación**  
Antes de reestimar · R01–R14 · Responsable sugerido · Responsable del plan

En una simulación se borró el esfuerzo de desarrollo de B01. El libro mostró 1.508 h y USD 45.655 de equipo. En otra, asignarla a R99 dejó 1.497 h y USD 45.390. El control de capacidad siguió «Dentro». El original totaliza correctamente.

La validación de tarifas detecta vacíos, pero una fila incompleta o desplazada puede subestimar una futura propuesta si se permite editar esos campos.

**Cambio propuesto**  
Validar identificadores, sprints admitidos y tres esfuerzos numéricos no negativos. Conciliar la suma de Trabajo con Calendario, mostrar cambios contra el corte S1 y proteger las columnas estructurales.

**Comprobación de cierre**  
Borrar G7 o sustituir C7 por R99 debe disparar revisión. Reponer 6 h y R01 devuelve 1.514 h y USD 46.608,99. Un cero de trabajo legítimo debe distinguirse de un vacío.

**Referencias** · Control C7:C11 | Trabajo B7:K73 | Tarifas C7:C15 | Calendario | observaciones horasA y sprintA

### S20 · Las referencias históricas pueden confundirse con S1

**P2 · Mezcla de versiones · ET · E04 · todos los módulos**  
Antes de distribuir el paquete · Responsable sugerido · Responsable documental

El índice dirige a la auditoría de R14. Impacto-transiciones conserva «copiar o abrir» de R3 para E04 y a la vez incorpora cuatro condiciones adaptadas de S1 en E02R y E05. Transiciones y E04.mmd sólo permiten copiar como salida habilitada. La arquitectura y el cuestionario están fuera del ZIP.

Quien consulte sólo el índice o importe el archivo de origen podría interpretar hallazgos históricos como actuales o reabrir un canal excluido.

**Cambio propuesto**  
Identificar el antecedente en el propio enlace. Añadir versión y procedencia a columnas de impacto, un índice de vigencia y huellas de las fuentes R3, R14 y cuestionario. Usar Transiciones.csv para la máquina del piloto.

**Comprobación de cierre**  
Desde el paquete aislado, un lector debe distinguir antecedentes de reglas activas, identificar el perfil de arquitectura y confirmar que E04 sólo permite copiar o cancelar.

**Referencias** · LEEME.md | Auditoria.md, Hallazgos.csv F01–F12 | Impacto-transiciones.csv E04 | Transiciones.csv, E04.mmd | Cambios.md

## Pruebas reproducidas

### ZEN Engine

Se ejecutó RN08.json del laboratorio R3 con ZenEngine. Z05 incorpora una foto apta para aislar la falta de cubierta. En Z08 y Z09 el contrato anterior no tiene indicador de fracción. Los cinco contrastes sintéticos no reemplazan los dieciocho de B82.

| Caso | Tipo | Foto apta | Medida apta | Laboratorio R3 | Requisito S1 |
| --- | --- | --- | --- | --- | --- |
| Z05 | casa | Sí | No | CONFORME / minimos_tipo | Variante con foto. Pedir cubierta. |
| Z06 | casa | No | Sí | COMPLETAR / foto | Admitir texto con cubierta, sin foto. |
| Z08 | lote | No | No | COMPLETAR / superficie_m2 | Indicar fracción y superficie. |
| Z09 | lote | No | No | COMPLETAR / superficie_m2 | Indicar sólo superficie. |
| Z01 | campo | No | Sí | CONFORME / minimos_tipo | No pedir superficie adicional. |

### OpenAPI

Se utilizó Swagger Parser y se validaron los esquemas desreferenciados con Ajv 2020 y formatos. Admite significa que el esquema acepta la estructura. La autorización, las medidas confirmadas y la elegibilidad se verifican además en el dominio. T08 y T09 requieren contexto y no prueban una exposición.

| Caso | Esquema | Entrada sintética | Resultado |
| --- | --- | --- | --- |
| T01 | VistaPrevia | Previa con una ficha y un faltante de vigencia. | Admite |
| T02 | Ficha | Casa con terreno y sin cubierta. | Admite |
| T03 | Preparacion | Preparada sin texto ni URL. | Admite |
| T04 | Preparacion | Habilitada en Preparacion sin texto ni URL. | Admite |
| T05 | Salida | Copiar con saludo que imita un dato personal. | Admite |
| T06 | Salida | Cancelar con saludo. | Admite |
| T07 | Salida | Copiar con propiedad destinatario. | Rechaza |
| T08 | Lugar | El mismo punto se declara privado y público en zona. | Admite |
| T09 | Lugar | Exacta sin confirmación, sin navegación ni entrada. | Admite |
| T10 | Importe | Importe 150.015. | Rechaza |
| T11 | Importe | Importe 0.00. | Rechaza |
| T12 | Importe | Importe 150.02. | Admite |
| T13 | Preparacion | Preparación cancelada con texto. | Rechaza |
| T14 | Habilitacion | Habilitación sin texto ni enlace. | Rechaza |

### Control

Se importó el libro en memoria con Artifact Tool. No se utilizó Excel de escritorio. Simulación solo5 con V7, diez días, compromiso, referencias ficticias y sin incidentes. 37 pruebas, ocho críticos y once decisiones favorables. Se aceptaron sólo B09, B60b, B57, B59 y B61. B94 bloqueado. Se consignaron 18 lotes distintos como conformes, doce pares correctos de 100 y 70 segundos, sin errores, con tres y dos minutos de Romero y cero de Coevo. Intentos vacío.

| Caso | Variación | C15 · inicio | C24 · decisión |
| --- | --- | --- | --- |
| original | Sin modificaciones. | Pendiente | Faltan pares |
| solo5 | Cinco trabajos aceptados. B94 bloqueado. Candidata V7, lotes diferentes, Intentos vacío. | Revisar acta | Evaluar con Romero |
| cambio | Sobre solo5, cambiar sólo candidata a V8. | Pendiente | Falta evidencia |
| soloPruebasV8 | Sobre cambio, ajustar sólo versiones de Críticos y Pruebas a V8. Actas anteriores. | Revisar acta | Evaluar con Romero |
| tarifa | Sobre solo5, quitar la tarifa de desarrollo. | Pendiente | Falta evidencia |
| diferencia | Sobre solo5, marcar RN08 L10 como Diferencia. | Detener | Detener |
| empeora | Sobre solo5, poner dos errores y ocho minutos de Romero en cada respuesta piloto. | Revisar acta | Revisar |
| horasA | Sobre solo5, quitar Trabajo G7. | Revisar acta | Evaluar con Romero |
| sprintA | Sobre solo5, sustituir Trabajo C7 por R99. | Revisar acta | Evaluar con Romero |
| repetidoA | Sobre solo5, sustituir los doce códigos por C01. | Revisar acta | Evaluar con Romero |
| cero | Sobre solo5, fijar los doce tiempos piloto en cero. | Revisar acta | Evaluar con Romero |

Al aumentar los errores en 24 y sumar 60 minutos de esfuerzo, el tiempo quedó «Alcanzada» y la señal general pasó a «Revisar». Una diferencia de lote activó «Detener». Conservar ambos controles.

## Fuentes y vigencia

B60a prepara la guía y B60b la ensaya después de B56. La secuencia actual corrige el problema F01 del antecedente R14. Las relaciones de diseño adicionales no suman dependencias de ejecución. Los títulos históricos de A09 y del inventario de impacto no habilitan mensajería. Para S1 rigen la copia y la cancelación.

La huella SHA-256 del ZIP leído es 5f693b0719da5ab5d0254d8480e6d29b7355802319d1789e95c025b33b838a67. El inventario prueba identidad local entre copia y ZIP, sin certificar autoría. Se contrastaron fuente, XML y transiciones, sin evaluar visualmente cada SVG original. Las referencias por fila o esquema remiten a los archivos originales. Las recomendaciones no modifican la versión revisada.

## Anexos

- [Cobertura-API](Cobertura-API.csv)
- [Criterios](Criterios.csv)
- [Decisiones](Decisiones.csv)
- [Evidencia-por-hallazgo](Evidencia-por-hallazgo.csv)
- [Fuentes](Fuentes.csv)
- [Hallazgos](Hallazgos.csv)
- [Historias](Historias.csv)
- [Inventario](Inventario.csv)
- [Modulos](Modulos.csv)
- [Pruebas-contrato](Pruebas-contrato.json)
- [Pruebas-libro](Pruebas-libro.csv)
- [Pruebas-ZEN](Pruebas-ZEN.csv)
- [Reglas](Reglas.csv)
- [Secuencia-67](Secuencia-67.csv)
- [Sprints](Sprints.csv)

[Informe de lectura en PDF](Auditoria-R14-S1.pdf). Los CSV usan UTF-8 y separador de punto y coma.
