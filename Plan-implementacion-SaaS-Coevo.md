# Coevo Inmobiliarias | Plan de implementación del SaaS

24 de diciembre de 2026 · [Repositorio en 21a9866](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/tree/21a98662b221df6af09b8ad8e6c09e063a42d730) · [Presupuesto editable](outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Presupuesto-SaaS-Coevo.xlsx) · [Auditoría](Auditoria-Coevo-Inmobiliarias.md) · [Matriz de evidencia](Hallazgos-Coevo.csv) · [Infraestructura](Plan-de-escalabilidad-Coevo.md)

**Recomiendo financiar primero tres semanas y USD 5.220 para resolver los ocho críticos. Tras verificar los resultados, ampliar hasta USD 12.194 acumulados para el piloto de Romero. Decidir el resto con evidencia de uso y disposición a pagar.**

El primer producto vendible es un servicio asistido. Coevo configura la inmobiliaria y cobra el alta y un abono mensual. El vendedor comparte desde el teléfono una ficha vigente con precio y ubicación correctos. La automatización del cobro se decide en F6.

La auditoría cubre 48 hallazgos de la revisión 21a9866, con 8 críticos, 29 de prioridad alta y 11 de mejora. Siete críticos se reprodujeron en local. H33 surge de comparar inventario y documentación. No se constató daño en producción. Son estimaciones de planificación en USD, sin impuestos, con tarifas hipotéticas y sin fecha de inicio contratada. Cada semana se cuenta desde el arranque efectivo. La estimación cubre el trabajo futuro. No se desplegaron cambios ni se intervino en datos de clientes.

## 1. Resolver los ocho críticos antes de publicar

**F0 · Semanas 1 a 3 · 144 h · USD 4.350 de trabajo + USD 870 de reserva.** Comenzar en un entorno aislado. Si existe un despliegue activo, el responsable debe restringir las acciones afectadas hasta validar las correcciones.

**Día 1.** Producto solicita las once confirmaciones e identifica al responsable. Desarrollo prepara un entorno de ensayo sin datos de clientes. QA captura los siete casos reproducibles y la evidencia documental de H33.

**Semana 1.** A1 y A2 comienzan de inmediato. A3 define el importe argentino. A4 reutiliza la lectura numérica. Acordar la matriz de publicación y un cierre manual temporal para evitar nuevos errores.

**Semana 2.** Completar A4 y A5. Probar transiciones en dos sesiones, conservar cierres y comenzar la separación entre punto de navegación y contorno de video. Producto sigue conciliando las ofertas.

**Semana 3.** Finalizar A6, A7 y A8. Probar venta, reserva, retiro y alquiler desde el teléfono. Adjuntar evidencia de cada resultado, referencia, fecha y responsable. El cierre del bloque habilita preparar el piloto.

#### A1 · Confirmar inventario · H33

**Lidera producto** · Requisito previo — Día 1. Desarrollo 6 h, QA 2 h y producto 9 h. **17 h y USD 475 de trabajo.**

Separar los datos de ensayo. Registrar por oferta quién confirmó su vigencia, cuándo, a qué precio y con qué permiso de publicación.

**Prueba de aceptación.** Las 11 referencias tienen una decisión. Sin confirmación quedan ocultas, incluido el campo de 188 ha. Una importación incompleta tampoco las activa.

Código y evidencia en [README.md · 33-37](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/README.md#L33-L37) · [data/properties.json · 1-10](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/properties.json#L1-L10) · [supabase/seed.mjs · 11-15](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/seed.mjs#L11-L15) · [ESTADO.md · 15-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/ESTADO.md#L15-L21) · [docs/05-romero-research.md · 49-55](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/05-romero-research.md#L49-L55).

#### A2 · Retirar rutas de demostración · H29

**Lidera desarrollo** · Requisito previo — Día 1. Desarrollo 6 h, QA 3 h y producto 1 h. **10 h y USD 295 de trabajo.**

Restringir las dos vistas de ejemplo al entorno de demostración. Revisar también los archivos generados.

**Prueba de aceptación.** /romero/lote y /romero/muestra responden 404 en el build público, con y sin base. No se distribuye la geometría de prueba.

Código y evidencia en [app/\[tenant\]/muestra/page.tsx · 11-18](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/muestra/page.tsx#L11-L18) · [app/\[tenant\]/lote/page.tsx · 9-17](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/lote/page.tsx#L9-L17) · [app/\[tenant\]/\[ref\]/page.tsx · 31-35](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/%5Bref%5D/page.tsx#L31-L35) · [components/LandShow.tsx · 287-308](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/LandShow.tsx#L287-L308).

#### A3 · Corregir importes de cierre · H01

**Lidera desarrollo** · Requisito previo — Formato acordado. Desarrollo 12 h, QA 4 h y producto 2 h. **18 h y USD 550 de trabajo.**

Interpretar importes argentinos con precisión fija. Mostrar el valor antes de guardar y listar registros dudosos para cotejo individual.

**Prueba de aceptación.** 12.500,00 vuelve como USD 12.500,00 en detalle y resumen. Se rechazan entradas ambiguas. Ningún histórico se divide por 100 en bloque.

Código y evidencia en [components/Panel.tsx · 111-117](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L111-L117) · [supabase/migrations/0002_summary.sql · 19-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L19-L25) · [lib/summary.ts · 9-21](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L21).

#### A4 · Calcular el precio total · H02

**Lidera desarrollo** · Requisito previo — A3. Desarrollo 16 h, QA 5 h y producto 3 h. **24 h y USD 735 de trabajo.**

Separar importe, unidad y moneda. Migrar con revisión de faltantes y compartir el cálculo entre búsqueda y coincidencias.

**Prueba de aceptación.** 50 ha a USD 2.000/ha dan USD 100.000 y se excluyen con tope de USD 5.000 en ambas rutas. Sin superficie, el total queda pendiente.

Código y evidencia en [lib/draft.ts · 23-29](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L23-L29) · [lib/match.ts · 12-22](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/match.ts#L12-L22) · [lib/insights.ts · 100-111](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L100-L111).

#### A5 · Controlar cambios de estado · H07

**Lidera desarrollo** · Requisito previo — Matriz aprobada. Desarrollo 18 h, QA 5 h y producto 3 h. **26 h y USD 805 de trabajo.**

Definir transiciones válidas en una transacción con versión. Separar el cierre histórico de una operación nueva.

**Prueba de aceptación.** Una venta cerrada no admite pasar directamente a alquiler. Al reabrir, conserva el cierre anterior. Dos ediciones simultáneas no crean dos cierres.

Código y evidencia en [components/EditListing.tsx · 87-93](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L87-L93) · [components/Panel.tsx · 276-285](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L276-L285) · [supabase/migrations/0004_place.sql · 74-85](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L74-L85) · [supabase/migrations/0002_summary.sql · 6-16](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L6-L16).

#### A6 · Excluir fichas ocultas · H05

**Lidera desarrollo** · Requisito previo — A1 y A5. Desarrollo 10 h, QA 4 h y producto 2 h. **16 h y USD 480 de trabajo.**

Centralizar la regla de oferta y volver a comprobar el estado al preparar el enlace desde cualquier pantalla.

**Prueba de aceptación.** Al ocultar el lote de 560 m² desaparece de Para avisar, Interesados y detalle comercial. El enlace público da 404 incluso tras refrescar una vista anterior.

Código y evidencia en [components/Panel.tsx · 56-62](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L62) · [components/Panel.tsx · 181-187](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L181-L187) · [components/Panel.tsx · 287-291](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L287-L291) · [supabase/migrations/0004_place.sql · 39-43](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L39-L43).

#### A7 · Separar historial y oferta · H06

**Lidera desarrollo** · Requisito previo — A6. Desarrollo 10 h, QA 4 h y producto 2 h. **16 h y USD 480 de trabajo.**

Aplicar la regla a Mandar, mapa, tarjeta, ficha y texto de WhatsApp. Acordar tratamiento de las reservas.

**Prueba de aceptación.** La venta cerrada queda rotulada en el historial. Las vendidas, alquiladas o reservadas salen del envío comercial. Se prueba el texto final.

Código y evidencia en [components/SendList.tsx · 11-25](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/SendList.tsx#L11-L25) · [lib/public.ts · 68-84](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L68-L84) · [test/navegador.mjs · 60-68](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/navegador.mjs#L60-L68) · [components/Ficha.tsx · 41-51](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Ficha.tsx#L41-L51).

#### A8 · Preservar la ubicación · H25

**Lidera desarrollo** · Requisito previo — Prueba geográfica. Desarrollo 12 h, QA 3 h y producto 2 h. **17 h y USD 530 de trabajo.**

Separar la geometría del video del punto de navegación. Exigir edición de ubicación explícita para moverlo.

**Prueba de aceptación.** Al confirmar un contorno desplazado se conservan coordenadas, precisión y enlace de indicaciones. El cambio intencional se guarda por separado.

Código y evidencia en [components/PlaceEditor.tsx · 21-28](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L21-L28) · [components/PlaceEditor.tsx · 57-61](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L57-L61) · [components/PlaceEditor.tsx · 168-174](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L168-L174) · [components/Panel.tsx · 322-323](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L322-L323).

**Condición para avanzar.** QA adjunta evidencia antes y después. Producto firma la matriz de publicación. Toda referencia dudosa queda oculta. Una regresión de precio, estado o ubicación impide liberar.

**Si falla.** Congelar las acciones afectadas y usar una lista interna cotejada. Si hay datos previos, preservarlos y revisar cada corrección con la agencia.

## 2. Calendario y financiación

| Fase | Prioridad | Semanas | Horas | Trabajo USD | Reserva USD | Operación USD | Etapa USD | Acumulado USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F0 · Críticos | P0 | 1–3 | 144 | 4.350 | 870 | 0 | 5.220 | 5.220 |
| F1 · Piloto | P1 | 4–7 | 190 | 5.750 | 1.150 | 74 | 6.974 | 12.194 |
| F2 · Consultas | P1 | 8–11 | 180 | 5.510 | 1.102 | 258 | 6.870 | 19.064 |
| F3 · Agencias | P1 | 12–16 | 219 | 6.675 | 1.335 | 335 | 8.345 | 27.409 |
| F4 · Avisos | P1 | 17–19 | 132 | 4.055 | 811 | 305 | 5.171 | 32.580 |
| F5 · Capacidad | P1 | 20–25 | 176 | 5.335 | 1.067 | 796 | 7.198 | 39.778 |
| F6 · Suscripciones | P2 | 26–34 | 219 | 6.705 | 1.341 | 1.246 | 9.292 | 49.070 |
| **Total** |  | 34 | 1.260 | 38.380 | 7.676 | 3.014 | **49.070** |  |

La prioridad de fase ordena la inversión. P0 bloquea el uso comercial, P1 habilita un hito operativo y P2 se contrata cuando la demanda lo justifica. La gravedad original de cada hallazgo figura en el anexo. Cada tarea se cuenta una sola vez.

### Dependencias y decisiones de inversión

```mermaid
flowchart TD
    A["F0 · Ocho críticos, semanas 1 a 3"] --> B["F1 · Piloto acotado, semanas 4 a 7"]
    B --> C["F2 · Consultas y panel, semanas 8 a 11"]
    C --> X{"¿Uso validado y segunda agencia interesada?"}
    X -->|Sí| D["F3 · Segunda agencia, semanas 12 a 16"]
    X -->|Pendiente| H["Continuar el servicio asistido y medir"]
    D --> Y{"¿Dos pilotos y compromiso de pago?"}
    Y -->|Sí| E["F4 · Coincidencias, semanas 17 a 19"]
    Y -->|Pendiente| H
    E --> F["F5 · Capacidad y costos, semanas 20 a 25"]
    F --> Z{"¿Carga aprobada y cobro repetible?"}
    Z -->|Sí| G["F6 · Suscripciones, semanas 26 a 34"]
    Z -->|Pendiente| H
```

### Supuestos de trabajo

- Desarrollo y operaciones técnicas, USD 35/h y 30 h netas por semana. Se presupone una persona con experiencia en Next.js y PostgreSQL.

- QA, USD 20/h y 10 h por semana para regresión, carga y aceptación. Producto y datos, USD 25/h y 8 h por semana para validar reglas, inventario y operación.

- El trabajo se factura por horas utilizadas. El mantenimiento y la atención después del piloto usan horas adicionales. El titular de la inmobiliaria aporta la confirmación comercial. Su tiempo y las demoras en responder se estiman aparte.

- Cada etapa suma horas por rol y usa el mayor cociente entre horas y capacidad semanal, redondeado hacia arriba. Se agregan dos semanas de observación en F5 y cuatro en F6. Si la renovación o el alta efectiva demoran más, se amplía la espera. Las etapas son secuenciales y las especialidades trabajan en paralelo.

- Presupuesto de etapa = costo de las horas × 1,20 + costo mensual × semanas × 12/52. La reserva sólo cubre imprevistos de trabajo. El costo mensual incluye servicios y operación humana. Ya está prorrateado en el total. La facturación real puede redondear por mes. Las sumas usan valores sin redondear.

- Con desarrollo a USD 45/h, QA a USD 25/h y producto a USD 30/h, el mismo alcance sube a unos USD 62.043. Con tasas base y sólo 20, 8 y 6 h semanales por rol, pasa a 50 semanas y USD 50.321. Ambos escenarios conservan el 20 % de reserva.

El escenario sin consumir la reserva suma **USD 41.394**. Con la reserva completa, **USD 49.070**. Si se mantiene el cobro asistido hasta F5, se difieren **USD 9.292 y nueve semanas**. Las esperas por ventas, aprobaciones, licencias o acceso al proveedor pueden alargar el calendario.

## 3. Entregas después de los críticos

### F1 · Abrir el piloto de Romero

**Semanas 4–7 · 190 h · USD 6.974 con reserva y operación.** La etapa requiere el cierre de F0.

S4. Entornos y pruebas. S5. Accesos, archivos y copias. S6. Control editorial, conflictos y restauración. S7. Aceptación asistida y apertura limitada.

Durante el piloto se habilitan sólo fichas aprobadas, precios explícitos, ubicación revisada y envío manual. Restringir el alta libre, interpretación automática, coincidencias no validadas, piezas desactualizadas, rutas de muestra y exportación satelital hasta superar sus pruebas. Nunca usar una función con un P1 abierto que afecte al flujo autorizado.

#### B1 · Repetir pruebas y despliegues · H41, H42, H45, H46, H47

**Lidera qa** · Requisito previo — F0. Desarrollo 16 h, QA 6 h y producto 2 h. **24 h y USD 730 de trabajo.**

Corregir arranque y demo en Windows, separar en la documentación la arquitectura actual y la futura, documentar la migración real y automatizar compilación, pruebas de negocio y reversión en entorno de ensayo.

**Prueba de aceptación.** Una instalación limpia pasa en Windows y Linux. El pipeline bloquea una regresión P0 y reconstruye la base desde cero.

#### B2 · Separar los entornos · H32, H44

**Lidera desarrollo** · Requisito previo — B1. Desarrollo 18 h, QA 5 h y producto 3 h. **26 h y USD 805 de trabajo.**

Definir ensayo y producción, variables obligatorias, acceso real, dominio, SMTP y alertas por fallo. Verificar región de aplicación y base.

**Prueba de aceptación.** Sin base se sirve mantenimiento sin inventario. En ensayo se completa una invitación y recuperación de acceso. Hay una guía única para publicar y volver atrás.

#### B3 · Gestionar fotos y derechos · H30, H31

**Lidera desarrollo** · Requisito previo — B2. Desarrollo 26 h, QA 7 h y producto 4 h. **37 h y USD 1.150 de trabajo.**

Separar originales y derivados, limitar acceso y retirar versiones propias al ocultar. Revisar atribución y permisos de mapas por canal.

**Prueba de aceptación.** Una URL propia retirada deja de servir la foto según la política probada. Sin licencia verificada, la exportación satelital queda desactivada. Se documenta el límite de copias externas.

#### B4 · Autorizar la publicación · H34, H35, H36, H39

**Lidera producto** · Requisito previo — A1 y B2. Desarrollo 12 h, QA 5 h y producto 10 h. **27 h y USD 770 de trabajo.**

Cotejar aptitud del campo de 28,5 ha, superficie de predio y lotes, y ubicaciones aproximadas. Separar revisión de la orden de publicar.

**Prueba de aceptación.** Cada ficha visible concuerda con su fuente y tiene doble registro de aprobación y publicación. Las discrepancias pendientes se excluyen.

#### B5 · Proteger guardados simultáneos · H17, H19, H24

**Lidera desarrollo** · Requisito previo — A5 y B1. Desarrollo 21 h, QA 7 h y producto 3 h. **31 h y USD 950 de trabajo.**

Comprobar versión en precio y contenido. Evitar heredar reservas al crear otra ficha y conservar el borrador si falla la escritura.

**Prueba de aceptación.** Dos pestañas producen un conflicto visible. La ficha nueva empieza limpia. Una interrupción de red no muestra éxito ni pierde la edición.

#### B6 · Acotar el piloto · H37, H38, H48

**Lidera producto** · Requisito previo — B2 a B5. Desarrollo 16 h, QA 6 h y producto 5 h. **27 h y USD 805 de trabajo.**

Alinear guía visual y alcance. Operar alta revisada, consulta, reserva, retiro y WhatsApp manual. Desactivar funciones comerciales sin validar y medir el recorrido.

**Prueba de aceptación.** El responsable ejecuta el flujo completo en ensayo. El material comercial distingue consulta, clic y contacto confirmado. Avisame y métricas sin respaldo quedan fuera.

#### B7 · Ensayar la recuperación · SaaS

**Lidera desarrollo** · Requisito previo — B2, antes del piloto. Desarrollo 11 h, QA 4 h y producto 3 h. **18 h y USD 540 de trabajo.**

Acordar con el titular copias separadas de base y archivos. Restaurar en entorno aislado, verificar relaciones y ejecutar reversión de aplicación.

**Prueba de aceptación.** Objetivo inicial de pérdida máxima de 24 h y recuperación en 4 h. Se reconcilian fichas, permisos y archivos. QA adjunta tiempos reales antes de abrir el piloto.

**Condición para avanzar.** Autoriza la agencia. Al menos una oferta aprobada, un operador capacitado, una restauración medida y un contacto manual de prueba. Sin permisos de imágenes, usar sólo material propio permitido.

**Si falla.** Volver a mantenimiento o a la versión anterior compatible. Pausar el piloto si no se puede recuperar un archivo o retirar una oferta.

### F2 · Acotar lecturas y completar el panel

**Semanas 8–11 · 180 h · USD 6.870 con reserva y operación.** La etapa requiere el cierre de F1.

S8. Completar reglas de entrada. S9. Separar consultas del panel. S10. Acotar ficha y mapa. S11. Verificar geometría, versiones y consumos con la misma muestra.

#### C1 · Unificar ingreso y filtros · H03, H04, H08, H09, H13, H14, H15, H16

**Lidera desarrollo** · Requisito previo — F1. Desarrollo 34 h, QA 11 h y producto 7 h. **52 h y USD 1.585 de trabajo.**

Exigir moneda, operación y tipo. Separar terreno de superficie cubierta. Revisar decimales, plural, negación, límites y selección al filtrar.

**Prueba de aceptación.** El alta admite departamentos. Las entradas ambiguas piden confirmación. Filtrar limpia la selección ausente. Los casos de la auditoría pasan en formulario, parser y consulta.

#### C2 · Dividir la carga del panel · H10, H12, H18, H20

**Lidera desarrollo** · Requisito previo — C1. Desarrollo 26 h, QA 8 h y producto 6 h. **40 h y USD 1.220 de trabajo.**

Reemplazar my_panel por resumen, listas paginadas y detalle. Permitir editar la búsqueda por zona. Usar eventos fechados para cierres y cambios públicos.

**Prueba de aceptación.** El resumen no descarga todos los interesados. Una reapertura conserva el total del año correcto. La zona editada cambia resultados y la demanda se agrupa por operación compatible.

#### C3 · Acotar ficha, catálogo y mapa · SaaS

**Lidera desarrollo** · Requisito previo — C1. Desarrollo 26 h, QA 8 h y producto 3 h. **37 h y USD 1.145 de trabajo.**

Separar detalle por agencia y referencia, tarjetas por cursor y consulta espacial por ventana. Revisar índices, planes y caducidad de caché.

**Prueba de aceptación.** Con 1.000 fichas, el detalle no trae el catálogo. Se ensayan 24 tarjetas por página y mapa agrupado. Retirar impide la siguiente oferta y se comprueba con caché caliente.

#### C4 · Reconciliar geometrías · H26, H27, H28

**Lidera qa** · Requisito previo — A8 y C3. Desarrollo 16 h, QA 5 h y producto 3 h. **24 h y USD 735 de trabajo.**

Normalizar multipolígonos y desempates. Separar área estimada y superficie acreditada. Verificar concordancia de panel y base.

**Prueba de aceptación.** Una geometría con varias partes no duplica hectáreas. El centro coincide en dos implementaciones y una estimación lleva su fuente y precisión.

#### C5 · Actualizar piezas comerciales · H21, H22, H23

**Lidera desarrollo** · Requisito previo — C2 y C3. Desarrollo 18 h, QA 6 h y producto 3 h. **27 h y USD 825 de trabajo.**

Vincular pieza a versión, exigir evento real para venta o rebaja y contemplar ficha sin imágenes. Volver a medir el piloto.

**Prueba de aceptación.** La pieza desactualizada exige regeneración. Se abre Contenido sin fotos. Sin evento de venta o rebaja la acción no se habilita.

**Condición para avanzar.** QA compara respuestas antiguas y nuevas. El detalle devuelve una sola ficha y el panel abre sin el universo de interesados. Producto aprueba reactivar cada función restringida.

**Si falla.** Alternar por agencia entre lectores compatibles. Mantener las restricciones comerciales de F1 y la comprobación de vigencia en ambos.

Semanas 8 a 11. Proponer a Romero dos operadores o, si trabaja una sola persona, dos sesiones independientes. Observar al menos 20 intentos de compartir. Objetivo de 19 de 20 preparados en menos de un minuto, sin ayuda y con cero errores de precio, estado o destino. Si faltan casos, ampliar la observación. Antes de financiar F3, conseguir una segunda inmobiliaria interesada en probar con inventario propio.

### F3 · Dar de alta la segunda inmobiliaria

**Semanas 12–16 · 219 h · USD 8.345 con reserva y operación.** La etapa requiere el cierre de F2.

S12. Marca y dominios. S13–14. Membresías y migración ensayada. S15. Portabilidad y baja. S16. Prueba de punta a punta con segunda marca.

#### D1 · Configurar cada inmobiliaria · H43

**Lidera desarrollo** · Requisito previo — F2. Desarrollo 30 h, QA 8 h y producto 5 h. **43 h y USD 1.335 de trabajo.**

Extraer marca, datos de contacto, slug, sitio, QR y plantillas de Romero. Resolver dominio verificado y clave de caché por agencia.

**Prueba de aceptación.** Dos agencias usan la misma referencia con identidad y QR distintos. Un dominio desconocido nunca muestra una marca por defecto. Se conservan los enlaces de Romero.

#### D2 · Aislar datos y permisos · SaaS

**Lidera desarrollo** · Requisito previo — D1. Desarrollo 38 h, QA 12 h y producto 6 h. **56 h y USD 1.720 de trabajo.**

Revisar membresías, roles, políticas de filas, funciones, archivos y exportaciones por agencia. Probar miembros con acceso a una y a dos agencias.

**Prueba de aceptación.** Cada rol sólo consulta y modifica lo autorizado. Revocar acceso invalida las lecturas posteriores. QA verifica separación en base, API, medios y caché.

#### D3 · Importar y migrar sin duplicar · SaaS

**Lidera desarrollo** · Requisito previo — D2. Desarrollo 30 h, QA 9 h y producto 6 h. **45 h y USD 1.380 de trabajo.**

Crear alta asistida y plantilla CSV. Previsualizar, validar, conservar identificadores y reintentar por lote con informe de filas rechazadas.

**Prueba de aceptación.** Dos importaciones idénticas producen las mismas fichas. Se reconcilia el total por agencia. Se ensaya revertir un lote sin tocar las demás.

#### D4 · Gestionar baja y portabilidad · SaaS

**Lidera producto** · Requisito previo — D2 y D3. Desarrollo 24 h, QA 7 h y producto 6 h. **37 h y USD 1.130 de trabajo.**

Definir invitación, cambio de responsable, suspensión, exportación y retención acordada. Preparar guía de soporte por agencia.

**Prueba de aceptación.** El administrador exporta sólo sus fichas, contactos y vínculos a archivos. Suspender detiene publicación y trabajos. Reactivar conserva las referencias.

#### D5 · Incorporar la segunda agencia · SaaS

**Lidera producto** · Requisito previo — D1 a D4. Desarrollo 20 h, QA 8 h y producto 10 h. **38 h y USD 1.110 de trabajo.**

Ensayar con datos de prueba y ejecutar un alta real sólo con autorización. Cronometrar configuración y capacitación. Revisar uso semanal y soporte.

**Prueba de aceptación.** Meta de hasta dos horas de operador con CSV válido, aparte de DNS y depuración. Cero cambios de código por cliente. Acta de aceptación o pendiente comercial explícito.

**Condición para avanzar.** Ningún dato cruzado. Soporte incorpora la segunda marca sin programar. Antes de F4, confirmar dos pilotos y al menos un compromiso de pago. Si sólo hay pruebas sintéticas, mantener la venta asistida.

**Si falla.** Pausar el alta nueva, aislar el lote importado y mantener Romero operativo. Ante cualquier cruce, cerrar el acceso afectado y revisar todas las superficies antes de reabrir.

### F4 · Procesar coincidencias y avisos

**Semanas 17–19 · 132 h · USD 5.171 con reserva y operación.** La etapa requiere el cierre de F3.

S17. Versionar coincidencias. S18. Activar consumidor en ensayo. S19. Comparar resultados en paralelo, probar reintentos y habilitar la bandeja por agencia.

#### E1 · Calcular coincidencias por cambio · H11

**Lidera desarrollo** · Requisito previo — F3. Desarrollo 28 h, QA 8 h y producto 5 h. **41 h y USD 1.265 de trabajo.**

Guardar coincidencias por agencia, búsqueda y versión de oferta. Recalcular sólo candidatos afectados por alta, rebaja, reingreso o retiro.

**Prueba de aceptación.** Un aviso anterior no oculta una rebaja real. La misma versión no se ofrece dos veces. Una baja cancela el pendiente. Los resultados coinciden con una muestra de control.

#### E2 · Procesar tareas en segundo plano · SaaS

**Lidera desarrollo** · Requisito previo — E1. Desarrollo 30 h, QA 8 h y producto 3 h. **41 h y USD 1.285 de trabajo.**

Persistir evento y dato en una transacción. Consumir con clave única, reintentos acotados, cola de fallos, pausa por agencia y verificación de vigencia.

**Prueba de aceptación.** Al reiniciar el proceso no se pierde el cambio ni se duplica el efecto. Un fallo permanente queda recuperable y la siguiente agencia sigue avanzando.

#### E3 · Mantener el envío bajo control · SaaS

**Lidera producto** · Requisito previo — E2. Desarrollo 17 h, QA 5 h y producto 5 h. **27 h y USD 820 de trabajo.**

Ofrecer la bandeja interna, revisión manual y evidencia separada de preparación y envío confirmado. Medir retraso, fallos y uso por agencia.

**Prueba de aceptación.** Se puede pausar sin perder pendientes. Los avisos caducados se descartan. Un clic en WhatsApp no se registra como mensaje entregado.

#### E4 · Comparar con el proceso anterior · SaaS

**Lidera qa** · Requisito previo — E1 a E3. Desarrollo 14 h, QA 6 h y producto 3 h. **23 h y USD 685 de trabajo.**

Ejecutar el cálculo nuevo en paralelo sin avisar a nadie. Conciliar diferencias y habilitar agencia por agencia.

**Prueba de aceptación.** Los casos de referencia coinciden al 100 %. El panel deja de recalcular el producto completo entre fichas e interesados en cada renderizado.

**Condición para avanzar.** Desarrollo y QA confirman equivalencia, cero duplicados y cancelación de retiradas. Producto comprueba que el operador decide el envío.

**Si falla.** Pausar el consumidor por agencia y conservar los pendientes. Reanudar tras conciliar versiones y excluir trabajos que perdieron vigencia.

### F5 · Validar carga, recuperación y costos

**Semanas 20–25 · 176 h · USD 7.198 con reserva y operación.** La etapa requiere el cierre de F4.

S20–21. Carga y primer ajuste. S22–23. Repetición, costos y simulacro de incidente. S24–25. Dos ventanas de observación de siete días con cinco y diez cuentas.

#### T1 · Medir capacidad con carga desigual · SaaS

**Lidera qa** · Requisito previo — F4. Desarrollo 26 h, QA 9 h y producto 3 h. **38 h y USD 1.165 de trabajo.**

Generar dos juegos de datos, tráfico de campaña y edición concurrente. Medir latencia, errores, tiempos de cola, conexiones y bytes por ruta.

**Prueba de aceptación.** Publicar resultados comparables a 5, 20 y 50 peticiones por segundo. Documentar qué nivel mantiene los objetivos y dónde se satura.

#### T2 · Corregir el primer cuello de botella · SaaS

**Lidera desarrollo** · Requisito previo — T1. Desarrollo 30 h, QA 9 h y producto 4 h. **43 h y USD 1.330 de trabajo.**

Ajustar índices, consultas, límites por agencia, concurrencia y caché según mediciones. Evaluar región y capacidad de cómputo con el mismo conjunto de datos.

**Prueba de aceptación.** Repetir dos veces el máximo aprobado. La carga de una agencia no impide que las otras nueve cumplan sus objetivos. Se registra costo por volumen.

#### T3 · Preparar guardias y recuperación · SaaS

**Lidera desarrollo** · Requisito previo — T2. Desarrollo 22 h, QA 7 h y producto 6 h. **35 h y USD 1.060 de trabajo.**

Definir alertas, escalamiento y procedimientos para fallo de proveedor, migración fallida, cola detenida, restauración y exceso de consumo.

**Prueba de aceptación.** Un segundo operador recupera el servicio de ensayo con la guía. Se miden pérdida y tiempo. Un evento duplicado mantiene un único efecto.

#### T4 · Definir planes y margen · H40

**Lidera producto** · Requisito previo — T1 y T2. Desarrollo 16 h, QA 6 h y producto 9 h. **31 h y USD 905 de trabajo.**

Medir trabajo por alta y soporte. Establecer límites de fichas, usuarios, almacenamiento y trabajos, y separar cargo de alta de la mensualidad.

**Prueba de aceptación.** Cada plan tiene costo directo, límite, responsable y margen estimado. Una cuenta de alto uso dispara alerta antes de consumir el presupuesto común.

#### T5 · Abrir por grupos · SaaS

**Lidera qa** · Requisito previo — T3 y T4. Desarrollo 18 h, QA 6 h y producto 5 h. **29 h y USD 875 de trabajo.**

Ensayar la expansión de dos a cinco y luego diez cuentas. Observar siete días por grupo, con soporte y procedimiento de pausa.

**Prueba de aceptación.** Se documentan los dos períodos sin críticos abiertos. Los resultados sintéticos y el número de clientes reales figuran por separado.

**Condición para avanzar.** Registrar carga máxima sostenible y gasto por agencia. Para ampliar, exigir dos pasadas a la carga prevista más 30 % de margen, con al menos 20 solicitudes/s como objetivo inicial. Si falla, limitar altas y reestimar.

**Si falla.** Mantener el último grupo estable. Frenar cargas masivas y revisar consultas antes de comprar capacidad. Cualquier problema de aislamiento bloquea toda expansión.

### F6 · Automatizar altas y suscripciones

**Semanas 26–34 · 219 h · USD 9.292 con reserva y operación.** La etapa requiere el cierre de F5.

S26. Contrato y reglas. S27–28. Checkout e integración. S29. Alta y cuotas. S30. Prueba de ciclo y activación acotada. S31–34. Observación de la primera renovación.

#### G1 · Formalizar suscripciones · SaaS

**Lidera producto** · Requisito previo — F5 y demanda validada. Desarrollo 28 h, QA 8 h y producto 6 h. **42 h y USD 1.290 de trabajo.**

Definir un proveedor, una moneda de cobro y reglas de prueba, alta, cambio de plan, mora, cancelación y reactivación.

**Prueba de aceptación.** El responsable aprueba la matriz de estados, fechas de vigencia y conciliación. Dos cobros repetidos en pruebas no habilitan meses extra.

#### G2 · Integrar el cobro recurrente · SaaS

**Lidera desarrollo** · Requisito previo — G1. Desarrollo 42 h, QA 12 h y producto 6 h. **60 h y USD 1.860 de trabajo.**

Usar checkout alojado. Procesar notificaciones verificadas e idempotentes, conciliar contra el proveedor y manejar eventos tardíos, rechazo y devolución.

**Prueba de aceptación.** En entorno de prueba cada operación se aplica una vez. Un rechazo abre el período de gracia. Los eventos fuera de orden conservan el estado correcto.

#### G3 · Automatizar el alta · SaaS

**Lidera desarrollo** · Requisito previo — G1 y D4. Desarrollo 32 h, QA 9 h y producto 6 h. **47 h y USD 1.450 de trabajo.**

Habilitar registro por invitación, verificación, creación de agencia, selección de plan, marca, primera ficha y guía de dominio.

**Prueba de aceptación.** Un cliente invitado publica su primera ficha aprobada sin intervención técnica. Un reintento de alta no duplica la agencia.

#### G4 · Aplicar límites y bajas · SaaS

**Lidera desarrollo** · Requisito previo — G2 y G3. Desarrollo 25 h, QA 8 h y producto 4 h. **37 h y USD 1.135 de trabajo.**

Aplicar permisos del plan en servidor y trabajos. Notificar excesos, preservar exportación y resolver reactivación sin pérdida durante la retención acordada.

**Prueba de aceptación.** Dos acciones simultáneas en el límite no exceden el cupo. El administrador ve consumo y puede recuperar sus datos según contrato.

#### G5 · Validar un ciclo de cobro · SaaS

**Lidera qa** · Requisito previo — G2 a G4. Desarrollo 18 h, QA 7 h y producto 8 h. **33 h y USD 970 de trabajo.**

Simular el ciclo completo, conciliar con administración y activar una cohorte autorizada. Conservar alternativa manual y revisar la primera renovación real.

**Prueba de aceptación.** Alta, pago, rechazo, reintento, cambio y baja quedan conciliados en pruebas. La apertura general requiere comprobar además una renovación real.

**Condición para avanzar.** Financiar sólo con evidencia de cobro repetible. Meta propuesta de tres cuentas dispuestas a pagar y un ciclo manual conciliado. Abrir autoservicio después de una renovación real comprobada y cero cobros duplicados.

**Si falla.** Pausar altas y automatismos de cobro. Conciliar con el proveedor antes de cualquier reintento manual. Conservar los derechos ya pagados y la exportación acordada.

## 4. Infraestructura y medición

### Punto de partida

En el ensayo local con 1.000 fichas y 5.000 interesados, obtener una ficha a través del catálogo devolvía 728.341 bytes. El panel transfería unos 1,88 MB y el cruce completo podía evaluar cinco millones de pares. Son datos sintéticos con PGlite. F2 debe volver a medir en un entorno remoto antes de dimensionar servidores.

### Arquitectura propuesta

Mantener Next.js en Vercel, Supabase con PostgreSQL, Auth y Storage, y MapLibre. Organizar módulos de agencia, inventario, búsqueda, publicaciones y consumo. Resolver dominio verificado para la parte pública y membresía para el panel. Probar región de aplicación y base cercanas frente al despliegue actual con tráfico desde Argentina.

### Datos y migraciones

Agregar campos compatibles antes de exigirlos, migrar por agencia y conciliar cantidades, estados, importes, imágenes y QR. Comparar las lecturas vieja y nueva antes de cambiar tráfico. Mantener una versión compatible hasta verificar la reversión. Revisar los registros dudosos con la inmobiliaria.

### Lecturas y publicación

Separar ficha, catálogo paginado, mapa por ventana, resumen y detalle del panel. Medir bytes y plan de consulta. Evaluar PostGIS si el mapa lo exige. Al retirar o reservar, comprobar vigencia al servir y al preparar el envío. Invalidar caché por agencia y versión. Ningún enlace generado debe volver a ofrecer una retirada.

### Carga de aceptación

En ensayo, usar diez agencias con 100 fichas y 500 interesados cada una. Repetir con una de 1.000 y 5.000 más nueve pequeñas. Aplicar 5, 20 y 50 solicitudes públicas por segundo durante diez minutos por nivel, cinco editores simultáneos y un pico sobre una sola ficha. Simular servicios externos y medir con caché fría y caliente.

### Criterios de capacidad

En cada nivel registrar p50, p95, errores, bytes, saturación, demora de cola y costo por mil consultas. En el 95 % de las solicitudes, exigir menos de 500 ms para datos de ficha y menos de 1 s para resumen. Errores inesperados inferiores a 0,5 %. Cero cruces entre agencias, duplicados y ofertas retiradas. El nivel de 50 es exploratorio si supera la demanda con margen.

### Continuidad y alertas

Probar restauración conjunta de base y objetos por separado en ensayo. Registrar tiempos y comprobar archivos. Objetivos iniciales de pérdida máxima de 24 h y recuperación en 4 h. Alertar por errores superiores al umbral durante cinco minutos, cola con más de cinco minutos de atraso y consumo al 80 % del presupuesto mensual.

### Prioridad de inversión

Corregir la consulta dominante antes de ampliar cómputo. Si persiste saturación, aumentar un nivel y repetir. Si sólo crece la cola, ampliar el consumidor. Mantener video en cliente mientras funcione. Evaluar réplicas o separación de servicios ante mediciones sostenidas o compromisos contractuales.

Las decisiones se apoyan en la documentación sobre [copias de la base y objetos de Storage](https://supabase.com/docs/guides/platform/backups), [Supabase Queues](https://supabase.com/docs/guides/queues) y [dominios por cliente en Vercel](https://vercel.com/docs/platforms). El [anexo técnico](Plan-de-escalabilidad-Coevo.md) incluye el diagrama de arquitectura y las mediciones locales.

## 5. Cuánto cuesta operar el producto

Desde F1 se estiman USD 25 al mes de Supabase Pro con crédito para un Micro, USD 10 por un segundo Micro de ensayo y USD 20 por Vercel Pro con un puesto de despliegue. El piso de USD 55 se comparte. Los demás importes son provisiones editables y se reemplazan por facturas. F0 usa entorno local. Precios consultados el 24 de diciembre de 2026 en [Supabase Pro y Micro](https://supabase.com/pricing) y [Vercel Pro](https://vercel.com/docs/plans/pro-plan).

| Fase | Planes | Correo, copias y dominio | Tráfico y archivos | Procesos | Agencias activas | Horas técnicas | Horas de soporte totales | Servicios USD | Atención USD | Total USD/mes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| F1 | 55 | 10 | 15 | 0 | 0 | 0 | 0 | 80 | 0 | 80 |
| F2 | 55 | 15 | 20 | 0 | 1 | 4 | 2 | 90 | 190 | 280 |
| F3 | 55 | 20 | 25 | 0 | 1 | 4 | 2 | 100 | 190 | 290 |
| F4 | 55 | 25 | 30 | 20 | 2 | 6 | 4 | 130 | 310 | 440 |
| F5 | 55 | 35 | 65 | 40 | 2 | 8 | 4 | 195 | 380 | 575 |
| F6 | 55 | 40 | 85 | 40 | 2 | 8 | 4 | 220 | 380 | 600 |

Se estima el número de agencias atendidas al comenzar cada fase. El piloto empieza al cierre de F1 y la segunda agencia al cierre de F3. En F5 se prueban diez cuentas sintéticas. F6 supone dos agencias activas y una tercera interesada. Si se incorpora, añadir el soporte y los consumos desde su alta.

El costo mensual de F6 supone dos agencias atendidas. USD 220 de servicios, 8 horas técnicas a USD 35 y 2 horas de soporte por cuenta a USD 25 suman USD 600 al mes. Con diez agencias y los mismos servicios serían USD 1.000. Cambiar la cantidad de clientes exige revisar también capacidad y tráfico.

Ejemplo con diez cuentas. El costo directo medio sería USD 100 por agencia al mes. Para un margen directo del 60 % harían falta USD 250 por mes antes de comisiones, impuestos, ventas y recuperación del desarrollo. Con dos cuentas, el mismo cálculo da USD 750. Son umbrales para validar con clientes, no tarifas de mercado.

Si diez agencias pagaran USD 250 al mes, quedarían USD 1.500 mensuales tras los costos directos del ejemplo. Recuperar USD 49.070 llevaría unos 33 meses desde que las diez estén activas, sin bajas, sin costos adicionales y sin computar el alta. El cargo de implementación por cliente debe cubrir importación, limpieza, capacitación y dominio.

Quedan fuera impuestos, comisiones de pago, ventas, asesoramiento legal o contable, facturación fiscal integrada, licencias satelitales pendientes, guardia 24/7, auditoría externa, migraciones a medida, bot, portales y renderizado masivo. Cotizar estos conceptos al elegir el canal y fijar límites de uso.

### Actualizar el presupuesto

En [Excel](outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Presupuesto-SaaS-Coevo.xlsx), cambiar primero las tarifas y horas netas por rol en **Supuestos**. Ajustar después reserva, servicios, cantidad de cuentas y esperas. Revisar en **Tareas** las tres columnas de horas. **Etapas** calcula la duración y los costos. Confirmar en **Resumen** el estado de los datos y el acumulado de la última fase que se quiere financiar. Las cifras de este documento conservan el escenario inicial.

## 6. Responsables y control de cambios

**Dirección.** Libera fondos por etapa, decide si continúa y aprueba explícitamente el trabajo sobre autenticación, seguridad, registros de auditoría y cobros antes de escribir código en esos ámbitos. Revisar antes de modificar copias, restauración o configuración que afecte datos.

**Producto y agencia.** Acuerdan reglas de visibilidad, inventario, dominio, permisos de imágenes, alcance y criterios comerciales. Registrar por separado quién aprueba una ficha y quién ordena publicarla.

**Desarrollo y QA.** Antes de cada migración, definir contrato, prueba de aceptación, responsable y retorno al estado anterior. Para los cambios de datos y permisos conviene una propuesta técnica breve con especificación, diseño y tareas. Preservar el proceso de revisión visual vigente al cambiar pantallas.

**Seguimiento.** Revisar cada semana horas gastadas y restantes, defectos reabiertos, uso, soporte y costo por agencia. Al superar en 15 % el esfuerzo de una fase, reestimar antes de consumir la reserva. Al cerrar F0 sustituir las tarifas y velocidades supuestas por los datos reales.

## 7. Correspondencia de los 48 hallazgos

La asignación representa trabajo previsto. El cierre exige la prueba indicada en la tarea y la evidencia individual de la [auditoría](Hallazgos-Coevo.csv).

| ID | Prioridad original | Hallazgo y primera referencia | Etapa | Tarea |
| --- | --- | --- | --- | --- |
| H01 | P0 | [El precio de cierre se multiplicó por cien](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L111-L117) | F0 | A3 |
| H02 | P0 | [Un precio por hectárea se compara como total](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L23-L29) | F0 | A4 |
| H03 | P1 | [La moneda puede quedar decidida por omisión](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/listing.ts#L3-L9) | F2 | C1 |
| H04 | P1 | [El punto decimal cambia la superficie buscada](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L146-L162) | F2 | C1 |
| H05 | P0 | [Una ficha oculta todavía se puede ofrecer](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L56-L62) | F0 | A6 |
| H06 | P0 | [El mensaje de una venta cerrada parece una oferta vigente](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/SendList.tsx#L11-L25) | F0 | A7 |
| H07 | P0 | [La misma ficha puede decir alquiler y vendida](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L87-L93) | F0 | A5 |
| H08 | P1 | [El filtro puede dejar activo un inmueble que ya no se ve](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L171-L178) | F2 | C1 |
| H09 | P1 | [El alta impone la operación y excluye departamentos](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L30-L31) | F2 | C1 |
| H10 | P1 | [No se puede filtrar por zona ni corregir una búsqueda](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L93-L101) | F2 | C2 |
| H11 | P1 | [«Ya le avisé» no distingue una rebaja ni un reingreso](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L54-L60) | F4 | E1 |
| H12 | P2 | [El resumen mezcla demanda y oferta incompatibles](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/summary.ts#L9-L27) | F2 | C2 |
| H13 | P1 | [«Gastronomía» agrega gas y una negación da vuelta la operación](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/draft.ts#L9-L20) | F2 | C1 |
| H14 | P1 | [El borrador completa faltantes sin advertir todos los supuestos](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L26-L45) | F2 | C1 |
| H15 | P1 | [Una casa se mide por terreno y otra por superficie cubierta](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L14-L21) | F2 | C1 |
| H16 | P2 | [El plural y los límites alteran los resultados](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/insights.ts#L90-L122) | F2 | C1 |
| H17 | P1 | [Dos guardados de precio o contenido se reemplazan sin aviso](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/README.md#L74-L79) | F1 | B5 |
| H18 | P1 | [La cifra anual depende del estado de hoy](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0002_summary.sql#L10-L16) | F2 | C2 |
| H19 | P1 | [Una nueva ficha puede heredar una reserva previa](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0001_panel.sql#L21-L27) | F1 | B5 |
| H20 | P2 | [El historial no explica todos los cambios que afectan al público](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/supabase/migrations/0004_place.sql#L77-L86) | F2 | C2 |
| H21 | P1 | [Contenido deja de abrir si no hay fotos](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/Panel.tsx#L215-L220) | F2 | C5 |
| H22 | P1 | [La pieza abierta conserva un precio anterior](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L37-L39) | F2 | C5 |
| H23 | P1 | [Se puede anunciar una venta o rebaja sin que haya sucedido](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L201-L207) | F2 | C5 |
| H24 | P2 | [Un guardado fallido puede parecer recuperado](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/ContentStudio.tsx#L103-L126) | F1 | B5 |
| H25 | P0 | [Preparar un video puede mover el punto de la web](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/PlaceEditor.tsx#L21-L28) | F0 | A8 |
| H26 | P1 | [Un multipolígono puede duplicar la superficie](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/land.ts#L38-L43) | F2 | C4 |
| H27 | P1 | [El sistema puede llamar catastral a una estimación](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/land.ts#L38-L43) | F2 | C4 |
| H28 | P2 | [El panel y SQL eligen centros distintos en empates](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/public.ts#L30-L48) | F2 | C4 |
| H29 | P0 | [Dos pantallas de prueba responden en producción](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/%5Btenant%5D/muestra/page.tsx#L11-L18) | F0 | A2 |
| H30 | P1 | [Ocultar una ficha no retira sus imágenes](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/EditListing.tsx#L64-L80) | F1 | B3 |
| H31 | P1 | [El exportador conserva un crédito fijo y muestra el terreno](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/components/basemap.ts#L3-L10) | F1 | B3 |
| H32 | P1 | [Sin base, la compilación pública vuelve al catálogo de muestra](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/lib/tenants.ts#L30-L46) | F1 | B2 |
| H33 | P0 | [Las once ofertas aparecen disponibles sin validación vigente](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/README.md#L33-L37) | F0 | A1 |
| H34 | P1 | [La aptitud del campo de 28,5 ha tiene dos versiones](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/public/romero/photos/campo285.jpg) | F1 | B4 |
| H35 | P1 | [La superficie del predio no es la de los tres lotes](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/data/sample-loteo.json#L1-L10) | F1 | B4 |
| H36 | P1 | [Un cruce de calles se presenta como destino exacto](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/public/romero/photos/lote625.jpg) | F1 | B4 |
| H37 | P1 | [«Avisame» cambia de etapa según el documento](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/07-open-decisions.md#L14-L21) | F1 | B6 |
| H38 | P1 | [El recorrido promete registro automático y métricas sin respaldo actual](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/app/recorrido/steps.ts#L8-L12) | F1 | B6 |
| H39 | P1 | [Aprobar y publicar son acciones indistinguibles](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L8-L20) | F1 | B4 |
| H40 | P2 | [El costo del servicio queda fuera de la estimación técnica](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/06-discovery-form.md#L49-L56) | F5 | T4 |
| H41 | P1 | [El modelo de datos envía a una migración inexistente](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/04-data-model.md#L3-L12) | F1 | B1 |
| H42 | P2 | [El diagrama técnico combina planes futuros con la solución actual](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/03-architecture.md#L6-L35) | F1 | B1 |
| H43 | P2 | [La segunda inmobiliaria exige más que una fila](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/10-stack-and-saas.md#L27-L36) | F3 | D1 |
| H44 | P2 | [Las instrucciones de acceso y publicación se contradicen](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/11-agency-system.md#L78-L85) | F1 | B2 |
| H45 | P1 | [La ruta de arranque del README falla en Windows](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/package.json#L8-L20) | F1 | B1 |
| H46 | P2 | [La demo falla en Windows y el arranque real sigue otro camino](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/demo/build.mjs#L8-L18) | F1 | B1 |
| H47 | P1 | [La prueba de salida a producción deja fuera fallos del negocio](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/test/navegador.mjs#L36-L51) | F1 | B1 |
| H48 | P2 | [La guía visual y el estado del proyecto describen revisiones distintas](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/blob/21a98662b221df6af09b8ad8e6c09e063a42d730/docs/09-design-system.md#L16-L20) | F1 | B6 |
