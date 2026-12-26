# Auditoría R14-S5 · Coevo Inmobiliarias

Auditoría independiente de la especificación del piloto Romero. Se conservan los documentos de R14-S5 y la arquitectura R3. La revisión se limita al paquete entregado, sus antecedentes y las comprobaciones locales descritas.

**N06 queda parcial. De los diez hallazgos de S4, nueve tienen una respuesta de diseño suficiente para el criterio original y A01 queda parcial. Las pruebas originales pasan, pero otros caracteres invisibles permiten acreditar evidencia sin contenido visible. Hay nueve observaciones adicionales. Ninguna prueba local autoriza iniciar el piloto.**

Mantener B61 y B63 pendientes. Antes de firmar, corregir los folios y el cotejo de RN08, verificar el sistema integrado en B57 y conciliar las actas de la misma candidata. B64 requiere una decisión de Romero tras la medición.

Siguen pendientes las 11 decisiones, los 54 supuestos, los 43 casos de aceptación, las 39 variantes de dominio, los tres límites D08 y las 12 asignaciones de disponibilidad. La versión original abre con C15 Pendiente, cero pares y C24 Faltan pares.

[Informe PDF](Auditoria-R14-S5.pdf) · [Matriz de cierre](Cierre-11.csv) · [Nuevos hallazgos](Hallazgos-9.csv) · [Libro recalculado](evidencia/Libro-247.csv)

## Cómo se determinó el cierre

Usé los criterios de la auditoría S2 para N06, su evolución en S3 y S4 y Hallazgos-10.csv de la auditoría S4 para A01–A10. En S5 corresponden a S5-A01–S5-A10. Los criterios de producto A01–A15 son otra serie. Las observaciones F01–F09 se identifican por primera vez en esta revisión. Su origen puede ser anterior.

Parcial significa que se reprodujo la corrección de los ejemplos originales y queda un contraejemplo al requisito general. Diseño cubierto significa que se documentaron regla, efecto y criterio. Aceptación real sigue pendiente en los once puntos.

El dictamen combina trazabilidad, recálculo y lectura de los procesos. Un esquema puede admitir un objeto que una API bien implementada rechace. Los hallazgos de cobertura indican qué falta exigir o demostrar.

## Verificación de N06 y las firmas

S5 recuperó nueve bloqueos de S4. W18 y W34 quedan con diez pares. W35 queda con once. W19 y W36–38 dan Corregir datos. W20 y W33 dan Falta evidencia. X44, Y28 y W17 pasan de once a diez pares sin cambiar C24. En los otros 141 escenarios se mantienen C15, pares y C24.

RN02 exige referencias únicas y evidencia significativa. RN50 descarta una firma basada sólo en caracteres invisibles. Las fórmulas de S5 quitan U+200B, U+200C, U+200D, U+2060 y U+FEFF, entre otros tratamientos. Una marca de dirección U+200E aún aporta longitud y distingue dos cadenas. También probé el separador invisible U+2063 y el guion discrecional U+00AD.

| Caso | Datos | C15 | Pares | C24 | Control |
| --- | --- | --- | --- | --- | --- |
| U05 | D17 titular sólo U+200E | Revisar acta | 12 | Evaluar con Romero | Bloquear B61 |
| U44 | Acta15 seguida de U+200E frente a Acta15 | Revisar acta | 12 | Evaluar con Romero | Exigir dos firmas distinguibles |
| U12 | C02 igual a C01 salvo U+200E al final | Revisar acta | 12 | Evaluar con Romero | Excluir ambos pares |
| U13 | Primer día con sólo U+2063 como folio | Revisar acta | 12 | Evaluar con Romero | No acreditar la jornada |
| U14 | Primer intento con sólo U+00AD | Revisar acta | 12 | Evaluar con Romero | Invalidar el intento |
| U40 | W38 con U+200E en los dos motivos | Revisar acta | 12 | Evaluar con Romero | Revisar la repetición |
| U11 | D17 sólo U+200B | Pendiente | 12 | Falta evidencia | Control que sí bloquea |
| U43 | W38 con U+200B en ambos motivos | Revisar acta | 0 | Corregir datos | Control que sí bloquea |
| U45 | Dos firmas con la misma cadena literal | Pendiente | 12 | Falta evidencia | Control que sí bloquea |

```mermaid
flowchart TD
 A["Base X03 · evidencia sintética completa"] --> B["D17 con solo U+200B · U11"]
 A --> C["D17 con solo U+200E · U05"]
 A --> D["C02 igual a C01 salvo U+200E · U12"]
 B --> E["C15 Pendiente"]
 E --> F["C24 Falta evidencia"]
 C --> G["C15 Revisar acta · 12 pares"]
 D --> G
 G --> H["C24 Evaluar con Romero"]
 H --> I["Revisión humana pendiente"]
```

[Mermaid editable](diagramas/Control.mmd) · [Gráfico SVG](diagramas/Control.svg)

Para los folios, acordar con Romero un formato de identificador con caracteres visibles, conservar el original y comparar una clave canónica. Rechazar o enviar a revisión cualquier carácter de formato no admitido. Para motivos libres exigir contenido visible, conservando tildes y palabras legítimas. Repetir los controles positivos y negativos en el libro utilizado por el equipo.

W10, W11, U16 y U18 ilustran el redondeo al segundo ya indicado en la auditoría S4. Se mantiene como límite de medición. U33–36 y U38 comprueban diferencias que sí bloquean o detienen. El libro exige contraste externo de fechas, identidad y facultades. Una referencia visible no garantiza autenticidad.

## Dictamen por antecedente

| ID | Prioridad | Tema | Dictamen |
| --- | --- | --- | --- |
| N06 | P1 | Jornadas e intentos | Parcial |
| A01 | P1 | Dos firmas D17 | Parcial |
| A02 | P1 | Relevo del borrador | Diseño cubierto |
| A03 | P1 | Protección prioritaria | Diseño cubierto |
| A04 | P2 | Confirmación útil | Diseño cubierto |
| A05 | P2 | Agencia suspendida | Diseño cubierto |
| A06 | P2 | Baja y recuperación | Diseño cubierto |
| A07 | P2 | Orden de integración | Diseño cubierto |
| A08 | P2 | Reintento de preparación | Diseño cubierto |
| A09 | P3 | Origen del autor | Diseño cubierto |
| A10 | P3 | Total rural | Diseño cubierto |

### N06 · Jornadas e intentos · Parcial

**Criterio original**

Con sólo nueve días documentados y C16 en diez, impedir cierre favorable. Validar repetición y sustitución conservando el historial. Rechazar duplicados tras recortar espacios.

**Resultado**

X55 bloquea nueve fechas. X56 rechaza la repetición sin motivo. X57 conserva la sustitución. W18, W19 y W34–38 bloquean los casos de S4. U12–14 y U40 aún permiten evaluar con evidencia indistinguible o invisible.

**Para aceptar en producto**

Comprobar ambos métodos y las jornadas con evidencia visible. Repetir U12–14, U40–43 y verificar el historial.

Control.md 40–42, 58–60, 80–84. RN02. Libro-247.csv. · R13, R14 · B61, B63, B64 · RN01, RN02, RN03, RN47 · X11–X22, X44, X55–X57, Y32, Y33, Y35, Y45, Y47–Y50, W18/19/34–38

### A01 · Dos firmas D17 · Parcial

**Criterio original**

W20 y W33 deben dejar C15 pendiente y evitar la señal favorable. W28, W39 y W41 siguen bloqueados. X03 y W44 conservan su resultado.

**Resultado**

W20 y W33 dejan C15 pendiente. W28, W39 y W41 bloquean. X03 y W44 conservan la señal. U05 y U44 aún permiten evaluar sin segunda referencia distinguible.

**Para aceptar en producto**

Rechazar U02–10, U15 y U44. Cotejar las dos instancias firmantes, vigencia y lotes antes de B61.

Resolucion.md 49–60. RN50. Actas G e I, Candidata F, Control C15 y C24. · R13, R14 · B57, B59, B61, B63, B64 · RN47, RN50 · W20/28/33/39/41 y W44

### A02 · Relevo del borrador · Diseño cubierto

**Criterio original**

Con publicación v1 y borrador v2 incompleto, sustituir v2 por v3 sin heredar permiso. La v1 sigue igual salvo orden de protección independiente. Dos sustituciones concurrentes dejan sólo una sucesora.

**Resultado**

E02_12 reemplaza v2 sin RN08, conserva v1 y crea v3 sin punto ni permisos. E02R y AC6 cubren concurrencia y repetición. T-S5-19–21 distinguen motivos.

**Para aceptar en producto**

Probar transacción, reversión y una única sucesora. Ampliar con repetición tardía y motivo significativo en F04 y F07.

Resolucion.md 68–76. Modelo.md 197–205. AC6 y PR23. · R02, R05, R08 · B12, B21, B22, B23, B29, B32 · RN08, RN13, RN38, RN42 · AC6 y PR23

### A03 · Protección prioritaria · Diseño cubierto

**Criterio original**

Con v1 exacta y v2 enviada, revocar o proteger con ZEN fuera de servicio. Exigir corte inmediato, ficha y QR 404, ausencia en mapa, copia bloqueada y una sola barrera por intención. Conservar el 422 de AC9.

**Resultado**

RN15 y E02_13 priorizan el corte aun con reserva, sucesora o caída de ZEN. PR22, PR08 y PR10 separan efectos. AC9 conserva 422 para descartar en decisión.

**Para aceptar en producto**

Probar corte y reserva en el mismo cambio. Añadir baja en suspensión y aprobación de la sucesora exacta según F02 y F05.

Resolucion.md 105–117. Transiciones E02 y E02R. Pruebas-dominio.csv. · R08, R09, R10 · B29, B32, B33, B38 · RN10, RN15, RN25, RN38 · PR22, PR08, PR10 y AC9

### A04 · Confirmación útil · Diseño cubierto

**Criterio original**

Z01 debe fallar y Z02 y Z04 deben pasar. Perder la respuesta, conciliar con la misma clave y comprobar una actividad, un folio y ninguna publicación. No exponer el motivo.

**Resultado**

T-S5-01, 03 y K04 rechazan confirmaciones incompletas. T-S5-02 y 04 admiten la completa y la pendiente. ET_01 exige ID, versión y código en los tres comandos previstos.

**Para aceptar en producto**

Repetir pérdida de respuesta con un único efecto y sin motivo en la salida. Acotar el identificador de operación en F03.

Resolucion.md 126–135. Resultado. PR06, AC9 y PR46. · R03, R08, R12 · B11, B30, B32, B94 · RN42, RN48 · Z01–05, PR06, AC9 y PR46

### A05 · Agencia suspendida · Diseño cubierto

**Criterio original**

Z08 debe fallar. Z06 y Z09 siguen válidos y Z07 inválido. Con dos agencias, probar P, R, O y S antes, durante y tras la suspensión, con las denegaciones y vistas previstas.

**Resultado**

T-S5-08 rechaza la vista ampliada en suspensión. 06 y 09 pasan, 07 falla. RN05, AC4 y PR03 diferencian plataforma y miembros.

**Para aceptar en producto**

Verificar P, R, O y S en A y B antes, durante y tras la suspensión. El esquema por sí solo no prueba el actor.

Resolucion.md 144–153. E01_04, VistaAgencia y EstadoPlataforma. · R03, R04, R09 · B11, B14, B16, B33 · RN05 · Z06–09, AC4 y PR03

### A06 · Baja y recuperación · Diseño cubierto

**Criterio original**

Recuperar una copia anterior a una baja y un descarte. Reconstruir la baja y conciliar un único folio, comando y actividad. Si falta la prueba, mantener B94 y B57 sin aceptar.

**Resultado**

H02 incorpora B32. H08 incorpora B94. PR46 y la planilla de conciliación requieren baja OP-P, folio OP-D, comando y actividad únicos. B57 depende de B94.

**Para aceptar en producto**

Restaurar con evidencia completa, faltante y duplicada. Adjuntar también el tramo de caducidad indicado en F06.

Resolucion.md 162–170. Cierre-H09.csv. control/Conciliacion-PR46.csv. · R08, R12, R13 · B32, B94, B57 · RN10, RN38, RN42, RN48 · PR08, AC9 y PR46

### A07 · Orden de integración · Diseño cubierto

**Criterio original**

R09 se cierra sin E04_04–06. En R10 repetir cada causa de pérdida de permiso y comprobar GET 200 caducada sin material y copia 409. Integrar ambas evidencias en B57.

**Resultado**

PR08 en R09 no requiere E04_04–06. PR10 en R10 distingue revocación y expiración, lectura propia 200 sin material y copia 409. B57 reúne ambas.

**Para aceptar en producto**

Comparar los dos motivos de pérdida por separado. Adjuntar resultados de los dos sprints a la misma candidata.

Resolucion.md 181–187. B33, B89, B38 y B57. · R09, R10, R13 · B33, B89, B38, B57 · RN10, RN23, RN38 · PR08 en R09 y PR10 en R10

### A08 · Reintento de preparación · Diseño cubierto

**Criterio original**

Perder 201 y repetir antes y después de invalidar, con la misma clave y después con una nueva. Mantener una sola creación por intención. Exigir código documentado, ningún texto obsoleto y conciliación reproducible.

**Resultado**

E04_04 concilia el 201 original. Repite el ID sólo si sigue preparada y vigente. Si perdió vigencia da 409. Si la lectura es incierta da 503. Una nueva intención exige versión actual.

**Para aceptar en producto**

Probar también una clave nueva de alta tras invalidar, sin confundirla con repetir la copia. Verificar texto y enlace en F08.

Resolucion.md 200–204. PreparacionCreada. PR10, B37 y B38. · R10, R13 · B37, B38, B57 · RN22, RN23, RN48 · Z12–14 y PR10

### A09 · Origen del autor · Diseño cubierto

**Criterio original**

En dos agencias, cotejar la identidad de sesión y recuperar sólo la constancia propia. Si AC9 invoca E01_01, el filtro API de E01 tiene que devolver AC9.

**Resultado**

AC9 incluye E01_01 y contrasta agencia y persona de sesión. Participacion-43, Cobertura-80 y Pruebas R incorporan E01. El servidor identifica al autor.

**Para aceptar en producto**

Comprobar con dos agencias la recuperación del folio propio y el rechazo del ajeno.

Aceptacion-43.csv y Participacion-43.csv, AC9. B32. E01_01. · R04, R08, R13 · B17, B18, B32, B57 · RN05, RN42, RN48 · AC9 y Participacion-43

### A10 · Total rural · Diseño cubierto

**Criterio original**

Agregar a PR11 el último total representable y el primer exceso. Probar ficha, lista y filtros. Conservar el redondeo 150,015 a 150,02 y la omisión del subcentavo.

**Resultado**

RN32 define el máximo redondeado, el exceso, la previa sin ficha y el 422. Coinciden las seis cuentas publicadas. Verifiqué seis bordes adicionales en decimal exacto.

**Para aceptar en producto**

Probar catálogo, filtros y orden mostrar con datos heredados. El cálculo local no prueba el bloqueo de dominio. Ver F05.

Resolucion.md 252–258. Calculo-PR11.csv y PR11. B20, B29, B34 y B90. · R05, R08, R09, R10 · B20, B29, B34, B90 · RN19, RN30, RN32 · Z15–18 y PR11

## Nueve hallazgos adicionales

P1 impide confiar en un control de salida. P2 requiere resolución antes de aceptar el flujo afectado. P3 corrige una referencia documental. Las prioridades de auditoría son recomendaciones, independientes de la prioridad presupuestada para cada tarea.

| ID | Prioridad | Hallazgo | Responsable propuesto |
| --- | --- | --- | --- |
| F01 | P1 | El control de RN08 admite códigos que ZEN rechaza | QA y responsable de políticas |
| F02 | P2 | Una baja durante la suspensión carece de salida operativa | Operación y producto |
| F03 | P2 | La identidad del comando no está cerrada | API y datos |
| F04 | P2 | El reintento tardío del relevo queda ambiguo | API y datos |
| F05 | P2 | Dos rechazos 422 quedan sin prueba dirigida | QA funcional y API |
| F06 | P2 | La restauración no exige repetir toda la consulta | Operación y QA |
| F07 | P2 | Un motivo puede carecer de texto legible | API y producto |
| F08 | P2 | El texto revisado y el habilitado tienen límites distintos | Producto y API |
| F09 | P3 | La tabla de procedencia dirige a la versión anterior | Coordinación documental |

### F01 · P1 · El control de RN08 admite códigos que ZEN rechaza

Diferencia reproducida · QA y responsable de políticas · RN08, RN47 y RN50 · B76, B57, B59 y B61 · R06 y R13

En la base X03 escribí conforme en J7 y, por separado, OFRECIDA_M2 en J8, dejando L en Conforme. Ambos ensayos conservan C15 Revisar acta y C24 Evaluar con Romero. El esquema rechaza esas dos grafías. Al declarar Diferencia en L, U34 sí detiene.

**Impacto**

El cotejo de lo transcripto no detecta por sí solo una salida inválida. No se observó al motor emitirla. La evidencia de B57 puede parecer conforme pese a un error de transcripción.

**Ajuste recomendado**

Comparar los códigos de manera literal, incluida la caja, y exigir evidencia del JSON validado. Definir aparte si las versiones y los lotes son sensibles a mayúsculas. U20, U21 y U37 muestran que hoy se consideran iguales.

**Prueba de cierre**

Conservar X03. En U22 y U32 exigir que no se alcance Revisar acta. Una diferencia real debe detener. Repetir en los dos lotes y contrastar con la salida original.

**Fuentes y ensayos**

Control.md 9 y 38. zen/Salida.json. RN08 J7:J8, L, M y O. U22, U32–36 y K40–43.

### F02 · P2 · Una baja durante la suspensión carece de salida operativa

Flujo incompleto · Operación y producto · RN05, RN10 y RN38 · B16, B32 y B33 · R04, R08 y R09

Si se comunica una baja con la agencia suspendida, S5 conserva el bloqueo y ordena escalar. Sólo R tramita OP-P. La suspensión bloquea su actividad comercial. P puede reactivar tras verificar permisos, pero no modificar la cartera. Falta describir cómo se instrumenta y acredita el corte antes de reabrir.

**Impacto**

El comportamiento conservador es mantener la suspensión. La duda afecta la recuperación del servicio. No se demostró que se exponga la ubicación.

**Ajuste recomendado**

Definir quién registra el aviso y quién verifica la regularización. Especificar una vía controlada que mantenga la oferta aislada hasta completar OP-P, sin dar acceso comercial a P. Si no es viable, dejar documentado el bloqueo y su responsable.

**Prueba de cierre**

Publicar exacta en A, suspender, comunicar la baja e intentar reactivar. Mantener el corte ante duda. Mostrar la transición autorizada y acreditar que B sigue operativa y A no reexpone la ficha.

**Fuentes y ensayos**

Arquitectura-R3.md 73–77. Resolucion.md 111. datos/Modelo.md 163–169. AC4, PR03 y E01A.

### F03 · P2 · La identidad del comando no está cerrada

Contrato y persistencia · API y datos · RN42 y RN48 · B11, B22, B32 y B94 · R03, R05, R08 y R12

Resultado declara el operationId original, pero usa Clave libre. K04 rechaza E02_13 confirmado sin ID, versión ni código. K05 admite la misma cadena con un espacio final. K09 admite un espacio solo. OP-P crea un comando interno sin ruta pública y no se precisa su identificador ni su canal de conciliación.

**Impacto**

Un emisor mal formado puede producir una respuesta que pase el esquema sin permitir el cotejo de RN48. Los tres nombres exactos sí tienen la protección de A04.

**Ajuste recomendado**

Definir el catálogo canónico de operaciones conciliables. Precisar si OP-P se concilia internamente o en ET_01 y cómo se nombra su intención. Rechazar espacios y códigos ajenos a ese catálogo.

**Prueba de cierre**

Exigir rechazo para K05 y K09. Ensayar OP-P alta y baja con respuesta perdida, misma clave e intención y otra intención con la misma clave. Verificar autor, versión y un único efecto.

**Fuentes y ensayos**

api/openapi.json, Resultado y Clave. Diccionario.csv, comando.operacion y firma. Modelo.md 163–169, 211–213. K04–11.

### F04 · P2 · El reintento tardío del relevo queda ambiguo

Contrato condicional · API y datos · RN13, RN42 y RN48 · B12, B21 y B29 · R02, R05 y R08

El relevo promete recuperar el mismo resultado. La sucesora se reconstruye por oferta y número consecutivo. Falta precisar si, cuando ya existe v4, se devuelve la Oferta original o la actual y cómo se identifica entonces v3. El esquema compartido admite omitir revision_trabajo_id o igualarlo al ID público.

**Impacto**

La cronología permite hallar v3, pero un cliente podría abrir un borrador equivocado o interpretar una versión histórica como editable. La forma general de Oferta es válida para otras acciones.

**Ajuste recomendado**

Precisar los campos estables de la repetición y separar el resultado del relevo de la lectura actual. Agregar un ejemplo de respuesta y una aserción específica para reemplazar_borrador.

**Prueba de cierre**

Reemplazar v2 por v3, perder el 200, avanzar a v4 y repetir la clave original. Exigir identificación inequívoca de v3, sin nuevo efecto. Verificar que la lectura vigente sigue en v4.

**Fuentes y ensayos**

Resolucion.md 70–74. Modelo.md 197–205. E02_12, Oferta, AC6 y K01–03.

### F05 · P2 · Dos rechazos 422 quedan sin prueba dirigida

Cobertura de aceptación · QA funcional y API · RN15, RN32 y RN38 · B29, B32, B33 y B34 · R08 y R09

PR22 protege y deja la sucesora enviada. PR08 y AC7 prueban mostrar la anterior. No se exige intentar aprobar esa sucesora exacta con el motor recuperado y la barrera vigente. PR11 cubre envío y aprobación por exceso de total, pero su lista de operaciones no incluye E02_13 para mostrar.

**Impacto**

La regresión puede quedar completa sin probar esos dos rechazos. El 422 de AC9 al descartar una oferta en Borrador comprueba una condición distinta.

**Ajuste recomendado**

Agregar dos variantes y sus vínculos a la matriz de cobertura. Aislar cada causa con permiso, versión y precio o precisión válidos en todo lo demás.

**Prueba de cierre**

Con barrera y ZEN sano, aprobar la exacta enviada debe dar 422 sin alterar reserva ni barrera. Con oferta oculta heredada y total fuera de rango, mostrar debe dar 422, sin mapa ni ficha.

**Fuentes y ensayos**

Resolucion.md 109 y 256. Aceptacion-43.csv, PR22, PR08, AC7 y PR11. Pruebas-dominio.csv. E02_12 y E02_13.

### F06 · P2 · La restauración no exige repetir toda la consulta

Trazabilidad de recuperación · Operación y QA · RN23, RN47 y RN48 · B38, B94 y B57 · R10, R12 y R13

AC7 en R10 manda repetir tras restaurar en PR46. La resolución exige que sobreviva la caducidad. PR46 en R12 enumera cinco operaciones y omite E04_05 y E04_06. Sus cuatro controles de conciliación tampoco piden constancia explícita de lectura y copia.

**Impacto**

Restaurar la barrera y el folio no demuestra por sí solo que una preparación habilitada antes de la copia siga inaccesible. El vínculo existe en AC7 y queda débil en el cierre de B94.

**Ajuste recomendado**

Vincular el tramo posterior de AC7 a PR46 con responsable y evidencia propia. Incorporar ambas operaciones si se usan o referenciar expresamente la prueba equivalente en el acta de B94.

**Prueba de cierre**

Restaurar desde antes de la baja. Tras conciliar, verificar GET 200 caducada sin material y copia 409 con clave anterior y nueva. No aceptar B94 ni B57 cuando falte esa prueba.

**Fuentes y ensayos**

Resolucion.md 164. AC7 y PR46 en Aceptacion-43.csv. control/Conciliacion-PR46.csv. B94 y Cobertura-80.csv.

### F07 · P2 · Un motivo puede carecer de texto legible

Cobertura del contrato · API y producto · RN13, RN15 y RN42 · B11, B29 y B32 · R03 y R08

Los cuerpos de retirar y reemplazar_borrador pasan la validación con sólo U+200C, U+200D, U+2060 o U+200E como motivo. El patrón sí rechaza U+200B y U+00A0. Los tres primeros caracteres se eliminan al comparar evidencias del libro.

**Impacto**

Una cadena formalmente válida puede ser inútil para justificar la decisión. El contrato prevé un control adicional de dominio. Su implementación no fue verificada.

**Ajuste recomendado**

Definir contenido significativo para motivos, sin borrar puntuación o caracteres necesarios dentro de palabras. Alinear la validación del esquema, el backend y los ejemplos negativos.

**Prueba de cierre**

Con R autorizado y versión vigente, repetir K14–21 en ambos comandos. Exigir 400 sin transición ni actividad de negocio para motivos sin contenido. Conservar los controles positivos K24–25.

**Fuentes y ensayos**

Contratos.md 35, 216–217. Resolucion.md 70–74. Texto, CambioVisibilidad y DecidirRevision. K12–25.

### F08 · P2 · El texto revisado y el habilitado tienen límites distintos

Contrato y medición · Producto y API · RN01 y RN22–24 · B37 y B38 · R10

Preparación y lectura limitan texto a 2.000 caracteres. Habilitación acepta 3.000. K32 rechaza 2.001 al preparar y K33 los admite al habilitar. K28–29 admiten sólo espacios. Se precisa la equivalencia entre URL y enlace, pero no la transformación admisible del texto.

**Impacto**

El vendedor podría terminar el cronometraje con una salida que no pudo revisar en esa forma. La diferencia de esquemas no demuestra que el servicio efectivamente la produzca.

**Ajuste recomendado**

Definir si la copia conserva literalmente el texto revisado. Alinear los máximos o especificar y validar la transformación. Incluir contenido significativo y correspondencia con precio, zona y referencia.

**Prueba de cierre**

Comparar los tres pasos con 2.000 y 2.001 caracteres, texto vacío y blancos. Una respuesta incorrecta no termina el reloj. En PR10 distinguir la nueva clave para crear de la nueva clave para copiar.

**Fuentes y ensayos**

modulos/E04.md, Qué se mide. Preparacion, PreparacionCreada y Habilitacion. PR10 y K26–35.

### F09 · P3 · La tabla de procedencia dirige a la versión anterior

Referencia desactualizada · Coordinación documental · Documentación transversal · control de versión antes de B57

Las 27 huellas coinciden. En la columna de uso, ocho entradas limitan la referencia a lo incorporado en S4, cinco piden usar la proyección S4 y cinco llaman vigente a R14-S4. El índice ordena implementar el contrato S5.

**Impacto**

Al seguir el inventario de fuentes se puede elegir una regla anterior. La integridad de los archivos no resuelve la contradicción de vigencia.

**Ajuste recomendado**

Conservar los nombres y huellas históricos. Actualizar la indicación de uso o rotularla como instrucción histórica sustituida y remitir a la precedencia de LEEME.

**Prueba de cierre**

Buscar indicaciones operativas a S4 en la columna de uso. Deben quedar sólo referencias históricas. Volver a verificar inventario y ZIP tras editar la próxima versión.

**Fuentes y ensayos**

LEEME.md 59. control/Procedencia.csv filas 2–19. evidencia/Versiones-27.csv.

## Cobertura y arquitectura

| Objeto | Verificación | Lectura |
| --- | --- | --- |
| Distribución | 132 archivos idénticos al ZIP. Inventario de 131 entradas más el índice. Coinciden las huellas de 27 antecedentes. | F09 cuestiona vigencia. |
| Lectura | 23 Markdown, 434 enlaces internos resueltos, 24 fuentes Mermaid con su SVG y 42 páginas con marcadores. | Ninguna palabra fuera de página. |
| Tablas | 49 CSV uniformes, 9 JSON legibles y 114 cambios declarados comparados con los campos de S4 y S5. | B56 y B60b sólo cambian la referencia a Agenda de S5 en su criterio. |
| Backlog | 101 destinos de R3, 44 historias, 67 tareas, 202 dependencias en orden. Las 14 salidas coinciden con Plan y Backlog. | Sin ciclos en las dependencias declaradas. |
| Reglas | 50 reglas, 297 pares con tareas, 245 obligatorios y 52 de contexto. Los textos coinciden con las áreas indicadas. | Una relación no demuestra cobertura de toda variante. |
| API | 80 operaciones evaluadas. 38 incluidas y 11 acotadas en OpenAPI. 28 postergadas y 3 opcionales fuera del perfil. | 49 con rol, ruta, códigos y prueba asociados. |
| Pruebas | 43 de 61 casos en aceptación. 176 vínculos con operaciones frente a 169 en S4. Se conservan los anteriores. | Las 39 variantes de dominio siguen pendientes. |
| Modelo | DBML y diccionario coinciden en 20 tablas, 209 campos y 59 relaciones. 59 transiciones de estado cotejadas. | Faltan migración y pruebas en el primario. |
| Libro | 18 hojas, 3.808 celdas cotejadas más 86 de participación. 153 simulaciones reproducidas y 94 contrastes adicionales. | Se usó una copia en memoria. |
| Esquemas | 87 esquemas, 356 ejemplos y 115 casos publicados con el resultado esperado. Añadí 39 contrastes de API y 4 de salida ZEN. | K01–43 documentan alcances y diferencias. |
| ZEN | 18 casos en dos instancias locales, 16 combinaciones extra, una evaluación adicional y cuatro entradas inválidas rechazadas por esquema. | Sin aprobación D12 ni despliegue. |

R3 conserva NGINX, frontend Next.js y API separada, Clerk con autorización local, PostgreSQL y PostGIS como autoridad, trabajador y RN08 embebida. Redis queda opcional en B100 y B101. B94 trata recuperación de una instalación. El paquete no acredita continuidad distribuida ni compromisos de servicio.

| Área | Tareas | Reglas | API | Casos | Comprobación propuesta |
| --- | --- | --- | --- | --- | --- |
| E01 | 5 | 3 | 13 | 9 | Bloquear el alta comercial durante la suspensión y definir el tratamiento de la baja comunicada. |
| E02 | 11 | 6 | 13 | 29 | Probar v2, v3 y v4 con la misma intención y los rechazos de aprobación bajo barrera. |
| E03 | 5 | 6 | 3 | 9 | Proteger la entrada respaldada y conciliar el identificador interno de OP-P. |
| E04 | 12 | 8 | 6 | 16 | Revisar máximos, texto efectivo y caducidad después de recuperar. |
| E05 | 4 | 4 | 8 | 8 | Conservar la reserva al proteger. Validar el identificador y versión devueltos en PR06. |
| E06 | 0 | 8 | 0 | 5 | Filtrar con el total exacto. El catálogo se prueba en E04. Sin ruta E06 en el perfil. |
| E07 | 4 | 5 | 5 | 13 | No copiar asociaciones de v2. Verificar origen y la denegación de la descarga tras una baja. |
| E08 | 0 | 3 | 0 | 7 | Verificar una actividad por intención y ninguna publicación ficticia en el descarte. |
| E09 | 3 | 3 | 0 | 5 | AC3 prueba el retorno manual. La integración automática con portales sigue fuera del alcance. |
| ET | 23 | 4 | 1 | 23 | Reconciliar B94 antes de B57. Revisar evidencia, lotes y actas antes de firmar. |

Las tareas y reglas se cuentan por titular. Los casos se cuentan por participación y pueden figurar en varias áreas. E06 y E08 aportan reglas y controles ejecutados en tareas de otras áreas. ET agrupa trabajo transversal. Un cero en rutas propias no implica que falte el flujo.

Un total exacto de 150,015 se muestra como 150,02. Con max_total de 150,01 queda fuera y con 150,02 entra. El ejemplo adicional de 10.000,0001 m² a 9.999.999.900.000.000,99 por ha redondea al máximo admitido. Su valor exacto todavía supera ese filtro. Ver Calculo-12.csv para reproducirlo sin pérdida de precisión.

## Revisión de los 14 sprints

Las 1.514 h se descomponen en 966 h de desarrollo a USD 35, 329 de QA a USD 20 y 219 de producto a USD 25. Total de equipo USD 45.865. Los 13 períodos de USD 57,23 aportan USD 743,99 de entorno. El importe objetivo de USD 46.608,99 cuadra con calendario, tareas y libro.

| Sprint | Objetivo | Horas | USD | Control sugerido |
| --- | --- | --- | --- | --- |
| R01 | Cartera, precio y acceso | 112 | 3.390,00 | Ratificar cartera, precios y respaldo de precisión. |
| R02 | Cerrar críticos y preparar base | 101 | 3.132,23 | Validar migración y reversión del relevo, incluido v2 y v3. |
| R03 | API, roles, CI/CD y trazas | 120 | 3.687,23 | Cerrar el catálogo de comandos y los motivos válidos. |
| R04 | Clerk, aislamiento y alta | 117 | 3.617,23 | Determinar cómo tratar una baja en suspensión. |
| R05 | Precio, edición, mapa y lotes | 126 | 3.872,23 | Probar el cambio de acceso sin heredar permisos. |
| R06 | ZEN y cola transaccional | 114 | 3.522,23 | Confrontar el vocabulario de RN08 con el libro. |
| R07 | Objetos y fotos privadas | 106 | 3.312,23 | Conservar origen y derechos al reasociar fotos. |
| R08 | Revisión y disponibilidad | 119 | 3.647,23 | Probar la repetición tardía y el 422 con barrera. |
| R09 | Catálogo y QR por referencia | 108 | 3.337,23 | Verificar mapa, QR y mostrar con exceso previo. |
| R10 | PostGIS, cupos y respuesta | 111 | 3.452,23 | Alinear la preparación y el contenido habilitado. |
| R11 | Prueba comercial y restauración | 110 | 3.387,23 | Acordar los tres límites D08 antes de restaurar. |
| R12 | Fallas, alertas y recuperación | 111 | 3.422,23 | Exigir la repetición de AC7 en PR46 y documentarla. |
| R13 | Transición, regresión y permiso | 116 | 3.552,23 | Repetir B57 y revisar lotes y firmas antes de B61. |
| R14 | Prueba con Romero | 43 | 1.277,23 | Controlar jornadas e intentos antes de decidir en B64. |

El cálculo respeta los topes por sprint de 80, 28 y 20 h por rol. No prueba la disponibilidad diaria ni que los ajustes entren en la estimación vigente. R14 requiere diez jornadas completas para B63. B64 ocupa una jornada posterior de 8, 4 y 6 h, ya presupuestada en USD 510. El cierre puede exceder la semana 28.

## Orden recomendado

| Paso | Responsable | Referencias | Criterio |
| --- | --- | --- | --- |
| 1 · Evidencia | Producto y QA | N06, A01 y F01 | Definir folios y códigos. Repetir los 247 escenarios con resultados actualizados y verificar el libro en la aplicación que se usará. |
| 2 · Contratos | API, datos y operación | F02, F03, F04, F07 y F08 | Acordar suspensión, identidad de comando, respuesta tras relevo y contenido de copia. Incorporar ejemplos a la validación de contratos. |
| 3 · Integración | QA y operación | F05 y F06 | Ejecutar rechazos 422 y recuperación. Conservar evidencia por agencia y candidata antes de aceptar B94 y B57. |
| 4 · Vigencia | Coordinación | F09 y B57 | Corregir la referencia operativa, regenerar vistas e inventario. Conservar las versiones previas como evidencia. |
| 5 · Arranque | Romero y titular | B59, B61 y B63 | Acreditar D08 y D12, acordar D10 y obtener las dos conformidades D17 vigentes. Sólo después iniciar las diez jornadas. |

## Reproducción y límites

Las validaciones locales cubren reglas, ejemplos y fórmulas. No se inició una API ni se ejecutaron migraciones, transacciones concurrentes, permisos reales, recuperación integral, ensayos con teléfonos o una prueba con Romero. Los resultados del libro corresponden al motor de recálculo identificado en el método.

1. Identificar Coevo-Piloto-R14-S5.zip por la huella SHA-256 incluida abajo. Contrastar cada entrada con Inventario-132.csv. Las rutas de evidencia del informe son relativas a la carpeta de la auditoría. Las citas de requisitos son relativas a la carpeta de especificación S5.

2. Importar Control-R14-S5.xlsx en memoria con @oai/artifact-tool. X01 es el libro original. Para X02 cargar los primeros once rangos de base en control/Entradas-simulaciones.json y para X03 los catorce. Cada caso posterior parte de X03. Restaurar la base tras cada prueba.

3. Aplicar los cambios de cada escenario X, Y o W. Comparar horas, total, capacidad, C15, pares, errores adicionales y C24. Aplicar luego cada caso V y U de evidencia/Entradas-94.json, que registra hoja, celda y valor. Los escapes Unicode representan caracteres, no sus nombres escritos. Leer Control C7:C24.

4. Para U05 cargar una única marca U+200E tanto en Actas F11 como en Candidata D16. Comparar con U11 usando U+200B. Para U12 tomar la referencia de C01, añadir U+200E al final y ponerla en Casos S8. Comparar U40 y U43 sobre la misma ronda repetida.

5. Resolver OpenAPI con Swagger Parser y comprobar los ejemplos con Ajv 2020 y formatos. Contrastar cada entrada de Casos-contrato.json con valido. Usar los objetos de Contratos-K01-K43.json contra su esquema indicado. Las últimas cuatro entradas usan zen/Salida.json.

6. Comparar el DBML analizado con @dbml/core contra Diccionario y Relaciones. Evaluar RN08 con @gorules/zen-engine en dos instancias locales y validar entrada y salida. Los ensayos adicionales y observados están en evidencia/RN08.json.

7. Recalcular por ha multiplicando por m² y dividiendo por 10.000 en decimal. Para la salida omitir un total positivo inferior a un centavo, redondear el resto con mitad hacia arriba y controlar el máximo. Para el filtro conservar el valor exacto.

**SHA-256 del ZIP auditado**

`5f66368bbae4fbcd577fd9e846a052cd5059335266b08ae332402d8965d763fe`

## Índice de evidencia

- [Backlog-67.csv](evidencia/Backlog-67.csv)
- [Calculo-12.csv](evidencia/Calculo-12.csv)
- [Cambios-114.csv](evidencia/Cambios-114.csv)
- [Contratos-43.csv](evidencia/Contratos-43.csv)
- [Contratos-K01-K43.json](evidencia/Contratos-K01-K43.json)
- [Dependencias-202.csv](evidencia/Dependencias-202.csv)
- [Enlaces.csv](evidencia/Enlaces.csv)
- [Entradas-94.json](evidencia/Entradas-94.json)
- [Inventario-132.csv](evidencia/Inventario-132.csv)
- [Libro-247.csv](evidencia/Libro-247.csv)
- [Modulos-10.csv](evidencia/Modulos-10.csv)
- [Operaciones-80.csv](evidencia/Operaciones-80.csv)
- [PDF-42.csv](evidencia/PDF-42.csv)
- [Perfil-115.csv](evidencia/Perfil-115.csv)
- [Pruebas-43.csv](evidencia/Pruebas-43.csv)
- [Reglas-50.csv](evidencia/Reglas-50.csv)
- [Residuales-9.csv](evidencia/Residuales-9.csv)
- [RN08.json](evidencia/RN08.json)
- [Sprints-14.csv](evidencia/Sprints-14.csv)
- [Versiones-27.csv](evidencia/Versiones-27.csv)
