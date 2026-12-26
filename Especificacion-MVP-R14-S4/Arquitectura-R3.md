# Arquitectura R3 del piloto · R14-S4

**Romero · Arquitectura R3 · Propuesta interna.** Las once decisiones siguen pendientes. Para iniciar se exige evidencia y doble conformidad D17.

[Índice](LEEME.md) · [Resolución de auditoría](Resolucion.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Plan](Plan.md) · [Supuestos](Supuestos.md)

Se conserva la separación de R3, con el perfil de 14 sprints. Las líneas continuas expresan dependencias del diseño. Redis sigue como opción. La prueba de una única instalación no demuestra continuidad distribuida.

[Mermaid editable](diagramas/Arquitectura-R3.mmd) · [Gráfico](diagramas/Arquitectura-R3.svg)

```mermaid
flowchart LR
 C["Panel y catálogo de ensayo"] --> N["NGINX"]
 N --> W["Web Next.js"]
 N --> A["API por agencia"]
 W --> A
 K["Clerk · identidad"] --> A
 A --> D[("PostgreSQL y PostGIS")]
 A --> P["ZEN local · sólo RN08"]
 T["Trabajador"] --> D
 T --> J["ZEN local · mismo lote asignado"]
 T --> O["Almacén privado de objetos"]
 A --> O
 A --> M["Métricas, trazas y alertas"]
 T --> M
 A -.-> R["Redis opcional B100 y B101"]
```

| Componente | Trabajo | Responsabilidad |
| --- | --- | --- |
| Entrada | B10, B11, B14–B17 | NGINX enruta web y API separadas en Docker. La web no accede a SQL ni al motor. Clerk acredita identidad. La API vuelve a comprobar agencia, perfil y acción. |
| Persistencia | B12, B84, B87 | PostgreSQL con PostGIS en red privada. Hacer atómicos el cambio, el comando propio, la actividad aplicable y la tarea. Tras incertidumbre conciliar con ET_01 si se conserva permiso. E01_10 reutiliza la clave original. |
| Políticas | B75–B78, B81, B82 | RN08 embebida en API y trabajador con manifiesto por agencia. Hechos mínimos sin datos privados. Comparación en sombra sin efecto comercial. Reversión mediante último lote sano verificado. |
| Imágenes | B26, B27, B86, B88 | Original y copia privados en almacén compatible con S3. Revisión de origen obligatoria. Tarea con intento creciente y vencimiento. La baja prevalece sobre resultados tardíos. |
| Entrega | B33–B38, B89, B90 | Lectura SQL puntual e índice de referencia, geometría pública con GiST y cursor estable. Revalidar contra el primario. no-store para información revocable, 404 para oculta y 410 para retirada. |
| Observación | B85, B91–B93 | NGINX limita tráfico grueso. API reserva capacidad por agencia y operación. OpenTelemetry, métricas y alertas con Prometheus y Grafana. Aislar los fallos del colector. |
| Continuidad | B48, B54, B55, B60a/b, B94 | Restaurar base, permisos, imágenes, trabajo y políticas. Conciliar bajas posteriores y verificar D08. Si una dependencia imprescindible es incierta, bloquear la acción y pasar a manual. |

## Condición previa a B93

D02 delimita el entorno y la autorización técnica. Antes de ejecutar, completar y aprobar la [ficha de carga](control/Carga-D02.csv) por versión y ámbito. B92 demuestra la alerta y precede a B93. No reutilizar cifras sintéticas como objetivos de producción. Si falta cualquier límite, titular, canal o acta, el informe queda pendiente.

| Ruta o clase | Carga de ensayo | Medida a acordar | Resultado mínimo |
| --- | --- | --- | --- |
| E04_01 mapa y lista | Agencias A y B, ventana, filtros, cardinalidad y concurrencia | p50, p95, p99, filas, bytes, tiempo de espera y cancelación | Resultados equivalentes. Desechar consultas tardías. Cupo agotado devuelve 429. |
| E04_02 y E04_03 | QR repetidos y descargas mientras cambian permisos | Tiempo y errores, saturación y caché | Lectura del primario. No entregar datos anteriores a una baja. Sin acceso al original. |
| E02_13 | Baja de A mientras A satura y B consulta | Latencia máxima de baja y reserva de escritura | Ocultar y proteger incluso con ZEN indisponible. Sin primario fiable interrumpir servicio, 503. |
| E07_01 y trabajo | Tamaño de fotos, ráfagas, pausa y reanudación | Concurrencia, antigüedad de cola, plazo, espera, dispersión y tope de reintentos | Una copia válida por encargo. Un intento vencido no confirma. Intervención humana si el efecto es incierto. |
| API, trabajador y base | Despliegue transitorio, agotamiento del pool o caída del exportador | Conexiones, CPU, memoria, error, plazo de adquisición y alerta | Preservar capacidad de bajas y de la segunda agencia. Cola de telemetría acotada y sin información personal. |


## Medición de continuidad

Acordar los tres [umbrales de D08](control/Recuperacion-D08.csv) antes de B54. B94 compara cada medida con su límite y enumera hechos por conciliar. Pérdida tolerada no habilita republicar material revocado. Comparar contra el registro de cambios y la planilla controlada por canal. Si falta evidencia externa de una baja, no abrir esa oferta. En incertidumbre de ámbito amplio mantener el canal aislado y usar contingencia hasta conciliar. Registrar detección, alerta, responsable, retorno manual y reapertura.


## Opciones de escala

Calcular para B84 las conexiones máximas por cliente multiplicadas por réplicas simultáneas, incluidas las de transición, más procesos auxiliares. Reservar administración y monitorización. Medir presión antes de evaluar PgBouncer B98. B99 sólo contempla recursos públicos inmutables. B100 coordina cuotas con Redis si se demuestra necesidad entre réplicas. B101 requiere un beneficio medido con datos reconstruibles. Nunca trasladar permiso, sesión, vigencia, cola durable o decisión final a una caché. Mantener SQL directo en el piloto. D11 y D18 siguen fuera, como la habilitación de tráfico distribuido.

## Evidencia y límites de R3

En una copia por candidata, registrar en Actas las referencias externas de D12 A y B, B59, D17 Romero y D17 titular con la versión y los lotes que cada acta acepta. Comparar contra Candidata y las 18 observaciones de RN08. Las referencias de las dos firmas deben ser distintas tras normalizar. Un cambio de versión o lote exige nueva copia, repetir evidencia y renovar actas antes de B61. El libro orienta la revisión humana.

AC3 verifica once referencias, dos canales y retorno manual. PR46 acredita recuperación. S05 se comprueba en Actas y Simulaciones. S06 se prueba con Jornadas, Intentos y Casos. S08 requiere Agenda y disponibilidad humana ratificada. Una evidencia parcial no acredita los demás controles.

El libro es un instrumento de revisión de la agencia y el equipo. No es un servicio de R3, ni emite credenciales ni autoriza tráfico. La verificación documental conserva los servicios, el aislamiento y las condiciones de recuperación. Ver [Control de candidata](Control.md) y [disponibilidad efectiva](control/Disponibilidad.csv).

## Alcance de los cambios de S4

El registro privado de precisión se consulta en el primario, sin modificar el alcance de ZEN ni confiar derechos a Redis. OP-P y OP-D son procedimientos restringidos de la aplicación existente, sin nuevas rutas HTTP. La evidencia documental permanece bajo custodia de la agencia. Para OP-D se propone un expediente lógico separado por agencia en el almacén privado de objetos de R3. El solicitante no aporta un estado de autorización. Cada folio se crea una vez con condición de ausencia y contenido inmutable. Los cambios de situación se registran por separado. Ante indisponibilidad del expediente, se difiere sólo el descarte sin revisión que requiere ese cotejo. La pérdida de almacenamiento o del motor no condiciona la orden urgente de ocultar o proteger si el primario y los controles necesarios están disponibles.

El control común de membresía activa y agencia activa aplica a R, O y S en acciones comerciales. Clerk prueba identidad. El backend resuelve el contexto por acción, sin herencia entre perfiles. U sólo puede consultar su identidad y gestionar la propia invitación según su contrato. V consulta las tres rutas públicas de ensayo y no recibe contenido de una suspendida. La suspensión conserva inventario y corta accesos, procesamiento y preparaciones. Ninguna nueva lectura puede servir una respuesta vieja.

P requiere identidad verificada y facultad administrativa de plataforma sobre la agencia. E01_02 admite alta sin agencia previa. E01_04 responde a P exclusivamente con EstadoPlataforma, incluso en Activa. E01_03 devuelve la misma vista. Durante la suspensión sólo se admiten para P la lectura mínima, la conciliación ET_01 sobre sus propias E01_02 o E01_03 y el restablecimiento mediante E01_03. Mantener aislados el resto de los comandos y la cartera. R, O y S sólo reciben Agencia en E01_04 cuando la agencia y su vínculo están activos.

Si se pierde la respuesta a la suspensión, P consulta ET_01 con la clave original. Ausencia no prueba fallo. Reconciliar o repetir la intención antes de una orden distinta. Consultar E01_04 para obtener la versión vigente y luego pedir estado activa con motivo, clave nueva y X-Version-Esperada. La plataforma verifica localmente una identidad responsable habilitada con vínculo R vigente, permisos revisados y constancia del control. P no consulta cartera ni listados comerciales. Responder 409 por versión vieja, 422 si falta un requisito o 503 si la comprobación es incierta. Sólo después del control correcto pasar a Activa con 200. Recalcular elegibilidad por recurso, sin reabrir lo oculto, retirado o vencido ni restaurar preparaciones caducadas. La agencia B no cambia.

[Fuente Mermaid](diagramas/Plataforma.mmd) · [Gráfico](diagramas/Plataforma.svg)

```mermaid
flowchart LR
 A["P suspende A"] --> B["ET_01 propio"]
 B --> C["E01_04 mínimo"]
 C --> D{"Versión y controles"}
 D -->|Válidos| E["Activar y revalidar"]
 D -->|Faltan| F["Mantener suspensión"]
```

En B94 restaurar y reconciliar las constancias, revocaciones y expedientes junto con los datos de oferta, archivos, trabajos y asignación RN08. No reabrir mientras la vigencia sea incierta. [Ver secuencia de comprobación](Resolucion.md).
