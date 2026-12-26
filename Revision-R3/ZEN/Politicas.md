# ZEN Engine | Contrato funcional y operativo · R3

[Índice](../LEEME.md) · [Arquitectura](../Analisis-funcional-BPMN/Arquitectura-objetivo.md) · [Matriz completa](Matriz-reglas.md) · [Ensayos reproducibles](laboratorio/LEEME.md)

## Decisión de diseño

Usar [ZEN integrado al proceso](https://docs.gorules.io/developers/deployment/embedded) en la API y en el trabajador de avisos con el [SDK para Node.js](https://docs.gorules.io/developers/sdks/nodejs). Modelar reglas variables en tablas de decisión [JDM](https://docs.gorules.io/developers/jdm/standard). Sólo se admiten nodos de entrada, tabla y salida en esta propuesta. No ejecutar código de clientes ni permitir nodos de función o accesos externos. El criterio de coincidencia es primera fila aplicable. Una fila final sólo puede aceptar una entrada previamente validada.

Las reglas propuestas derivan de las RN del análisis. El detalle de los ejemplos de fotos y superficie, las categorías de novedad y los criterios de reingreso requieren validación. La aprobación del diseño técnico no constituye esa validación. El laboratorio es un conjunto de ejemplos, sin permiso de uso en producción.

## 1. RN08 · Mínimos para autorizar una ficha

**Dueño E02.** D04 fija los mínimos por tipo. E03 y E07 acreditan las evidencias. La API verifica agencia activa, permiso, inmutabilidad de referencia, tipo y operación confirmados, título, zona autorizada, estado, precio o consulta explícita, difusión y versión. No se consulta al motor al guardar borradores, rechazar, ocultar ni retirar.

**Entrada limitada.** tipo es el tipo confirmado. fotoApta indica que hay material válido para la revisión. medidaApta indica que existe una medida comercial confirmada de la clase que corresponde. La ausencia de una evidencia comercial se expresa como false. Desconocer por falla técnica si hay evidencia suspende la evaluación. No inferir hectáreas desde un contorno.

**Resultado.** COMPLETAR aporta un motivo a VistaPrevia.faltantes y evita presentar una ficha completa. CONFORME significa que se cumplieron los requisitos adicionales. La API sigue comprobando los universales. La tabla de ensayo contiene un requisito por tipo y devuelve el primer faltante adicional. Si D04 exige varios simultáneos, acordar si se devuelven todos y ampliar el contrato y las pruebas antes de activar.

**Ejemplo de ensayo, pendiente D04.** Para un campo sin medida comercial confirmada la tabla pide superficie en ha. Para un lote pide m² y para una casa se prueba requerir foto. Esto no establece una cantidad mínima real. Si D04 habilita ficha sólo textual se sustituye esa fila y se vuelve a probar. Tipos sin política aprobada conservan borrador, sin permiso implícito para publicar.

```mermaid
sequenceDiagram
    actor R as Responsable
    participant A as API modular
    participant D as PostgreSQL
    participant Z as ZEN local
    R->>A: Aprobar con clave y versión
    A->>D: Verificar permiso, idempotencia y revisión
    alt Resultado definitivo existente
        A-->>R: Resultado autorizado ya confirmado
    else Comando nuevo y habilitado
        A->>Z: RN08 con hechos mínimos
        alt Falta un requisito
            A-->>R: 422 con faltantes
        else Motor no disponible
            A-->>R: 503 sin publicar
        else Conforme
            A->>D: Revalidar, confirmar versión, evento y trabajo
            D-->>A: Conflicto o confirmación atómica
            A-->>R: 409 o 200
        end
    end
```

## 2. RN31 · Comparar un pedido con una oferta

**Dueño E06.** Filtrar primero por agencia, membresía autorizada, contacto permitido, pedido activo y oferta publicada, disponible, vigente y visible. Limitar candidatos por consultas indexadas en PostgreSQL y PostGIS. La API calcula tipoOk, operacionOk, zonaOk y superficieOk usando criterios literales, conversión exacta de ha a m² y superficies homólogas. Sin restricción explícita, el criterio opcional se considera satisfecho. No tratar un hecho desconocido obligatorio como verdadero.

**Precio.** El backend devuelve cumple, excede, incomparable o sin_tope. Usa aritmética decimal y ambos topes si existen. Una incompatibilidad de moneda, base o importe desconocido se separa para revisión. sin_tope requiere que no haya límite y el precio sea interpretable. No aplicar cotizaciones implícitas. Un exceso demostrado de cualquier tope excluye. Si falta evidencia para determinarlo, conservar la incertidumbre.

**Salida.** Probar tipo, operación, zona y superficie en ese orden. Cualquier incumplimiento devuelve EXCLUIR y su motivo antes del precio. Un exceso excluye. Un precio incomparable devuelve REVISAR. Únicamente COINCIDE integra el conjunto apto. El adaptador verifica que una salida nunca amplíe el conjunto permitido y proyecta clasificacion y motivos de Coincidencia. E04 y E06 comparten cálculos duros. Comparar sobre la misma instantánea y filtros equivalentes. Ante discrepancias bloqueantes detener activación. Paginar sobre resultados filtrados, sin perder candidatos entre páginas.

**Ejemplo sintético.** 100 ha por USD 2.000/ha dan USD 200.000. Con tope total de USD 190.000 se excluye aun si el máximo unitario es USD 2.100. Una moneda incomparable se muestra para revisión, nunca como aviso listo. El motor no recibe valores monetarios ni teléfonos.

## 3. RN33 · Novedad y revisión humana

**Dueño E06.** Tras una coincidencia apta, el trabajador comprueba si ya existe la clave (agencia, pedido, oferta, versión comercial). Sólo evalúa una opción nueva. El servidor distingue primera coincidencia, rebaja comparable comprobada, reingreso acreditado, cambio editorial y otro cambio. No inventar una rebaja por conversión ni incrementar la versión comercial por ortografía. D06 debe resolver qué se considera reingreso, la precedencia de eventos simultáneos y los cambios que justifican revisión.

**Salida de ensayo.** primera produce PROPONER. rebaja y reingreso producen REVISAR. editorial y otro producen OMITIR. Sólo los dos primeros resultados permiten crear un pendiente bajo la restricción única vigente. El operador revisa y marca o descarta. REVISAR en RN31 bloquea la generación de avisos. REVISAR en RN33 corresponde a una novedad de una coincidencia ya apta.

**Al marcar.** No invocar otra vez la ruta de creación. Cargar la novedad original acreditada y verificar que siga válida. Revalidar RN31 y RN33 con el paquete activo y la versión comercial actual, estado del pedido, autorización y disponibilidad. Si cambió la versión, exigir recarga. Si perdió elegibilidad, invalidar la opción y no marcar. El descarte manual no requiere motor. La marca no implica envío ni recepción.

```mermaid
flowchart TD
    T["Trabajo pendiente"] --> V{"¿Oferta disponible, pedido activo y contacto permitido?"}
    V -->|No| X["Anular o excluir"]
    V -->|Sí| C["API · calcular hechos exactos"]
    C --> M{"RN31"}
    M -->|Excluir| X
    M -->|Revisar| P["Precio a revisar, sin aviso"]
    M -->|Coincide| K{"¿Clave ya registrada?"}
    K -->|Sí| S["Sin duplicado"]
    K -->|No| N{"RN33"}
    N -->|Omitir| S
    N -->|Proponer o revisar| R["Revalidar y guardar un solo pendiente"]
    R --> H["Asesor marca o descarta"]
    M -->|Falla| F["Pausar, alertar y reintentar con límite"]
    N -->|Falla| F
```

## 4. Contratos de aplicación

| Operación | Modelo | Cuándo | Contrato adicional |
| --- | --- | --- | --- |
| E02_11 | RN08 | previa | Devolver los faltantes de RN08 junto con los mínimos generales. No adjuntar ficha si hay faltantes. |
| E02_12 | RN08 | enviar, aprobar | Reevaluar RN08 al enviar y aprobar. Devolver 422 si falta evidencia. Rechazar prescinde de ZEN. |
| E02_13 | RN08 | mostrar | Reevaluar RN08 al mostrar. Ocultar y retirar siguen las reglas de dominio sin consultar ZEN. |
| E06_09 | RN31 | coincidencias | Clasificar hechos calculados por el servidor. Excluir incompatibles. Mapear coincide o revisar y motivos sin crear avisos. |
| E06_10 | — | lista | Leer avisos persistidos y su vigencia sin recalcular políticas ni insertar pendientes. |
| E06_11 | — | detalle | Leer la opción con vigencia comprobada. El detalle por sí solo no habilita marcar. |
| E06_12 | RN31 RN33 | marcar | Al marcar revalidar ambas políticas y la clave comercial. Descartar prescinde de ZEN. |

No se crea una ruta para ejecutar decisiones. La API conserva sus 80 operaciones, 122 esquemas y perfiles. Las cinco operaciones con evaluación explícita conservan sus respuestas y códigos. El trabajador usa las mismas políticas sin invocar una ruta pública. Un GET no modifica el dominio.

| Condición | Acción |
| --- | --- |
| Permiso ausente | Aplicar 401, 403 o 404 según el contrato vigente, antes de evaluar. |
| Requisito de negocio incumplido | Previa 200 con faltantes. Escritura 422 REGLA con campos permitidos. |
| Versión o transición en conflicto | 409 CONFLICTO. Recargar y pedir revisión. |
| Contrato externo inválido | 400 según el contrato. No aceptar hechos calculados por el cliente. |
| Modelo, salida, contexto interno o plazo inválidos | En modo activo, 503 SIN_CONFIRMACION sin éxito parcial. En tarea, pausar y alertar. |
| Escritura incierta | Verificar ET_01 y la clave antes de repetir. Los comandos confirmados conservan su resultado. |

## 5. Operación por agencia y por versión

1. Producto redacta el ejemplo y su contraejemplo. Romero valida D04 y D06. Técnica valida contrato, orden y cobertura de filas, nodos permitidos y compatibilidad del SDK. D12 registra responsables, paquete admitido y criterios de reversión.
2. Guardar en Git modelos JDM, contratos, fixtures y manifiesto inmutable por versión de producto. El manifiesto relaciona agencia verificada y modelo con versión y huella del archivo. Empaquetarlo con la imagen. Las muestras no son el manifiesto de producción. Sin asignación no tomar la política de otra agencia. La caché incluye agencia, modelo, versión y huella.
3. Precargar en la nueva imagen y comprobar que API y trabajador usan el mismo manifiesto. Aislar el despliegue candidato, medir el comportamiento en sombra con entradas autorizadas y comparar con resultados de referencia. Una sombra no concede permisos, guarda avisos ni publica. Sin base operativa aprobada usar sólo el entorno de ensayo.
4. Revisar casos, tiempos y diferencias antes de habilitar por grupo. No dar por aceptada una política sin evidencia. Durante el cambio de lote drenar tareas, mantener una versión activa por agencia y coordinar el cambio de tráfico. Detener si no se puede comprobar que las réplicas coinciden.
5. Antes de un efecto cotejar de nuevo el contexto, versión de datos y versión del lote. Si cambian entre evaluación y confirmación, abortar y reevaluar con datos actuales o devolver conflicto. No conservar bloqueos mientras se espera un servicio externo. Insertar efecto, actividad y trabajo en una sola transacción.
6. Ante degradación, frenar el avance y regresar al lote previamente aprobado. Las decisiones confirmadas se conservan. Reprocesar sólo pendientes vigentes sin duplicar. Una regla nueva no despublica retroactivamente. Si se detecta exposición incorrecta, ocultar de inmediato por el circuito de seguridad y revisar versiones afectadas.

## 6. Disponibilidad, datos y verificación

Mantener plazos y límites por operación y lotes de candidatos acotados. Definir los valores tras medición en B55, B66 y B95. Medir duración p95, consumo de memoria, saturación, errores, versiones discrepantes, retraso de cola y diferencias por modelo. Evitar identificadores personales en métricas. Un fallo lógico debe quedar acotado a la decisión. Un fallo del binario nativo puede derribar el proceso. Ensayar reinicio y continuidad con réplicas sanas y con la imagen Docker real.

Si el motor no responde, detener las escrituras que requieren decisión sin habilitar automáticamente. Aplicar reintentos limitados con espera creciente, alerta y revisión manual. Conservar ocultación, retirada según estado, revocación, baja, descarte, reserva y cierre. Si el dato de disponibilidad no es fiable se detiene la difusión aun cuando ZEN funcione.

Ver [modelo de datos](../Especificacion-funcional/datos/Modelo.md) y [pruebas de integración](../Especificacion-funcional/Pruebas-de-integracion.csv). El número de revisión editorial, la versión de escritura, la versión comercial y la del paquete son independientes. No usar la versión JDM para crear otra oportunidad de contacto. El registro interno de un resultado no incluye entradas completas, información personal ni trazas crudas de ZEN.

## 7. Ejemplos de mensajes internos de ensayo


**RN08-01**

```json
{
  "entrada": {
    "tipo": "campo",
    "fotoApta": true,
    "medidaApta": false
  },
  "resultado": {
    "decision": "COMPLETAR",
    "motivo": "superficie_ha"
  }
}
```

**RN31-06**

```json
{
  "entrada": {
    "tipoOk": true,
    "operacionOk": true,
    "zonaOk": true,
    "superficieOk": true,
    "precio": "incomparable"
  },
  "resultado": {
    "decision": "REVISAR",
    "motivo": "precio"
  }
}
```

**RN33-02**

```json
{
  "entrada": {
    "evento": "rebaja"
  },
  "resultado": {
    "decision": "REVISAR",
    "motivo": "rebaja"
  }
}
```
