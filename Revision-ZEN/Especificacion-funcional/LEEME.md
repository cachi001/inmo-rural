# Coevo Inmobiliarias | Especificación funcional del MVP

Revisión 2 con ZEN Engine para validar con Romero. 25 de diciembre de 2026. Base documental del proyecto [21a9866](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/tree/21a98662b221df6af09b8ad8e6c09e063a42d730). No se aplicaron cambios de software, datos o infraestructura.

[Informe de lectura](../Coevo-ZEN-R2.pdf) · [API](api/Contratos.md) · [OpenAPI](api/openapi.json) · [Modelo de datos](datos/Modelo.md) · [DBML](datos/Modelo-Coevo.dbml) · [Diccionario](datos/Diccionario.csv) · [Trazabilidad de los 82 trabajos](Trazabilidad.csv)

## Cambio de alcance en R2

El [contrato de políticas](../ZEN/Politicas.md) define RN08, RN31 y RN33 y sus fallos. La [matriz de reglas](../ZEN/Matriz-reglas.md) distingue 3 reglas compartidas y 47 fuera de ZEN. La lógica de negocio de E02 y E06 se apoya en una biblioteca interna. Los nueve módulos conservan su identidad. Una evaluación no introduce una transición de estado nueva. Los diagramas de estados siguen vigentes.

El esquema añade dos campos JSONB internos, sin modificar permisos ni incorporar rutas. Las 44 historias se conservan en [Historias](Historias.csv) y los antecedentes en [Reglas](Reglas.csv). D04, D06 y D12 son prerrequisitos de validación, no acuerdos ya obtenidos.

## Orden sugerido para revisión

| Documento | Tema | Casos | Operaciones | Tablas propias | Decisiones |
| --- | --- | --- | --- | --- | --- |
| [E01](modulos/E01.md) | Agencias, usuarios y permisos | 4 | 13 | 4 | D02, D03 |
| [E02](modulos/E02.md) | Inventario y publicación | 4 | 14 | 5 | D01, D04, D05, D12 |
| [E05](modulos/E05.md) | Disponibilidad y operaciones | 4 | 8 | 3 | D01, D05 |
| [E03](modulos/E03.md) | Ubicación y lotes | 3 | 3 | 1 | D04 |
| [E04](modulos/E04.md) | Catálogo y respuesta comercial | 3 | 6 | 1 | D04, D05 |
| [E06](modulos/E06.md) | Interesados y seguimiento | 3 | 12 | 3 | D06, D12 |
| [E07](modulos/E07.md) | Contenido y archivos | 3 | 8 | 3 | D04, D09 |
| [E08](modulos/E08.md) | Panel de control | 3 | 4 | 1 | D05, D06 |
| [E09](modulos/E09.md) | Operación asistida y portales | 4 | 11 | 5 | D06, D07, D08 |
| [ET](modulos/ET.md) | Transversales | — | 1 | 2 | D02, D08, D10, D11, D12 |

**Propuesta y evidencia.** Los procesos P, historias HU, reglas RN y trabajos B conservan los identificadores del material de Coevo. El diseño de tablas, roles, estados faltantes, límites de API y decisiones transaccionales es una propuesta para validar. El sistema relevado en 21a9866 utiliza Supabase y no implementa necesariamente estos contratos.

**Unidad de trabajo.** Una agencia administra inmuebles. Cada inmueble puede tener muchas ofertas sucesivas. La operación y referencia de cada oferta son estables. Una oferta agrupa revisiones y admite un solo cierre. Las imágenes y la geografía pertenecen a la revisión preparada.

**Dos ejes independientes.** Publicar decide qué puede ver el visitante. La disponibilidad decide qué puede ofrecer el vendedor. Una reserva o un cierre nunca levantan una ocultación. En ausencia de estado comprobable se detiene la difusión y se muestra indisponibilidad.

**Prioridad de control.** Agencia suspendida, ocultación y retiro se evalúan antes que el estado comercial. Después se comprueba la versión aprobada, su autorización y la aptitud para responder. La autorización de archivos se evalúa al descargarlos, incluso con URL antigua.

**Decisiones propuestas.** Para el piloto se propone un único negocio abierto por inmueble, un responsable de agencia que confirma publicaciones y cierres y un soporte limitado a agencias asignadas. No se presupone separación obligatoria entre autor y aprobador. Cierre directo, campos por tipo y privacidad requieren validación.

**Compatibilidad de alcance.** El orden de lectura empieza por E01, E02 y E05. El plan R2 incorpora S07 y S13 para ZEN. Los ocho críticos H33, H29, H01, H07, H02, H05, H06 y H25 siguen bloqueando el uso real. Las tareas de video se pueden retirar sin perder el flujo principal.

## Cómo resolver una consulta

| Situación | Catálogo | Enlace anterior | Ofrecer de nuevo |
| --- | --- | --- | --- |
| Borrador u oculta | Fuera del mapa y la lista | Sin datos públicos | Bloquear |
| Publicada y disponible | En mapa o lista autorizada | Ficha y consulta | Permitir tras validar |
| Publicada y reservada | Fuera de disponibles | Reserva sin oferta activa | Pausar |
| Cierre publicado | Fuera de disponibles | Cierre sin importe privado | Bloquear |
| Retirada | Fuera de todos los listados | Mensaje neutro de baja | Bloquear |

[Abrir diagrama vectorial](diagramas/Relaciones.svg) · [Fuente editable](diagramas/Relaciones.mmd)

```mermaid
erDiagram
    agencia ||--o{ membresia : habilita
    persona ||--o{ membresia : recibe
    agencia ||--o{ inmueble : gestiona
    inmueble ||--o{ oferta : origina
    oferta ||--o{ revision : versiona
    revision ||--o| ubicacion : localiza
    revision ||--o{ foto_revision : ordena
    archivo ||--o{ foto_revision : participa
    oferta ||--o{ reserva : registra
    oferta ||--o| cierre : finaliza
    cierre ||--o{ importe_cierre : documenta
    oferta ||--o{ anuncio : difunde
    anuncio ||--o{ verificacion : comprueba
    contacto ||--o{ pedido : solicita
    pedido ||--o{ aviso : recibe
    oferta ||--o{ aviso : motiva
    comando ||--o{ actividad : identifica
    comando ||--o{ trabajo : difiere
```

## Lectura de permisos

**R** Responsable de agencia · **O** Operador comercial · **S** Soporte de Coevo asignado · **V** Visitante · **U** Usuario autenticado · **P** Administrador de plataforma

La matriz [Permisos y operaciones](api/Permisos-y-operaciones.csv) especifica las restricciones por operación. Una persona con varios perfiles actúa únicamente con el perfil de la agencia seleccionada. La activación de un vínculo no otorga acceso a otras agencias.

## Contratos y decisiones transversales

**Identidad y permisos.** El proxy deriva /api/v1 a la API modular. La web usa una sesión Clerk por Authorization Bearer. La API verifica firma y emisor de la instancia, vigencia, origen autorizado y audiencia cuando esté configurada. El usuario se resuelve por emisor y sujeto. El ID de ruta selecciona contexto y jamás concede permisos. Sin sesión verificable, denegar el panel.

**Ámbito local.** Exigir agencia activa y membresía activa con permiso por acción. R, O y S sólo en esa agencia. P se limita a plataforma y no lee datos comerciales por defecto. U actúa únicamente sobre su propia identidad o invitación. V usa las tres rutas públicas. Sin permiso aplicar denegación por defecto.

**Aislamiento de datos.** Clave compuesta por agencia e identificador en tablas locales. Validar cada relación y contexto de transacción. Proponer seguridad por filas como segunda protección con un rol ordinario sin privilegios para eludirla. Probar cambio de agencia reutilizando conexiones. También separar caché, exportaciones, tareas e imágenes.

**Datos restringidos.** La lectura de montos de cierre requiere R y el contrato privado específico. Soporte S puede preparar revisiones, geografía y material sólo con asignación y autorización de la agencia. Nunca recibe listados de contactos ni cierres privados. Los informes sólo muestran indicadores de integridad.

**Sesiones y fallos.** Si el proveedor no permite verificar el acceso, no ampliar la sesión. Una revocación remota puede tardar en conocerse. La revocación local debe ser efectiva en el siguiente control. P puede suspender y reactivar una agencia sin entrar a su cartera.

**Trazabilidad.** Registrar actor, ámbito, fecha, tipo de acción y referencia. Evitar persistir tokens, textos de respuesta, teléfonos, coordenadas e importes en registros técnicos. Las políticas, las implementaciones de seguridad y la retención definitiva requieren revisión antes de construirlas.

[Abrir diagrama vectorial](diagramas/Secuencia.svg) · [Fuente editable](diagramas/Secuencia.mmd)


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


## Validaciones previas

El archivo [Pruebas de integración](Pruebas-de-integracion.csv) recoge 32 pruebas propuestas. Ninguna se declaró ejecutada contra el producto.

| ID | Rol | Tema | Bloqueo si falta acuerdo |
| --- | --- | --- | --- |
| D01 | Producto y Romero | Vigencia de cada referencia, formato monetario, reservas, permisos de cierre y cambio de operación. | Ocultar referencias dudosas. Detener la regla sin acuerdo. |
| D02 | Responsable técnico | Entorno aislado, copia sintética, muestra geográfica, restauración y autorización técnica de cambios sensibles. | Trabajar sólo con pruebas locales permitidas. |
| D03 | Romero y Coevo | Roles y permisos aprobados, marca, canal, agencia de ensayo, configuración de Clerk y autorización de implementación de acceso. | No abrir el panel sin atribuciones verificadas. |
| D04 | Romero y producto | Campos mínimos por tipo, superficie comparable, moneda, límites, derechos de fotos, precisión pública y quién aprueba. | Mantener el borrador privado. |
| D05 | Responsable comercial | Qué se ve al reservar, cuándo liberar, cierres directos admitidos, impresión y texto de respuesta por estado. | Suspender las acciones dudosas. No exponer montos. |
| D06 | Romero y Coevo | Muestra anonimizada, permisos, conservación, duplicados, reingresos y rebajas que justifican revisión. | No cargar contactos reales ni activar avisos. |
| D07 | Operación de Coevo | Canales utilizados, acceso autorizado, responsable, comprobante y plazo de revisión por portal. | Dejar la tarea pendiente por canal. |
| D08 | Responsable del servicio | Aceptar metas de recuperación, política de copias y datos, soporte, reversión y autorización escrita del piloto. | Continuar con simulaciones y sin tráfico real. |
| D09 | Agencia y editor | Derechos y autorización para ensayar una plantilla vertical. | Quitar las tres tareas P2 sin mover la fecha base. |
| D10 | Producto y Romero | Doce casos, disponibilidad del equipo, comparación, costo de asistencia y condiciones de pago. | Extender el piloto si faltan observaciones. |
| D11 | Titular del servicio | Demanda, otras dos agencias, presupuesto, guardia, proveedor, aprobación de objetivos y del cambio de tráfico. | No contratar ni migrar tráfico automáticamente. |
| D12 | Producto, Romero y técnica | Designar responsables y aprobar el lote de políticas, la evidencia exigida por agencia, el paso a modo activo y la reversión. | Evaluación de ensayo sin efectos. No activar el lote ni iniciar el piloto sin conformidad documentada. |

**Antes de exponer datos.** Repetir los ocho críticos y dos agencias con referencias iguales. Confirmar los once casos del inventario o mantenerlos ocultos. No habilitar rutas de muestra ni datos de ejemplo al faltar la base.

**Migración y ensayo.** Preparar copias autorizadas y aisladas. Conciliar recuentos por agencia, importes, geometrías, estados y permisos. Ensayar vuelta atrás. Un cambio definitivo de escritor requiere detener entradas conflictivas y reconciliar lo escrito después del corte.

**Recuperación.** Verificar reservas concurrentes, retirada durante envío y fallo después de confirmar una transacción. Mantener los trabajos pendientes hasta validar el resultado. La caída del mapa puede conservar la lista. La caída de la API impide preparar ofertas.

**Objetivos condicionados.** El anexo plantea recuperar la aplicación en menos de 60 segundos ante pérdida de un host y conmutar la base en hasta cinco minutos sin perder confirmaciones ante pérdida de un nodo. Para desastre propone RPO de 15 minutos y RTO de cuatro horas. Acordar aparte los archivos. Son metas por ensayar.

**Criterio de salida.** El piloto se detiene ante errores de precios, datos ajenos, geografía privada o ofertas retiradas como vigentes. Las pruebas de contrato sólo validan el diseño. Hacen falta ensayos funcionales, concurrencia y recuperación sobre una implementación autorizada.

## Diagramas de estados

Los archivos .mmd contienen la fuente Mermaid. Cada módulo también contiene bloques editables y las transiciones con condiciones. Ver [todas las transiciones](Transiciones.csv).

| Ámbito | Ciclo | Fuente | Vista |
| --- | --- | --- | --- |
| E01 | Vínculo de una persona con una agencia | [Mermaid](diagramas/E01.mmd) | [SVG](diagramas/E01.svg) |
| E02 | Visibilidad de la oferta | [Mermaid](diagramas/E02.mmd) | [SVG](diagramas/E02.svg) |
| E02R | Ciclo de cada revisión editorial | [Mermaid](diagramas/E02R.mmd) | [SVG](diagramas/E02R.svg) |
| E05 | Disponibilidad de una oferta | [Mermaid](diagramas/E05.mmd) | [SVG](diagramas/E05.svg) |
| E03 | Validación de la ubicación | [Mermaid](diagramas/E03.mmd) | [SVG](diagramas/E03.svg) |
| E04 | Preparación de respuesta | [Mermaid](diagramas/E04.mmd) | [SVG](diagramas/E04.svg) |
| E06 | Estado de seguimiento de un aviso | [Mermaid](diagramas/E06.mmd) | [SVG](diagramas/E06.svg) |
| E07 | Uso de un archivo | [Mermaid](diagramas/E07.mmd) | [SVG](diagramas/E07.svg) |
| E08 | Resultado de un informe bajo demanda | [Mermaid](diagramas/E08.mmd) | [SVG](diagramas/E08.svg) |
| E09 | Seguimiento de cada anuncio externo | [Mermaid](diagramas/E09.mmd) | [SVG](diagramas/E09.svg) |
| E09L | Conciliación de la planilla | [Mermaid](diagramas/E09L.mmd) | [SVG](diagramas/E09L.svg) |
| E01A | Estado operativo de la agencia | [Mermaid](diagramas/E01A.mmd) | [SVG](diagramas/E01A.svg) |
| E05R | Ciclo de la reserva | [Mermaid](diagramas/E05R.mmd) | [SVG](diagramas/E05R.svg) |
| E06C | Consentimiento para volver a contactar | [Mermaid](diagramas/E06C.mmd) | [SVG](diagramas/E06C.svg) |
| E06P | Estado del pedido | [Mermaid](diagramas/E06P.mmd) | [SVG](diagramas/E06P.svg) |
| E07P | Ensayo de video | [Mermaid](diagramas/E07P.mmd) | [SVG](diagramas/E07P.svg) |

## De dónde provienen las reglas

El [registro de reglas](Reglas.csv) conserva los textos históricos junto a cada regla propuesta. RN18, RN41 y RN44 se difieren. RN46 a RN50 son controles técnicos propuestos. [Historias](Historias.csv) mantiene las cuatro historias diferidas fuera del compromiso. Las comparaciones públicas sirven de contexto. La validación de un contrato no prueba que la función ya exista.

- [Backlog-MVP-Coevo.md](../Backlog-MVP/Backlog-MVP-Coevo.md)

- [Arquitectura-objetivo.md](../Analisis-funcional-BPMN/Arquitectura-objetivo.md)





- [Hallazgos-Coevo.csv](../Hallazgos-Coevo.csv)

## Referencias técnicas

- [PostgreSQL. Claves compuestas y restricciones](https://www.postgresql.org/docs/current/ddl-constraints.html)

- [PostgreSQL. Políticas de filas](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)

- [PostgreSQL. Índices parciales](https://www.postgresql.org/docs/current/indexes-partial.html)

- [PostGIS. Validez de geometrías](https://postgis.net/docs/ST_IsValid.html)

- [PostGIS. Superficies](https://postgis.net/docs/ST_Area.html)

- [PostGIS. Intersección espacial](https://postgis.net/docs/ST_Intersects.html)

- [Clerk. Verificación de sesión](https://clerk.com/docs/guides/sessions/manual-jwt-verification)

- [OpenAPI 3.1.0](https://spec.openapis.org/oas/v3.1.0.html)

- [HTTP. Condiciones de actualización](https://www.rfc-editor.org/rfc/rfc9110.html)

- [Formato de errores de la API](https://www.rfc-editor.org/rfc/rfc9457.html)
