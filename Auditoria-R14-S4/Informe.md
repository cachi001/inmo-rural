# Auditoría de R14-S4 · Coevo Inmobiliarias

**Piloto Romero · Arquitectura R3 · Revisión documental e instrumental**

[Informe PDF](Auditoria-R14-S4.pdf) · [Cierre de N06 y H01–H09](Cierre-10.csv) · [Diez hallazgos adicionales](Hallazgos-10.csv) · [Inventario](evidencia/Inventario-123.csv)

## Dictamen

N06 sigue parcialmente abierto. Los nueve hallazgos de S3 tienen una corrección documentada. Cuatro se comprobaron en los artefactos y cinco requieren ejecutar el sistema para confirmar su comportamiento. Ninguno tiene aceptación real registrada.

Recomiendo mantener pendiente la autorización del piloto. Cerrar primero N06 y A01–A03, definir los resultados de API y completar la trazabilidad. Después corresponde ejecutar la regresión con la misma candidata y validar los acuerdos con Romero.

Se auditó la copia local de Coevo-Piloto-R14-S4.zip contra su carpeta extraída, las observaciones originales de S2 y S3 y las referencias incorporadas de R3. Los archivos de S4 se conservaron intactos. Las prioridades y soluciones del informe son propuestas de auditoría.

Los diez hallazgos nuevos se distribuyen en tres P1, cinco P2 y dos P3. N06 se contabiliza aparte. Las referencias de pares y jornadas se evalúan en N06. A01 corresponde a las dos conformidades D17.

P1 requiere una decisión antes de confiar en la evidencia o el flujo de protección. P2 afecta un contrato o la comprobación integrada. P3 aclara una precondición o un extremo de baja frecuencia. Estas prioridades no sustituyen las del backlog.

| ID | Prioridad | Observación | Tareas y reglas |
| --- | --- | --- | --- |
| A01 | P1 | Una firma puede quedar sin folio legible | E09, ET · B57, B59, B61, B63, B64 · R13–14 · RN47/50 |
| A02 | P1 | Falta una salida para un borrador con permiso | E02, E03 · B12, B21–23, B29, B32 · R02, R05, R08 · RN08/10/38 |
| A03 | P1 | La protección urgente y el 422 se superponen | E02, E03, E04 · B29, B32, B33, B38 · R08–10 · RN10/15/25/38 |
| A04 | P2 | La confirmación puede omitir datos de cotejo | E02, E05, E08, ET · B11, B30, B32, B94 · R03, R08, R12 · RN42/48 |
| A05 | P2 | El esquema admite una agencia suspendida completa | E01, ET · B11, B14, B16, B33 · R03–04, R09 · RN05 |
| A06 | P2 | Faltan vínculos de baja y recuperación | E02, E03, E08, ET · B32, B94, B57 · R08, R12–13 · RN10/38/42/48 |
| A07 | P2 | PR08 adelanta una comprobación de respuesta | E03, E04 · B33, B89, B38 · R09–10 · RN10/23/38 |
| A08 | P2 | Falta decidir el reintento de preparación | E04, ET · B37, B38, B57 · R10, R13 · RN22/23/48 |
| A09 | P3 | AC9 no explicita el origen de persona_id | E01, E02, ET · B17, B18, B32, B57 · R04, R08, R13 · RN05/42/48 |
| A10 | P3 | El total rural puede superar el formato de salida | E02, E04, E06 · B20, B34, B90 · R05, R09–10 · RN19/30/32 |

## Qué se corrigió

H01 y H04 se reprodujeron en el libro y el esquema. H06 y H09 se verificaron en el orden y en la cobertura declarada. H02, H03, H05, H07 y H08 definen el procedimiento esperado. La [matriz de cierre](Cierre-10.csv) conserva los criterios originales y las verificaciones pendientes.

| ID | Dictamen | Resultado | Prueba pendiente |
| --- | --- | --- | --- |
| N06 | Parcial | La cronología y los días se controlan. La comparación de folios admite un duplicado tras normalizar espacios interiores. | Repetir con claves normalizadas, verificar diez jornadas reales y ratificar D10. |
| H01 | Reproducido | Las rondas previas se comparan por código. El contacto exacto pasa y el solape bloquea. Los errores persisten. | Cotejar el reloj con la bitácora y conservar el historial completo. |
| H02 | Especificado | OP-P fija responsable, punto, vigencia y baja. Hay 11 atributos y cuatro relaciones. La forma de la solicitud no acredita el permiso. | Probar 422, 200 sin llegada y 503, luego revocación y QR. Resolver A02, A03, A06 y A07. |
| H03 | Especificado | P puede consultar la vista mínima, conciliar su comando y reactivar. R, O y S quedan sujetos al vínculo y agencia activos. | Probar los perfiles en dos agencias, la pérdida de respuesta y la lectura pública. Ver A05. |
| H04 | Reproducido | El esquema Texto rechaza ocho entradas de blancos y admite cuatro referencias significativas en las cuatro familias. | Comprobar 400 sin escritura y cotejar el respaldo real tras superar la validación de forma. |
| H05 | Especificado | Con versión de oferta 12 y comercial 7, la preparación captura 7. Copiar usa la versión propia. El borrador privado no la invalida. | Probar GET caducada sin material y copia 409 con ambas claves. Resolver A07 y A08. |
| H06 | Secuencia verificada | B28 habilita la previa. B29 termina PR21. B30 y B31 preceden a B32, que completa PR22, PR05 y AC9. B57 repite. | Ejecutar la secuencia completa y repetir los casos sobre la misma candidata. |
| H07 | Especificado | PR05 agrega ocultar antes de liberar. PR06 separa reintento, cambio de ruta válida y cuerpo inválido con nueva clave. | Exigir un éxito y un conflicto, mismo ID al repetir, 409 por otra ruta válida y 400 por forma. |
| H08 | Especificado | OP-D indexa por agencia, persona y clave. Vincula una actividad sin crear una publicación ficticia. Falta asegurar la respuesta de conciliación. | Recuperar el folio tras perder la respuesta y restaurar. Cerrar A04, A06 y A09. |
| H09 | Cruce verificado | Las 161 referencias de S3 siguen presentes. Ocho nuevas suman 169. Los 43 casos reflejan la unión funcional y de API. AC1 sigue sin ruta. | Repetir la selección por módulo. A09 trata una precondición de OP-D que aún queda implícita. |

## N06 · Se corrigió la cronología, queda pendiente la unicidad

De los 104 escenarios comparables con S3 sólo cambió C24 en Y17, Y32, Y33 y Y35. Los cuatro ahora piden corregir los datos. S4 añade Y47–Y51. Las 58 simulaciones X mantienen C24. El libro sin completar, X01, indica «Pendiente» en C15, cero pares y «Faltan pares» en C24.

En el caso W34 la referencia de C01 es «Evidencia 1». C02 usa el mismo texto con un espacio no separable U+00A0 entre la palabra y el número. Al normalizar ambos textos dan la misma clave. El libro contó 12 pares y ofreció evaluar. Con dos referencias literalmente idénticas, W42 contó 10 y pidió completar los pares.

Casos!P comprueba la longitud tras sustituir U+00A0 y recortar espacios, pero cuenta coincidencias con la cadena original de S. Un separador interior puede mantener la longitud. En D17 se comparan dos valores normalizados, por eso W41 sí bloquea el mismo cambio. U+200B, un carácter invisible, queda fuera de ambos controles.

| Caso | Condición | Control C24 observado |
| --- | --- | --- |
| X55 | Nueve días acreditados con diez declarados | Falta evidencia |
| X44 / X56 | Espacio al final del folio / repetición sin motivo | Faltan pares / Corregir datos |
| X40 / X57 | Un error adicional / sustitución completa | Revisar / Evaluar con Romero |
| Y32, Y33, Y35 | Segunda ronda anterior, incluso otro día | Corregir datos |
| Y48, Y49 | Solape intercalado o tercera ronda anterior | Corregir datos |
| W02 / W03 | Último par, fin exacto / solape de un segundo | Evaluar con Romero / Corregir datos |
| W04 / W05 | C02 con Coevo primero, solape / igualdad | Corregir datos / Evaluar con Romero |
| W07 / W08 | Tercera ronda intercalada, solape / igualdad | Corregir datos / Evaluar con Romero |
| W27 | Incidente crítico y solape a la vez | Detener |
| W34 / W42 | Mismo folio tras normalizar / duplicado literal | Evaluar con Romero / Faltan pares |

W18 y W19 repiten respectivamente una referencia de par y una de jornada con U+200B. W35–38 usan sólo ese carácter como folio de par, evidencia diaria, evidencia de intento y justificación de la repetición. Los seis casos conservan la señal de evaluación. W17, con U+00A0 al final, sí deja el par incompleto. W43 bloquea la coincidencia literal de jornada.

Las pruebas W10 y W11 muestran redondeo al segundo. Con cuatro décimas adicionales el reloj calculado puede coincidir con una duración entera. El procedimiento pide resolución de un segundo. Se registra como límite de medición sin clasificarlo como defecto de orden.

Definir una clave de comparación por clase de evidencia. Reemplazar espacios no separables, quitar caracteres invisibles acordados, recortar y unificar espacios internos antes de exigir contenido y unicidad. Comparar las claves y conservar los folios originales para el cotejo humano. Exigir motivos con contenido, sin exigir que sean únicos.

W18, W19 y W34–38 deben impedir una recomendación favorable. W20 y W33 también deben impedir la revisión del acta. Conservar X03, X57, Y47 y W44 como controles positivos. Repetir los 109 casos publicados y los 44 adicionales en el programa de hoja de cálculo que utilizará Romero.

## Diez hallazgos adicionales

### A01 · P1 · Una firma puede quedar sin folio legible

Reproducido en el libro · E09, ET · B57, B59, B61, B63, B64 · R13–14 · RN47/50

**Responsable propuesto**  
Producto y QA

**Observación**  
En la base V7, W33 pone sólo U+200B en D16 y F11. W20 agrega ese carácter a la referencia de la otra firma. En ambos casos se obtienen «Revisar acta» y «Evaluar con Romero». W39 con texto vacío sí bloquea.

**Impacto**  
La revisión previa puede admitir una constancia ilegible o dos referencias visualmente idénticas. La señal no prueba que haya dos firmas ni que falte una en un expediente real.

**Corrección propuesta**  
Validar caracteres significativos y unicidad sobre claves normalizadas en ambas hojas. Conservar el dato original. Exigir las dos conformidades verificadas y vigentes.

**Criterio de cierre**  
W20 y W33 deben dejar C15 pendiente y evitar la señal favorable. W28, W39 y W41 siguen bloqueados. X03 y W44 conservan su resultado.

**Fuentes y reproducción**  
Control.md 9, 36–39 y 49. Candidata D15:D16, Actas F10:F11, Control C15/C24. W20, W28, W33, W39 y W41.

### A02 · P1 · Falta una salida para un borrador con permiso

Estado sin transición · E02, E03 · B12, B21–23, B29, B32 · R02, R05, R08 · RN08/10/38

**Responsable propuesto**  
Producto, API y datos

**Observación**  
Una oferta publicada tiene una sucesora en borrador con permiso de precisión para la entrada A. Aún falta superficie. Al corregir la entrada a B, RN38 exige otra revisión. El índice admite una sola abierta. El envío falla por mínimos y el rechazo sólo sale de En revisión.

**Impacto**  
El editor carece de un camino especificado para reemplazar el borrador sin completar datos faltantes o afectar la oferta. Descartar la oferta completa no resuelve este caso.

**Corrección propuesta**  
Definir cómo abandonar o sustituir sólo la revisión de trabajo. Registrar motivo, actor y versión. Conservar la revisión publicada, el historial y la unicidad de revisión abierta. Exigir nuevo aval para B.

**Criterio de cierre**  
Con publicación v1 y borrador v2 incompleto, sustituir v2 por v3 sin heredar permiso. La v1 sigue igual salvo orden de protección independiente. Dos sustituciones concurrentes dejan sólo una sucesora.

**Fuentes y reproducción**  
Resolucion.md 61–65. Transiciones.csv E02R y E03. Modelo-Coevo.dbml 142, 423 y 429–443. Contratos.md 211, 215–216. Modelo.md 128.

#### Qué impide reemplazar el borrador

La secuencia combina RN08 y RN38, el índice único de revisión abierta y las transiciones vigentes de E02R. La última caja señala la falta detectada en S4.

```mermaid
flowchart TB
  A["V1 publicada y borrador V2 con permiso para la entrada A"]
  A --> B["Cambia la entrada a B y falta la superficie"]
  B --> C["RN38 exige abrir V3 sin heredar el permiso"]
  B --> D["Enviar V2 exige los mínimos de RN08"]
  C --> E["El índice sólo admite una revisión abierta"]
  D --> F["El envío da 422 y V2 sigue en borrador"]
  E --> G["Falta definir cómo reemplazar V2 y conservar V1"]
  F --> G
  classDef alerta fill:#fff1da,stroke:#ae5c12,color:#633217
  class G alerta
```

[Fuente Mermaid](diagramas/Borrador.mmd) · [Diagrama SVG](diagramas/Borrador.svg)

### A03 · P1 · La protección urgente y el 422 se superponen

Precedencia ambigua · E02, E03, E04 · B29, B32, B33, B38 · R08–10 · RN10/15/25/38

**Responsable propuesto**  
Producto y API

**Observación**  
E02_13 dice «Con revisión en decisión devolver 422» sin nombrar la acción. Modelo.md lo limita al descarte. OP-P exige ocultar la exacta al revocar. Una publicación puede tener otra revisión enviada en ese momento.

**Impacto**  
Una implementación que aplique la condición a todas las acciones podría rechazar la protección o la baja. El riesgo surge de dos lecturas del contrato. No se observó exposición en producción.

**Corrección propuesta**  
Acotar el 422 al descarte del borrador enviado. Explicitar la prioridad de proteger_ubicacion sobre una decisión editorial pendiente y el estado de la sucesora. Mantener el corte de lectura ante duda.

**Criterio de cierre**  
Con v1 exacta y v2 enviada, revocar o proteger con ZEN fuera de servicio. Exigir corte inmediato, ficha y QR 404, ausencia en mapa, copia bloqueada y una sola barrera por intención. Conservar el 422 de AC9.

**Fuentes y reproducción**  
Contratos.md 147, 216 y 250. Modelo.md 128. Resolucion.md 65. Transiciones E02 y E02R. PR22, PR08 y AC9.

### A04 · P2 · La confirmación puede omitir datos de cotejo

Reproducido en OpenAPI · E02, E05, E08, ET · B11, B30, B32, B94 · R03, R08, R12 · RN42/48

**Responsable propuesto**  
API y datos

**Observación**  
ET_01 admite un Resultado confirmado de E02_13 con sólo estado y operación. OP-D pide cotejar recurso_id y versión. El formulario también espera el código. Los campos admiten nulos en comando.

**Impacto**  
Un cliente ajustado al contrato puede carecer de elementos para vincular la respuesta perdida al folio. Una fila pendiente sí puede carecer del resultado definitivo.

**Corrección propuesta**  
Para E02_13 confirmado exigir recurso_id, version_resultado y codigo. Distinguir el estado pendiente y documentar qué devuelve cada operación. Reforzar la invariancia en persistencia y el cotejo de identidad.

**Criterio de cierre**  
Z01 debe fallar y Z02 y Z04 deben pasar. Perder la respuesta, conciliar con la misma clave y comprobar una actividad, un folio y ninguna publicación. No exponer el motivo.

**Fuentes y reproducción**  
Resolucion.md 228–232. Contratos.md 240 y 271. openapi.json 7635, Resultado. Modelo-Coevo.dbml 324–341. OP-D.csv, Z01–05.

### A05 · P2 · El esquema admite una agencia suspendida completa

Reproducido en OpenAPI · E01, ET · B11, B14, B16, B33 · R03–04, R09 · RN05

**Responsable propuesto**  
API y QA

**Observación**  
EstadoPlataforma rechaza contacto, pero VistaAgencia también admite Agencia. Esa rama permite estado suspendida, nombre, contacto y zona horaria. Ningún perfil habilitado en E01_04 puede recibir esa combinación.

**Impacto**  
Un control automático basado en la unión de esquemas pasaría por alto un incumplimiento del contrato de lectura. No prueba que el servicio entregue estos datos.

**Corrección propuesta**  
Restringir la rama ampliada de E01_04 a estado activa sin alterar el tipo común de otros usos. Validar por perfil que P sólo reciba id, estado y version, incluso con la agencia activa.

**Criterio de cierre**  
Z08 debe fallar. Z06 y Z09 siguen válidos y Z07 inválido. Con dos agencias, probar P, R, O y S antes, durante y tras la suspensión, con las denegaciones y vistas previstas.

**Fuentes y reproducción**  
Resolucion.md 105–109. Contratos.md 195. openapi.json 5812, 7814 y 7839. AC4, PR03 y Z06–09.

### A06 · P2 · Faltan vínculos de baja y recuperación

Trazabilidad incompleta · E02, E03, E08, ET · B32, B94, B57 · R08, R12–13 · RN10/38/42/48

**Responsable propuesto**  
Coordinación, operación y QA

**Observación**  
H02 encarga integrar la baja OP-P en B32 y no lista esa tarea. H08 exige comprobar el folio OP-D en B94 y omite B94 y R12. El calendario sí menciona el descarte. La prueba PR46 y el criterio de B94 no exigen cotejar ese folio.

**Impacto**  
Filtrar por hallazgo o dar por completa la recuperación siguiendo sólo PR46 deja fuera una evidencia requerida por la arquitectura.

**Corrección propuesta**  
Incluir B32 en H02 y B94/R12 en H08. Vincular RN10 a la baja y RN42 a la conciliación. Explicitar el control de OP-D en B94, PR46 y su evidencia, y conservar PR08 y AC9.

**Criterio de cierre**  
Recuperar una copia anterior a una baja y un descarte. Reconstruir la baja y conciliar un único folio, comando y actividad. Si falta la prueba, mantener B94 y B57 sin aceptar.

**Fuentes y reproducción**  
Resolucion.md 59, 65 y 232. Arquitectura-R3.md 90. Cierre-H09 H02/H08. Calendario-14 R12. Backlog-14 B32/B94. Aceptacion-43 PR46.

### A07 · P2 · PR08 adelanta una comprobación de respuesta

Alcance temporal ambiguo · E03, E04 · B33, B89, B38 · R09–10 · RN10/23/38

**Responsable propuesto**  
QA y planificación

**Observación**  
La variante de PR08 dice «Volver a leer QR, mapa y respuesta» y exige «sin copia vigente». PR08 se integra en R09 y sólo cita lecturas públicas de E04. Preparar, recuperar y copiar respuestas llegan en R10.

**Impacto**  
Si copia significa imagen, PR08 es ejecutable en R09 pero el texto confunde dos resultados. Si significa respuesta comercial, no se puede probar por HTTP en ese sprint.

**Corrección propuesta**  
En R09 identificar la descarga depurada, la ficha, el QR y el mapa. Trasladar a PR10 o AC7 en R10 la lectura y copia de preparación por vencimiento y revocación explícitos de OP-P.

**Criterio de cierre**  
R09 se cierra sin E04_04–06. En R10 repetir cada causa de pérdida de permiso y comprobar GET 200 caducada sin material y copia 409. Integrar ambas evidencias en B57.

**Fuentes y reproducción**  
api/Pruebas-dominio.csv 16. Aceptacion-43 PR08, PR10 y AC7. Matriz-80 E04_01–06. Backlog-14 B33, B89 y B38.

### A08 · P2 · Falta decidir el reintento de preparación

Respuesta ambigua · E04, ET · B37, B38, B57 · R10, R13 · RN22/23/48

**Responsable propuesto**  
API y producto

**Observación**  
E04_04 confirma una preparación y se pierde el 201. Antes de repetir la misma clave se publica otro precio. El contrato exige conciliar el mismo efecto, devolver 409 por versión comercial vieja y nunca reproducir material caduco. PR10 sólo precisa el reintento de copia.

**Impacto**  
La regla general impide devolver el contenido viejo. Falta un resultado único para el POST repetido. El 201 comparte esquema con una lectura caducada, aunque el texto de creación exige texto y URL.

**Corrección propuesta**  
Definir la precedencia de la intención confirmada. Se recomienda 409 sin material al reintentar una preparación caducada, con ET_01 para recuperar el identificador original. Distinguir el esquema del alta exitosa.

**Criterio de cierre**  
Perder 201 y repetir antes y después de invalidar, con la misma clave y después con una nueva. Mantener una sola creación por intención. Exigir código documentado, ningún texto obsoleto y conciliación reproducible.

**Fuentes y reproducción**  
Contratos.md 84–85, 92 y 224–226. Resolucion.md 157–161. openapi.json 7398. Aceptacion-43 PR10, Z12–14.

### A09 · P3 · AC9 no explicita el origen de persona_id

Precondición omitida · E01, E02, ET · B17, B18, B32, B57 · R04, R08, R13 · RN05/42/48

**Responsable propuesto**  
QA funcional

**Observación**  
El expediente de OP-D requiere persona_id de E01_01. AC9 no cita esa operación, no lista E01 y no declara si el dato ya fue obtenido por una sesión de prueba.

**Impacto**  
La unión de módulos es exacta para las operaciones declaradas. Una regresión centrada en identidad podría pasar por alto el origen del dato para el descarte.

**Corrección propuesta**  
Declarar el contexto preexistente y cómo se verifica, o incorporar E01_01 a AC9 y regenerar la cobertura de API, módulos y filtros del libro. Evitar aceptar una identidad libre del cliente.

**Criterio de cierre**  
En dos agencias, cotejar la identidad de sesión y recuperar sólo la constancia propia. Si AC9 invoca E01_01, el filtro API de E01 tiene que devolver AC9.

**Fuentes y reproducción**  
Resolucion.md 228 y 254. Aceptacion-43 y Participacion-43 AC9. Matriz-80 E01_01. Control, hoja Pruebas E/Q/R.

### A10 · P3 · El total rural puede superar el formato de salida

Límite numérico reproducido · E02, E04, E06 · B20, B34, B90 · R05, R09–10 · RN19/30/32

**Responsable propuesto**  
Producto, API y datos

**Observación**  
Con un importe de 5.000.000.000.000.000,00 por ha y 20.000,0000 m², ambas entradas caben en sus tipos. El total exacto tiene 17 enteros y Ficha.total admite 16. El esquema acepta omitirlo. RN32 trata el subcentavo y la consulta, sin fijar este extremo.

**Impacto**  
Es una frontera sintética de representabilidad. No se asume que Romero comercialice un campo por ese valor. Dos implementaciones podrían omitir el total o rechazar la difusión de forma diferente.

**Corrección propuesta**  
Decidir un máximo de negocio para el total o ampliar sólo el decimal calculado de salida. Documentar el error de dominio cuando corresponda. Mantener la comparación exacta y evitar truncar.

**Criterio de cierre**  
Agregar a PR11 el último total representable y el primer exceso. Probar ficha, lista y filtros. Conservar el redondeo 150,015 a 150,02 y la omisión del subcentavo.

**Fuentes y reproducción**  
Reglas-50 RN32. Diccionario, revision.importe y ofrecida_m2. openapi.json 5653 y 7153. Aceptacion-43 PR11. Z15–18.

## Los nueve módulos y los servicios transversales

Las columnas cuentan tareas y reglas por área de origen, rutas habilitadas y casos por participación. Un caso puede involucrar varias áreas. E06 y E08 mantienen reglas aplicadas desde otras tareas. E09 conserva actividades manuales. La falta de rutas propias en esas áreas coincide con el alcance acotado.

| Área | Tareas | Reglas | Rutas | Casos | Campos | Transiciones | Observación |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E01 | 5 | 3 | 13 | 8 | 38 | 13 | La reactivación tiene actor y controles. Ajustar la vista ampliada y la identidad de AC9. A05 y A09. |
| E02 | 11 | 6 | 13 | 29 | 58 | 17 | La aprobación no desoculta. Resolver el reemplazo del borrador y las órdenes urgentes. A02 y A03. |
| E03 | 5 | 6 | 3 | 9 | 27 | 6 | El permiso es independiente de navegación y difusión. Completar baja y recuperación. A02, A03 y A06. |
| E04 | 12 | 8 | 6 | 16 | 10 | 5 | La versión comercial ya está definida. Delimitar PR08, el reintento de alta y el total. A07, A08 y A10. |
| E05 | 4 | 4 | 8 | 7 | 27 | 10 | PR05 oculta antes de liberar y PR06 separa las variantes. Revisar la respuesta de conciliación. A04. |
| E06 | 0 | 8 | 0 | 5 | 0 | 0 | Sin pedidos ni motor de coincidencias. RN02 rige la medición y RN32 el precio rural. N06 y A10. |
| E07 | 4 | 5 | 5 | 13 | 18 | 7 | El archivo mantiene su revisión de origen. Separar la descarga de foto de la copia de respuesta. A07. |
| E08 | 0 | 3 | 0 | 7 | 10 | 0 | La actividad persiste sin tablero de jornada. Exigir cotejo de comando, actividad y expediente. A04 y A06. |
| E09 | 3 | 3 | 0 | 5 | 0 | 0 | El retorno manual y la doble conformidad siguen siendo operativos. Revisar las evidencias. N06 y A01. |
| ET | 23 | 4 | 1 | 22 | 21 | 0 | La arquitectura se conserva. Precisar respuestas, trazabilidad y regresión. A04–06 y A08–09. |

Los 169 enlaces caso–operación incluyen los 161 de S3. Se agregaron ET_01 en AC4 y AC9, E02_13 y E02_06 en PR05, E05_01 en PR06 y E02_08, E02_06 y E02_10 en PR10. El filtro incluye PR40 en E05 y PR10 y PR21 en E07. AC1 comprueba exclusiones sin invocar una operación habilitada.

## Los 14 sprints

Las 1.514 h se componen de 966 h de desarrollo a USD 35, 329 h de QA a USD 20 y 219 h de producto a USD 25. Suman USD 45.865 de equipo y USD 743,99 de entorno. Se verificó la aritmética de S4. La absorción de las correcciones y la disponibilidad efectiva del equipo siguen sin demostrarse.

R14 reserva diez días hábiles de observación y una jornada posterior para B64, con 8 h de desarrollo, 4 h de QA y 6 h de producto. El costo está incluido. Si el corte ocupa el décimo día completo, la decisión se toma fuera de las semanas 27 y 28. Las 12 asignaciones de disponibilidad continúan pendientes.

| Sprint | Semanas | Tareas | Horas | USD con entorno | Revisión |
| --- | --- | --- | --- | --- | --- |
| R01 | 1–2 | B01, B02, B03, B04, B05, B08 | 112 | 3.390,00 | Revisar con producto qué acredita un folio único. D01 y D02 pendientes. |
| R02 | 3–4 | B06, B07, B09, B10, B12 | 101 | 3.132,23 | Ensayar el índice de edición única junto con la sustitución de borrador. A02. |
| R03 | 5–6 | B11, B13, B83, B84, B85 | 120 | 3.687,23 | Fijar los esquemas de Resultado y VistaAgencia. A04 y A05. |
| R04 | 7–8 | B14, B15, B16, B17, B18 | 117 | 3.617,23 | Probar los perfiles y determinar el origen de persona_id en OP-D. A05 y A09. |
| R05 | 9–10 | B20, B21, B22, B23, B24, B25 | 126 | 3.872,23 | Cubrir acceso corregido y límite del total rural. A02 y A10. |
| R06 | 11–12 | B75, B76, B77, B78, B87 | 114 | 3.522,23 | Mantener RN08 como única política activa y la cola transaccional. Sin hallazgo propio. |
| R07 | 13–14 | B86, B88, B26, B27 | 106 | 3.312,23 | Diferenciar archivo depurado y respuesta comercial. Conservar PR36. |
| R08 | 15–16 | B28, B29, B30, B31, B32 | 119 | 3.647,23 | Mantener B28 → B29 → B30 → B31 → B32. Añadir protección concurrente y OP-D. A02–04, A06 y A09. |
| R09 | 17–18 | B33, B34, B35, B36, B89 | 108 | 3.337,23 | Separar los controles públicos de PR08 de la preparación comercial. A03, A05, A07 y A10. |
| R10 | 19–20 | B90, B91, B37, B38 | 111 | 3.452,23 | Probar pérdida de 201, baja de permiso y total extremo. A07, A08 y A10. |
| R11 | 21–22 | B39, B81, B82, B48, B54, B60a | 110 | 3.387,23 | Ratificar D08 y preparar una copia previa a ambos eventos para PR46. A06. |
| R12 | 23–24 | B55, B92, B93, B94 | 111 | 3.422,23 | Exigir en B94 la conciliación del expediente y la revocación. A04 y A06. |
| R13 | 25–26 | B56, B60b, B57, B59, B61 | 116 | 3.552,23 | B57 repite los 43 casos. B59 y B61 requieren evidencia coherente. N06 y A01. |
| R14 | 27–28 | B63, B64 | 43 | 1.277,23 | B63 exige diez jornadas completas. B64 usa el día posterior al corte. N06 y A01. |

## Arquitectura y método

Se mantiene R3 con NGINX, frontend, API y trabajador separados en Docker, Clerk para identidad y permisos locales por agencia, PostgreSQL y PostGIS como fuente de verdad, objetos privados y ZEN para RN08. Redis queda opcional en B100 y B101. OP-P y OP-D aprovechan procedimientos restringidos. No se agregó ninguna ruta al contrato.

| Área | Tareas relacionadas | Pruebas relacionadas | Diseño de S4 | Condición a comprobar |
| --- | --- | --- | --- | --- |
| Entrada e identidad | B10, B11, B14, B15, B16, B17 | AC4, AC5, PR01, PR02, PR03, PR34 | NGINX, Docker, web y API separadas. Clerk acredita identidad. Autorización local por agencia, perfil y acción. | A05 y A09. Verificar suspensión y vínculo del autor sin mezclar agencias. |
| Primario y trabajos | B12, B84, B87 | PR34, PR37, PR38 | PostgreSQL y PostGIS privados. Cambios, comando, actividad y trabajo aplicable se confirman juntos. | A02 y A04. Probar unicidad al sustituir la revisión y resultado de la operación confirmada. |
| Política por agencia | B75, B76, B77, B78, B81, B82 | PR20, PR21, PR22, PR30, PR32 | RN08 local en API y trabajador con manifiesto. Las pruebas en sombra no deciden la publicación. | A03. La barrera urgente debe operar sin ZEN. Falta validar asignación por agencia, caída y reversión reales. |
| Fotos y objetos | B26, B27, B86, B88 | AC8, PR14, PR36, PR39 | Almacén privado, origen inmutable y control del intento de trabajo. OP-D prevé un expediente externo bajo custodia. | A06 y A07. Separar el objeto de foto de la respuesta y conciliar el expediente de descarte tras restauración. |
| Entrega comercial | B33, B34, B35, B36, B37, B38, B89, B90 | PR08, PR10, PR11, PR24, PR40, PR41, PR42, AC7 | Lecturas puntuales y espaciales contra el primario. El acceso se vuelve a validar y el contenido revocable no debe quedar en caché. | A03, A07, A08 y A10. Verificar QR, geometría, salida de preparación y cálculo decimal. |
| Saturación y medición | B85, B91, B92, B93 | PR35, PR43, PR44, PR45 | Límites de NGINX, capacidad por agencia y operación, métricas, trazas y alertas. | Faltan mediciones contra los objetivos que se acuerden. Una simulación local no prueba aislamiento de réplicas. |
| Recuperación y retorno | B48, B54, B55, B60a, B60b, B94 | PR46, AC3 | Conciliar datos, imágenes, permisos, revocaciones, trabajos y políticas. Probar el retorno manual por separado. | A06. D08 exige límites y resultados de pérdida, tiempo al retorno manual y recuperación integral. |
| Alternativas de infraestructura | B95, B98, B99, B100, B101 | — | B95 se reserva para producción. PgBouncer, CDN, coordinación de cuotas con Redis y caché condicionada quedan fuera de las 67 tareas. | Arquitectura-R3.md 7, 26 y 59. No inferir que Redis esté instalado, que sea obligatorio ni que pueda autorizar una lectura. |

La tabla relaciona los controles de Arquitectura-R3.md, líneas 31–37, con los casos pertinentes. La asociación es una lectura de auditoría. La matriz oficial sigue siendo la de S4.

| Área | Qué se verificó |
| --- | --- |
| Paquete y procedencia | Los 123 archivos de la carpeta coinciden byte a byte con el ZIP. Se cotejaron 122 entradas de inventario, el índice propio por separado, 18 fuentes anteriores y 415 enlaces internos en 23 Markdown. |
| Documento y diagramas | El PDF de 42 páginas contiene los 67 criterios S4, 50 reglas, 14 cierres de sprint, 11 supuestos de decisión y nueve correcciones. Se verificaron 22 fuentes Mermaid en Markdown, 22 SVG como XML y las 58 transiciones con sus tablas y diagramas de estado. |
| Alcance y planificación | Se cruzaron 44 historias, 15 criterios, 101 trabajos originales, 67 tareas, 202 dependencias y 285 pares regla–tarea. De éstos, 232 son obligatorios y 53 aportan contexto. Se comprobaron orden, requisitos, horas, importes y criterios en los módulos. |
| API y casos | La matriz comprende 38 operaciones incluidas, 11 acotadas, 28 postergadas y tres opcionales. Las 49 habilitadas coinciden con sus rutas, perfiles, respuestas y cobertura. Swagger Parser y Ajv verificaron 86 esquemas, 356 ejemplos y 75 casos originales. Se añadieron 18 pruebas Z. |
| Modelo de datos | Se analizó el DBML y se cotejaron tipos, nulabilidad y relaciones con el diccionario. De R3 se conservan 197 campos y 54 relaciones. El origen del archivo aporta uno de cada uno. permiso_precision aporta 11 y cuatro. El total es de 20 tablas, 209 campos y 59 relaciones. |
| ZEN y reglas | Se verificó el manifiesto. RN08 se ejecutó en dos instancias locales con 18 resultados del paquete y 16 evaluaciones combinatorias adicionales. La política revisa faltantes. Permisos, afectación de otra agencia, bajas, precios y transacciones dependen del backend. RN31 y RN33 permanecen inactivas. |
| Libro de control | Se importaron 18 hojas con Artifact Tool, se compararon 3.708 celdas con sus fuentes y 86 de participación. Se recalcularon las 109 simulaciones y 44 pruebas extra en memoria. Coinciden los siete indicadores publicados de cada simulación original. |
| Límite de la auditoría | No se ejecutaron servicios de R3, PostgreSQL, PostGIS, Clerk, recuperación, carga, concurrencia ni llamadas HTTP. Tampoco se usó Excel de escritorio. Un esquema que admite un ejemplo no prueba que el servicio lo genere. Permanecen pendientes 43 aceptaciones y 27 variantes de dominio vinculadas. |

## Orden de corrección y autorización

Las once decisiones siguen pendientes en la documentación. Son D01, D02, D03, D04, D05, D06, D07, D08, D10, D12 y D17, con 54 respuestas de trabajo. Un resultado sintético favorable no sustituye estas decisiones.

| Paso | Responsable propuesto | Condición de salida |
| --- | --- | --- |
| 1 · Evidencia | Producto y QA | Reparar N06 y A01. Conservar los folios históricos y cotejar las dos firmas. Repetir las 153 simulaciones con resultados esperados actualizados para los nueve casos señalados. |
| 2 · Ubicación | Producto, datos y API | Resolver A02 y A03 antes de aceptar el ciclo editorial. Probar borrador incompleto, cambio de acceso e interrupción de ZEN. Verificar además una revocación comunicada mientras la agencia está suspendida antes de reabrir. |
| 3 · Contratos | API y QA | Cerrar A04, A05 y A08. Agregar los casos al perfil contractual y ejecutar los escenarios con dos agencias, pérdida de respuesta y cambio de versión. |
| 4 · Integración | Operación y QA | Cerrar A06, A07 y A09. Hacer que el recorrido por tarea, prueba y módulo llegue a las mismas evidencias. Verificar A10 con valores de frontera y el ejemplo comercial de PR11. |
| 5 · Candidata | Coevo y Romero | B94 acredita recuperación y B60b el retorno manual. B57 repite la regresión. B59 requiere D08 y D12. Antes de B61 acordar D10 y obtener las dos conformidades D17 sobre la misma versión y lotes. |
| 6 · Piloto | Romero y titular | Después de B61, B63 mide doce pares, cuatro por tipo. B64 registra la decisión humana después del corte. D18 queda fuera de la autorización del piloto. |

## Cómo repetir la revisión

En una copia de ensayo partir de los 14 rangos base de control/Entradas-simulaciones.json. Aplicar cada conjunto de cambios de evidencia/Entradas-W01-W44.json por separado, recalcular y leer Control C7:C24. Restaurar la base entre casos. El archivo usa escapes Unicode para identificar los caracteres invisibles. Para Z01–Z18 validar cada entrada contra el esquema indicado de api/openapi.json y contrastar con el procedimiento funcional.

El cotejo del PDF cubre texto extraído y límites de página. Los SVG se validaron como documentos XML y las transiciones se contrastaron con las fuentes Mermaid. Las comparaciones de la hoja usaron un motor de cálculo local. Las pruebas de esquema se limitan a la estructura de los datos.

La base de comparación es el archivo Coevo-Piloto-R14-S4.zip con huella SHA-256 `d23c304dacc9d6d1e5c095d010ff7ab6b48a39255ffb9e0add4b6924bcaae2c1`. Las rutas y líneas citadas se leen desde Especificacion-MVP-R14-S4. Los identificadores de tarea, regla y caso remiten a las filas de trazabilidad. Los códigos W y Z pertenecen sólo a esta auditoría.

### Evidencia incluida

- [Arquitectura-R3.csv](evidencia/Arquitectura-R3.csv)
- [Backlog-67.csv](evidencia/Backlog-67.csv)
- [Contratos-18.csv](evidencia/Contratos-18.csv)
- [Contratos-Z01-Z18.json](evidencia/Contratos-Z01-Z18.json)
- [Enlaces.csv](evidencia/Enlaces.csv)
- [Entradas-W01-W44.json](evidencia/Entradas-W01-W44.json)
- [Inventario-123.csv](evidencia/Inventario-123.csv)
- [Libro-153.csv](evidencia/Libro-153.csv)
- [Modulos-10.csv](evidencia/Modulos-10.csv)
- [Operaciones-80.csv](evidencia/Operaciones-80.csv)
- [PDF-42.csv](evidencia/PDF-42.csv)
- [Pruebas-43.csv](evidencia/Pruebas-43.csv)
- [Reglas-50.csv](evidencia/Reglas-50.csv)
- [RN08.json](evidencia/RN08.json)
- [Sprints-14.csv](evidencia/Sprints-14.csv)
- [Versiones-18.csv](evidencia/Versiones-18.csv)
