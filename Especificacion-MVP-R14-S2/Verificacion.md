# Verificación de R14-S2

[Índice](LEEME.md) · [Resolución por hallazgo](Resolucion.md) · [Plan y método](Plan.md)

**Resultado del corte documental.** Se aplicaron los 20 cambios de diseño. El registro operativo parte en Pendiente, con cero casos del piloto aceptados. Las validaciones siguientes son locales y reproducibles con los artefactos del paquete.

| Comprobación | Evidencia y resultado |
| --- | --- |
| Integridad de origen | Los 79 archivos de la edición S1 conservan sus huellas. El registro de procedencia identifica R3, el cuestionario y la auditoría. |
| Cobertura | Los 20 hallazgos se vinculan a trabajo y reglas. El plan contempla nueve módulos y ET, 50 reglas, 44 historias, 11 decisiones, 54 elecciones recomendadas, 15 criterios y 67 líneas. Cada dependencia de ejecución tiene antecedente y orden válido. |
| API | Swagger Parser y Ajv 2020 con formatos. 49 operaciones, 84 esquemas, 354 ejemplos incluidos errores y 38 casos del perfil con resultado esperado. Método, ruta, permisos y códigos cotejados. Las 49 operaciones figuran en la selección de 43 pruebas. |
| Datos | El analizador DBML reconoce 19 tablas. Se cotejaron 198 columnas por nombre, tipo y nulabilidad y 55 relaciones por extremos y orden. Los seis índices parciales documentados requieren implementación y prueba en B12. |
| Estados | Las 56 transiciones están reflejadas por origen, destino y acción en los gráficos de estados. Se verificaron fuentes Markdown, 17 pares Mermaid y SVG y rutas de lectura internas. |
| Motor | El modelo RN08-S2.1 se ejecutó con dos instancias locales de ZenEngine. Los 18 resultados coincidieron. También se verificó falta exclusiva de fracción y cuatro entradas inválidas. No se usaron credenciales ni fichas reales. |
| Libro | Reimportación y recálculo con Artifact Tool en memoria. 16 hojas y 16 situaciones de comprobación. Se contrastaron las tablas de trabajo, reglas, ensayos, acuerdos, hallazgos y supuestos con los CSV. No se usó Excel de escritorio. |
| PDF | Se revisaron las 38 páginas y se contrastaron sus 50 reglas, 20 correcciones, once hipótesis y 67 criterios específicos con las fuentes normalizadas. |
| Presupuesto | 1.514 horas y USD 46.608,99. No se obtuvo una estimación independiente del esfuerzo incremental de los nuevos controles. Confirmar capacidad real de absorción al planificar. |

## Cómo repetir las comprobaciones

1. Comparar los archivos con el manifiesto de huellas. Para el motor validar cada entrada de [Casos-18](zen/Casos-18.json) contra [Entrada](zen/Entrada.json). Evaluar [RN08](zen/RN08.json), validar contra [Salida](zen/Salida.json) y comparar exactamente decisión y lista con esperado. Consultar [resultados locales](zen/Ensayo-local.json). Repetir en API y trabajador con la misma asignación por agencia.
2. Resolver las referencias de [OpenAPI](api/openapi.json). Para cada [caso contractual](api/Casos-contrato.json), validar ejemplo contra el esquema indicado y exigir que coincida con valido. T08 pasa la forma y debe fallar en el backend por igualdad del punto público y privado. La validación estructural no demuestra autorización ni persistencia.
3. En una copia del libro, usar el protocolo del [plan](Plan.md). Para la simulación favorable usar V7, lotes A1 y B1 por agencia, 65 líneas previas aceptadas y B63 con referencia, acuerdos, firmas distintas, actas de candidata, 43 pruebas, ocho críticos y 18 verificaciones conformes. Usar doce referencias únicas y una ronda correcta por código, alternada. Registrar 100 y 70 segundos, 3 y 2 minutos de Romero, cero de Coevo y cero errores. Simular diez días, compromiso y ausencia de incidentes. Debería aparecer Evaluar con Romero.
4. Variar por separado B94 bloqueado, un lote cruzado, firma faltante, un identificador duplicado, tiempo cero, método incompleto, falta de horas, sprint R99, un incidente, tarifa ausente o discrepancia RN08. Ninguno debe dar una recomendación favorable. En un caso con error de piloto y segunda ronda exitosa se preservaron 200 y 140 segundos y un error. Cambiar sólo la candidata y las versiones de las pruebas a V8 tampoco basta. [Valores obtenidos](control/Simulaciones.csv).

## Qué sigue pendiente

El sistema no se desplegó. Las pruebas de producto, seguridad de acceso, recuperación, concurrencia y carga, la disponibilidad real del equipo y la validación con Romero siguen abiertas. No se cambiaron el repositorio, las migraciones, los servicios, los permisos ni las configuraciones de producción. Todos los resultados de laboratorio son independientes de las actas humanas.
