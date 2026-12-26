# Resolución de los veinte hallazgos · R14-S2

**Romero · Arquitectura R3 · Propuesta interna.** Las once decisiones siguen pendientes. Para iniciar se exige evidencia y doble conformidad D17.

[Índice](LEEME.md) · [Resolución de auditoría](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Supuestos](Supuestos.md)

Cada corrección describe el diseño de S2. Quedan pendientes ejecución en el sistema, aprobación y evidencia humana. Las prioridades de esta página corresponden a la auditoría de S1. Los ocho críticos originales siguen en B09 y B57.

[Registro completo](trazabilidad/Resolucion-20.csv) · [Verificaciones documentales](Verificacion.md)



## S01 · P0 · La revocación durante el proceso carece de transición

**Backend y QA · R07, R11, R12**

Revocar también en Pendiente. El intento tardío no habilita ninguna descarga.

Trabajo B27, B88, B81, B93 · Reglas RN14, RN49 · Casos relacionados PR39, AC8

**Comprobación exigida**

Pausar antes de confirmar, cancelar, reanudar el intento actual y uno vencido. Ninguno habilita descarga. Repetir tras restaurar. Probar también una revocación posterior al permiso.


## S02 · P0 · La carga desconoce la revisión que debe identificar

**Arquitectura y datos · R02, R07**

Exigir X-Revision-Id en la carga y verificar la relación compuesta de origen y el alcance de las revocaciones.

Trabajo B12, B26, B86, B88 · Reglas RN14, RN49 · Casos relacionados PR36, AC8

**Comprobación exigida**

Vincular una imagen a dos revisiones autorizadas. Repetir la carga y revocar con una tarea pendiente. Acreditar el número de copias y qué enlaces se invalidan en ambas revisiones.


## S03 · P0 · El modelo RN08 de R3 no satisface los casos de S1

**Producto y responsable de ZEN · R06, R11**

Ejecutar RN08-S2.1 con hechos mínimos y lista completa de faltantes. Comparar agencia, versión y servicio.

Trabajo B75, B76, B77, B78, B82 · Reglas RN08, RN39 · Casos relacionados PR21, PR23, PR30, PR32

**Comprobación exigida**

Comparar los nueve casos en A y B con la misma asignación en API y trabajador. Z06 debe admitir texto, Z08 listar dos motivos y Z09 sólo uno. Ensayar reversión y caída sin bloquear ocultación.


## S04 · P0 · La reducción inmediata de precisión queda sin circuito

**Producto y backend · R05, R08, R12**

Usar proteger_ubicacion sin ZEN. Registrar barrera y rechazar cualquier reapertura de la revisión previa.

Trabajo B22, B23, B29, B32, B94 · Reglas RN10, RN15, RN38 · Casos relacionados PR08, AC7, PR46

**Comprobación exigida**

Con dos teléfonos y ZEN fuera de servicio, reducir la precisión de una ficha publicada. Comprobar ficha, QR, mapa, preparación y descarga. Reintentar mostrar la versión vieja antes y después de restaurar.


## S05 · P1 · La candidata no vincula toda la evidencia del ensayo

**QA y responsable del servicio · R12, R13**

Exigir toda la cadena R01–R13, candidata, lotes, actas y ambas firmas. Repetir cambio de versión y B94 bloqueado en Control.

Trabajo B57, B59, B61, B94 · Reglas RN47, RN48, RN50 · Casos relacionados PR46

**Comprobación exigida**

Repetir V7 → V8 conservando las actas previas. Exigir pendiente si falta una firma, cambia un lote sin aceptación o B94 queda bloqueado. Una discrepancia RN08 debe seguir dando Detener.


## S06 · P1 · Los doce pares pueden quedar sin intentos trazables

**Producto y QA · R13, R14**

Consolidar intentos y contrastar códigos, tipo, orden, evidencia y tiempos positivos. Probar duplicados y registros ausentes en Control.

Trabajo B61, B63, B64 · Reglas RN02, RN03 · Casos relacionados AC3

**Comprobación exigida**

Introducir duplicado, omitir un método e incluir una repetición fallida seguida de éxito. Bloquear pares incompletos y conservar el tiempo, los fallos y el esfuerzo previos en el balance.


## S07 · P1 · Una previa con faltantes admite una ficha completa

**API y QA · R08**

Prohibir ficha si hay faltantes y exigir superficie según tipo. Un 422 no rechaza editorialmente.

Trabajo B28, B29 · Reglas RN08, RN15, RN19 · Casos relacionados PR21

**Comprobación exigida**

Z05 debe guardar borrador, devolver previa sin ficha y bloquear envío con 422 sin pasar a Rechazada. En Z06 la falta de fotos por sí sola no bloquea.


## S08 · P1 · Las horas disponibles no garantizan el orden del plan

**Planificación y responsables de perfil · R04, R13, R14**

Reservar dedicación por bloques en R04 y R13. Confirmar con D10 la ventana de cierre posterior al décimo día.

Trabajo B14, B17, B56, B60b, B61, B63, B64 · Reglas RN02, RN50 · Casos relacionados AC3

**Comprobación exigida**

Resolver las cadenas con las disponibilidades confirmadas. Con ocho horas por perfil dedicadas al cierre, B64 aún necesita una jornada después del corte. Sus USD 510 ya están incluidos.


## S09 · P1 · La carga de aceptación carece de condición previa explícita

**Responsable técnico y operaciones · R10, R12**

Exigir ficha D02 aprobada y alertas B92 antes de medir saturación. Registrar límites previstos y observados.

Trabajo B91, B92, B93 · Reglas RN46, RN48 · Casos relacionados PR43, PR44, PR45

**Comprobación exigida**

Con la ficha aprobada, saturar A, pausar un consumidor, retirar en A y consultar en B. Comparar con límites, verificar 429/503, reclamación de trabajo y normalización. Sin ficha registrar pendiente.


## S10 · P1 · La respuesta preparada puede omitir texto y enlace

**Producto y API · R10, R14**

Exigir texto y URL en toda preparación válida y contabilizar hasta habilitación vigente.

Trabajo B37, B38, B63 · Reglas RN01, RN22, RN23 · Casos relacionados PR10, AC2

**Comprobación exigida**

Preparar y cambiar el precio desde otro teléfono. E04_05 y E04_06 deben descartar contenido anterior. Incluir la corrección en el tiempo y cancelar sin texto ni enlace.


## S11 · P1 · El saludo local también viaja en el contrato de salida

**Producto y API · R10**

Retirar saludo del cuerpo, rechazar campos adicionales y verificar ausencia en trazas.

Trabajo B37, B38 · Reglas RN22, RN24, RN28 · Casos relacionados AC2

**Comprobación exigida**

Extender AC2 con saludo en copiar y cancelar. Verificar que el flujo normal no envíe texto libre ni guarde datos de destinatarios en solicitud, trazas o actividad.


## S12 · P1 · Seis tipos admitidos y sólo tres decisiones de publicación

**Producto y ZEN · R04, R06**

Distinguir alta privada, agrupador y tipos publicables. Probar los seis tipos y diferenciar 400, 422 y 503.

Trabajo B18, B76, B77 · Reglas RN07, RN08, RN09 · Casos relacionados AC6

**Comprobación exigida**

Intentar alta, guardado, previa, envío y mostrar para los seis tipos. Verificar que un agrupador no produzca stock ni reciba por analogía las reglas de lote.


## S13 · P2 · La aceptación sólo cita directamente 27 de 49 operaciones

**QA por módulo · R04, R08, R10, R13**

Vincular explícitamente 49 operaciones con 43 casos. Verificar cada operación y los rechazos correspondientes.

Trabajo B17, B28, B38, B57 · Reglas RN05, RN47 · Casos relacionados PR34, AC4, AC5, AC6, AC7, AC8, AC9

**Comprobación exigida**

Repetir la matriz con enlaces a prueba, comprobación o exclusión motivada. El objetivo es demostrar las decisiones sensibles, sin crear necesariamente 22 pruebas independientes.


## S14 · P2 · Los criterios públicos llegan antes que sus rutas

**Planificación y QA · R07, R08, R09**

Aceptar por separado el adaptador temprano y el recorrido público integrado en R09.

Trabajo B27, B29, B32, B33, B89 · Reglas RN14, RN15, RN21 · Casos relacionados PR03, PR04, PR14, PR39

**Comprobación exigida**

Revocar, ocultar y retirar desde R sobre una publicación real de ensayo. Comprobar enlaces anteriores, caché, 404 y 410 según estado y ausencia del original.


## S15 · P2 · Las correcciones de importes quedan fuera de PR07

**Producto y QA · R08**

Agregar, corregir y conservar importes históricos. Verificar permisos y conflictos.

Trabajo B31 · Reglas RN26, RN27, RN40 · Casos relacionados PR07

**Comprobación exigida**

R agrega y rectifica una venta con motivo. Comprobar versiones, importe anterior y rechazo de una versión obsoleta. O no puede leer ni corregir y un alquiler no admite importe de venta.


## S16 · P2 · La vuelta de suspensión y la denegación usan otros verbos

**API y QA · R04**

Usar activar para reactivación y revocar para denegación. Probar orígenes permitidos y terminalidad.

Trabajo B16, B17 · Reglas RN05, RN06 · Casos relacionados PR02, AC5

**Comprobación exigida**

Cubrir activación inicial, reactivación, denegación y revocación definitiva. Un vínculo revocado requiere nueva invitación. Probar dos cambios concurrentes del último R.


## S17 · P2 · Falta cerrar los límites del cálculo y los filtros

**Producto y datos · R05, R09**

Filtrar con decimal exacto. Acordar desempate y tratamiento subcentavo. Probar unidades incompletas.

Trabajo B20, B34, B35 · Reglas RN17, RN30, RN32 · Casos relacionados PR11, PR24

**Comprobación exigida**

El tope USD 150,01 excluye el ejemplo y USD 150,02 lo incluye. Probar también total 0,0001, monto a consultar, dos topes, clase ausente y paridad mapa/lista.


## S18 · P2 · Los estados comerciales admiten combinaciones sin resolver

**Producto y Romero · R08**

Aplicar matriz de visibilidad y disponibilidad, incluso al retirar una reservada oculta.

Trabajo B29, B30, B31, B32 · Reglas RN15, RN16, RN25 · Casos relacionados PR05, AC9

**Comprobación exigida**

Intentar ocultar una reservada y luego retirarla sin liberar. Debe denegarse. Acordar y comprobar el resultado de un cierre directo respaldado para cada visibilidad y operación.


## S19 · P2 · Una fila incompleta reduce el costo sin advertencia

**Responsable del plan · R02, R13**

Revisar ID, sprint y tres esfuerzos contra la línea base. Repetir G7 vacía y C7 fuera del plan antes de reestimar.

Trabajo B09, B57 · Reglas RN47 · Casos relacionados Control

**Comprobación exigida**

Borrar G7 o sustituir C7 por R99 debe disparar revisión. Reponer 6 h y R01 devuelve 1.514 h y USD 46.608,99. Un cero de trabajo legítimo debe distinguirse de un vacío.


## S20 · P2 · Las referencias históricas pueden confundirse con S1

**Responsable documental · R02, R13**

Separar procedencia R3, auditoría S1 y reglas S2. Verificar inventario y fuente única de transiciones.

Trabajo B09, B59 · Reglas RN47, RN50 · Casos relacionados Inventario

**Comprobación exigida**

Desde el paquete aislado, un lector debe distinguir antecedentes de reglas activas, identificar el perfil de arquitectura y confirmar que E04 sólo permite copiar o cancelar.
