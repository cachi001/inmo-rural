# Backlog de los 14 sprints · R14 S1

**R14 · S1 · Documento de trabajo.** Las once decisiones están pendientes de validación. Los resultados se expresan como condiciones que habrá que comprobar. No hay autorización de inicio.

[Supuestos y datos faltantes](Supuestos.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Casos de RN08](Publicacion.md)

**1.514 horas · USD 45.865 de equipo · USD 743,99 de entorno · USD 46.608,99 de referencia.** Las tareas conservan prioridad, horas y dependencias formales. Cada línea añade una condición S1 que debe probarse junto a los dos criterios originales. Cuando se precisa un rol o excepción, prevalece la redacción de S1 para el trabajo interno.

[Calendario y costos](Plan.md) · [67 líneas de trabajo](trazabilidad/Backlog-14.csv) · [44 historias de origen](trazabilidad/Historias-44.csv) · [Destino de los 101 trabajos de R3](trazabilidad/Destino-101.csv)

**Dependencia y supuesto son campos distintos.** Una tarea que prepara evidencia para D12 o D17 puede usar su criterio antes de contar con la firma. Sólo «Exige» define las decisiones formales de esa tarea. No usar la hipótesis para eludir un control. El esfuerzo se cuenta una sola vez. Los valores económicos conservan el presupuesto de referencia, sin nueva estimación. Las ventanas adicionales y las ampliaciones de alcance se presupuestan si se confirman.

## R01 · Cartera, precio y acceso

Semanas 1–2 · 112 h · USD 3.390,00 con entorno. Desarrollo, QA y Producto aportan 70, 22 y 20 h respectivamente.

**Salida esperada** · Verificar once referencias y bloquear dudas. Comprobar importes, cálculo por hectárea, cierre compatible y separación de acceso en datos de prueba.

### B01 · Decidir las once referencias

**P0 · E02 · 17 h · USD 475 de equipo**

Como responsable de Romero quiero revisar la cartera inicial para publicar sólo ofertas autorizadas.

- Sin tarea previa. Exige D01.
- Supuestos de diseño D01. Reglas RN15, RN16, RN45.
- Aceptación · Las once referencias tienen fuente, fecha, responsable, vigencia, precio y permiso o motivo de bloqueo.
- Límite · El campo de 188 ha y cualquier dato contradictorio quedan ocultos hasta confirmación, incluso tras una carga incompleta.
- **Criterio S1** · Clasificar las once referencias como verificadas para revisión u ocultas con motivo. Exigir fuente y fecha. Las 188 ha siguen ocultas ante duda.

### B02 · Aislar las muestras

**P0 · E04 · 10 h · USD 295 de equipo**

Como agencia quiero separar la demostración para que nadie consulte inventario ficticio.

- Sin tarea previa. Exige D02.
- Supuestos de diseño D02, D06. Reglas RN06, RN45.
- Aceptación · En una compilación pública, /romero/lote y /romero/muestra responden 404 con y sin base.
- Límite · El paquete público excluye la geometría de ejemplo. Sin conexión jamás reaparece el catálogo de prueba.
- **Criterio S1** · Separar ejemplos sintéticos de material de cartera. Sin conexión, las rutas de muestra no reaparecen ni sustituyen al catálogo.

### B03 · Interpretar importes argentinos

**P0 · E05 · 18 h · USD 550 de equipo**

Como vendedor quiero ver el importe interpretado antes de guardar para evitar alterar el valor de una venta.

- Sin tarea previa. Exige D01.
- Supuestos de diseño D01. Reglas RN27, RN40.
- Aceptación · USD 12.500,00 se lee igual en el detalle y en el resumen autorizado después de recargar.
- Límite · Se rechazan formatos ambiguos antes de escribir. Los históricos dudosos se listan para cotejo individual.
- **Criterio S1** · Convertir USD 12.500,00 a 12500.00 con confirmación visible. Una cifra sin convención fiable exige cotejo y nunca vale cero por defecto.

### B04 · Impedir cierres incompatibles

**P0 · E05 · 26 h · USD 805 de equipo**

Como operador quiero que la operación limite los cambios de estado para preservar cada negocio.

- Sin tarea previa. Exige D01.
- Supuestos de diseño D01, D05. Reglas RN25, RN26.
- Aceptación · Una venta cerrada rechaza el cambio directo a alquiler. Una oferta nueva no hereda reservas.
- Límite · Dos cambios simultáneos sobre la misma versión dejan un único cierre y un conflicto visible.
- **Criterio S1** · Sólo R cierra el negocio compatible. Otra operación crea borrador con referencia nueva. Conservar una única escritura ante carrera.

### B05 · Distinguir total y precio por hectárea

**P0 · E02 · 24 h · USD 735 de equipo**

Como asesor quiero comparar el presupuesto en la unidad pedida para descartar ofertas fuera de rango.

- Depende de B03. Sin decisión directa adicional.
- Supuestos de diseño D01, D04. Reglas RN30, RN32.
- Aceptación · 50 ha a USD 2.000/ha equivalen a USD 100.000. El buscador rechaza el tope total de USD 5.000. En el sistema previo, verificar el cruce existente o demostrar su bloqueo.
- Límite · Sin superficie o moneda confirmada, el total queda pendiente. Un precio a consultar no se convierte en cero.
- **Criterio S1** · Ensayar 50 ha por USD 2.000. El total de USD 100.000 respeta el límite inclusivo. Sin conversión monetaria ni cruce de pedidos.

### B08 · Proteger el destino de llegada

**P0 · E03 · 17 h · USD 530 de equipo**

Como editor quiero trabajar sobre un contorno sin desplazar el acceso que recibe el comprador.

- Sin tarea previa. Exige D02.
- Supuestos de diseño D02, D04. Reglas RN10, RN12, RN38.
- Aceptación · Con puntos distintos, editar el contorno deja intactos el destino y su enlace público.
- Límite · Si no se puede aislar la escritura, se deshabilita la función y se prueba su inaccesibilidad. Reactivarla exige repetir el ensayo.
- **Criterio S1** · Mover el contorno de prueba sin desplazar el portón. Usar puntos distintos, sin revelar acceso real.

## R02 · Cerrar críticos y preparar base

Semanas 3–4 · 101 h · USD 3.132,23 con entorno. Desarrollo, QA y Producto aportan 66, 22 y 13 h respectivamente.

**Salida esperada** · B09 comprueba los ocho críticos antes de B10. Sin autorización técnica y copia de ensayo no ejecutar cambios sensibles.

### B06 · Bloquear fichas ocultas

**P0 · E02 · 16 h · USD 480 de equipo**

Como editor quiero que ocultar una oferta corte su difusión desde cualquier pantalla.

- Depende de B01, B04. Sin decisión directa adicional.
- Supuestos de diseño D01, D05. Reglas RN15, RN16, RN23.
- Aceptación · Contener las rutas de envío y sugerencias del sistema previo. Ocultar una oferta la excluye de catálogo, descarga y preparación. El operador autorizado conserva la vista administrativa.
- Límite · Abrir una selección previa exige revalidarla. Si continúa oculta, el sistema bloquea el mensaje y el enlace comercial.
- **Criterio S1** · Una ocultación bloquea las vías de oferta y descarga controladas incluso desde una selección previa. Conservar gestión autorizada.

### B07 · Frenar ofertas cerradas

**P0 · E04 · 16 h · USD 480 de equipo**

Como vendedor quiero conocer el estado antes de copiar para evitar ofrecer algo ya cerrado.

- Depende de B06. Sin decisión directa adicional.
- Supuestos de diseño D05. Reglas RN16, RN22, RN25.
- Aceptación · La reserva, venta o alquiler interrumpe la preparación comercial en mapa, lista y vista previa.
- Límite · Una ficha histórica permitida indica el estado y omite el importe privado. Quedan deshabilitadas las acciones de oferta.
- **Criterio S1** · Una reserva o cierre impide preparar y copiar. En el enlace visible sólo permanece el antecedente mínimo, sin monto privado.

### B09 · Aceptar la contención inicial

**P0 · ET · 18 h · USD 530 de equipo**

Como responsable de calidad quiero evidencias de los ocho críticos antes de ampliar el sistema.

- Depende de B01, B02, B03, B04, B05, B06, B07, B08. Sin decisión directa adicional.
- Supuestos de diseño D01, D02. Reglas RN47.
- Aceptación · La matriz contiene versión, entrada, resultado y evidencia por hallazgo. Se repiten los ocho escenarios sobre datos de prueba.
- Límite · Un fallo abierto bloquea el avance a la versión siguiente. La contención sólo vale si la ruta afectada queda inaccesible.
- **Criterio S1** · Exigir resultado, entrada, versión y constancia por los ocho críticos antes de B10. Los supuestos no son evidencia de contención.

### B10 · Arrancar los servicios en Docker

**P0 · ET · 27 h · USD 850 de equipo**

Como desarrollador quiero levantar la aplicación desde cero para reproducir un fallo de forma aislada.

- Depende de B09. Exige D02.
- Supuestos de diseño D02. Reglas RN46.
- Aceptación · En un entorno limpio arrancan NGINX, web, API y PostgreSQL con PostGIS. La guía explica cómo preparar datos sintéticos.
- Límite · Al reiniciar la API los datos persisten. Las pruebas distinguen servicio iniciado de servicio listo y no exponen la base al navegador.
- **Criterio S1** · Verificar separación de NGINX, web, API y base privada. La autorización de cambios sensibles sigue siendo humana.

### B12 · Ensayar el esquema de datos

**P0 · ET · 24 h · USD 735 de equipo**

Como operador técnico quiero migraciones repetibles para poder reconstruir una instalación de prueba.

- Depende de B10. Exige D02.
- Supuestos de diseño D02, D08. Reglas RN46, RN48.
- Aceptación · Sobre una base limpia se verifican la extensión espacial, referencias por agencia, versiones y relación inmueble-oferta.
- Límite · Una segunda ejecución no duplica registros. Ante una migración interrumpida se recupera el estado comprobado y se concilian recuentos.
- **Criterio S1** · Interrumpir el ensayo de esquema con copia sintética autorizada, restaurar en aislamiento y verificar por agencia.

## R03 · API, roles, CI/CD y trazas

Semanas 5–6 · 120 h · USD 3.687,23 con entorno. Desarrollo, QA y Producto aportan 76, 26 y 18 h respectivamente.

**Salida esperada** · Acordar matriz R, O y S y uso anónimo. Dejar constancia de acceso, exclusiones, límites y reversión. Hasta entonces sólo muestra sintética interna.

### B11 · Separar la API del frontend

**P0 · ET · 26 h · USD 800 de equipo**

Como equipo técnico quiero un contrato versionado para evolucionar web y backend de forma independiente.

- Depende de B10. Sin decisión directa adicional.
- Supuestos de diseño D02, D03. Reglas RN46, RN47.
- Aceptación · Una lectura de prueba recorre NGINX, Next.js y la API por rutas diferenciadas. Se comprueban respuesta válida y error conocido.
- Límite · La web no requiere acceso directo a la base. Si la API no responde, muestra indisponibilidad sin datos simulados.
- **Criterio S1** · Comprobar el recorrido por NGINX. Una API no disponible no habilita contenido simulado ni expone la base al navegador.

### B13 · Acordar roles y casos de referencia

**P1 · E01 · 12 h · USD 310 de equipo**

Como responsable de agencia quiero distribuir atribuciones para saber quién prepara, autoriza, cierra y retira.

- Depende de B09. Exige D03, D06.
- Supuestos de diseño D03, D06. Reglas RN04, RN05, RN06, RN28.
- Aceptación · Romero y Coevo revisan una matriz de acciones por rol. Las decisiones sin resolver siguen denegadas.
- Límite · Quedan tres ejemplos anonimizados de campo, casa y lote, el circuito actual y las personas que validarán las pruebas.
- **Criterio S1** · Acordar acciones por rol y dos agencias, alcance anónimo, custodio y retiro por conjunto. Sin aval, sólo casos ficticios y privilegios denegados.

### B83 · Automatizar entregas y reversión

**P0 · ET · 28 h · USD 870 de equipo**

Como responsable de entrega quiero promover la misma imagen comprobada entre entornos.

- Depende de B10, B11, B12. Exige D02.
- Supuestos de diseño D02, D12. Reglas RN46, RN47.
- Aceptación · En CI/CD validar contrato, migración compatible, pruebas y versión de imagen de web, API y trabajador. Tras B75, comprobar también el lote JDM.
- Límite · Una versión deliberadamente defectuosa no recibe tráfico. Volver a la versión sana y comprobar una lectura y una escritura de ensayo.
- **Criterio S1** · Registrar versión y vuelta a la última entrega sana. Tras incorporar RN08, incluir su manifiesto en la misma verificación.

### B84 · Limitar conexiones y separar capacidad

**P0 · ET · 27 h · USD 825 de equipo**

Como operador quiero preservar bajas y escrituras cuando se saturan las búsquedas.

- Depende de B11, B12. Exige D02.
- Supuestos de diseño D02, D08. Reglas RN46, RN48.
- Aceptación · Documentar conexiones máximas al pico de réplicas, incluidas las de transición, reserva de administración y cupos de lectura, escrituras y trabajos.
- Límite · Agotar el cupo de lectura. La cola tiene límite y plazo. Rechazar exceso sin agotar la reserva de escritura. Medir la espera de conexión.
- **Criterio S1** · Verificar capacidad reservada de escritura y operación. Documentar el pico de conexiones y el margen real sin inventar cupos.

### B85 · Instrumentar rutas y estado de las réplicas

**P0 · ET · 27 h · USD 825 de equipo**

Como equipo de soporte quiero localizar la etapa que origina una demora o un error.

- Depende de B11, B83. Exige D02.
- Supuestos de diseño D02, D06. Reglas RN46, RN47.
- Aceptación · OpenTelemetry correlaciona petición, SQL y trabajo por identificador opaco sin registrar teléfono, token, mensaje o coordenada privada. Separar vida y disponibilidad.
- Límite · Desconectar el exportador. Las operaciones independientes continúan, los búferes tienen límite y una réplica incapaz de usar SQL sale del tráfico que lo requiera.
- **Criterio S1** · Correlacionar eventos por código opaco. Revisar que diagnóstico y trazas excluyan compradores, mensajes y coordenadas privadas.

## R04 · Clerk, aislamiento y alta

Semanas 7–8 · 117 h · USD 3.617,23 con entorno. Desarrollo, QA y Producto aportan 76, 25 y 16 h respectivamente.

**Salida esperada** · Probar dos agencias, Clerk, último responsable y roles. Permitir borrador manual incompleto sin difusión.

### B14 · Configurar dos agencias de ensayo

**P1 · E01 · 20 h · USD 600 de equipo**

Como operador de Coevo quiero dar de alta agencias y sus marcas para preparar el piloto.

- Depende de B12, B13, B84. Exige D03.
- Supuestos de diseño D03. Reglas RN04, RN20.
- Aceptación · Cada agencia tiene identificador, dirección propia, nombre y canal de contacto confirmados. Se acepta igual referencia en agencias diferentes.
- Límite · Una dirección de agencia repetida se rechaza. Repetir la carga no mezcla cartera, contacto ni identidad visual.
- **Criterio S1** · Preparar nombre, dirección propia y canal institucional de ensayo por agencia. Repetir C-01 en dos agencias sin cruce.

### B15 · Entrar al panel con Clerk

**P0 · E01 · 29 h · USD 895 de equipo**

Como miembro invitado quiero iniciar sesión para trabajar únicamente con una membresía vigente.

- Depende de B11, B14. Exige D03.
- Supuestos de diseño D03. Reglas RN05, RN06.
- Aceptación · Con sesión verificable y membresía activa se abre el panel de la agencia asignada. El catálogo público sigue sin pedir cuenta.
- Límite · Una invitación sola, una sesión inválida o la imposibilidad de verificarla impiden el acceso privado.
- **Criterio S1** · Tras autorización técnica, demostrar que sesión Clerk sin vínculo activo no abre el panel. Probar invitación aceptada pendiente y revocación.

### B16 · Autorizar en la API por agencia

**P0 · E01 · 27 h · USD 825 de equipo**

Como administrador quiero limitar cada acción y revocar permisos para proteger la cartera.

- Depende de B15. Exige D03.
- Supuestos de diseño D03, D05. Reglas RN05, RN15, RN25, RN26.
- Aceptación · Con la misma referencia en dos agencias, sólo se lee o modifica lo permitido. El soporte requiere asignación explícita.
- Límite · Tras la baja local, la siguiente petición privada se deniega aun con sesión previa. El cambio conserva autor y fecha.
- **Criterio S1** · O reserva sin cerrar ni ver el monto. S sólo prepara cuando está asignado. R controla aprobación, liberación, retiro, reoferta y cierre.

### B17 · Probar el aislamiento de forma continua

**P0 · E01 · 11 h · USD 320 de equipo**

Como responsable de calidad quiero probar las dos agencias con cada entrega para detectar cruces de datos.

- Depende de B16, B84, B85. Sin decisión directa adicional.
- Supuestos de diseño D03, D06. Reglas RN05, RN06, RN28, RN31, RN33.
- Aceptación · La prueba automática compara lectura, escritura y sesión revocada con identidades de ensayo.
- Límite · Probar denegación por agencia y que los caminos de contactos, avisos, importación, portales y video no estén habilitados ni por API ni por tareas. Una fuga detiene la entrega.
- **Criterio S1** · Verificar PR01 y PR02, dos agencias y último responsable. Repetir AC1 al integrar cada recurso. Cero accesos de CRM o avisos.

### B18 · Crear un inmueble y su primera oferta

**P1 · E02 · 30 h · USD 920 de equipo**

Como operador quiero iniciar una ficha manual para registrar un inmueble aunque falten datos.

- Depende de B12, B17. Exige D04.
- Supuestos de diseño D04. Reglas RN07, RN08, RN09, RN13.
- Aceptación · Se guarda un borrador con agencia, referencia única, tipo y operación explícitos. Al reabrir se distinguen inmueble y oferta.
- Límite · Una referencia ya usada en la agencia produce una alternativa o un error identificable. El borrador no figura en el catálogo.
- **Criterio S1** · Separar inmueble y oferta. Borrador sin medidas, precio definitivo o fotos sigue privado. Exigir referencia única, tipo y operación explícitos.

## R05 · Precio, edición, mapa y lotes

Semanas 9–10 · 126 h · USD 3.872,23 con entorno. Desarrollo, QA y Producto aportan 80, 27 y 19 h respectivamente.

**Salida esperada** · Comparar medidas equivalentes y moneda compatible. Confirmar acceso exacto sólo con permiso. Cargar cada lote por separado.

### B20 · Normalizar precios y medidas

**P1 · E02 · 25 h · USD 760 de equipo**

Como asesor quiero capturar moneda, base, medidas y financiación para comunicar el mismo valor en todos los canales.

- Depende de B05, B18. Exige D04.
- Supuestos de diseño D04. Reglas RN17, RN19, RN27, RN30, RN32.
- Aceptación · 28,5 ha equivalen a 285.000 m². Se distinguen superficie cubierta, terreno y superficie ofrecida. Las cifras ambiguas requieren confirmación.
- Límite · El vendedor elige precio informado o a consultar. Sólo se guarda financiación declarada. Faltantes críticos bloquean aprobación.
- **Criterio S1** · 28,5 ha equivalen a 285.000 m². Separar ofrecida, cubierta y terreno. Informado requiere base y USD o ARS. Pendiente no equivale a consultar.

### B21 · Detectar ediciones simultáneas

**P1 · E02 · 14 h · USD 410 de equipo**

Como editor quiero comparar mi versión con la guardada para no pisar el trabajo del equipo.

- Depende de B18. Sin decisión directa adicional.
- Supuestos de diseño D01, D04. Reglas RN13, RN15.
- Aceptación · Al guardar dos ediciones de la misma versión sólo la primera modifica la ficha. La otra muestra el conflicto.
- Límite · El segundo editor puede recargar y revisar sus cambios sin publicarlos. La versión confirmada sigue identificable.
- **Criterio S1** · Dos cambios concurrentes no sustituyen la versión difundida. Corregir precio, zona o fotos obliga a revisar nuevamente.

### B22 · Separar punto privado y zona pública

**P1 · E03 · 27 h · USD 830 de equipo**

Como operador quiero ubicar el inmueble por paraje o manualmente para mantenerlo localizable aun sin buscador geográfico.

- Depende de B12, B18. Exige D04.
- Supuestos de diseño D02, D04. Reglas RN10, RN11.
- Aceptación · Se persisten en PostGIS punto privado y representación pública diferenciados. Al fallar la búsqueda se admite corrección manual.
- Límite · Una zona aproximada sólo entrega la representación autorizada. El centro de localidad nunca habilita por sí solo la llegada exacta.
- **Criterio S1** · Usar zona aproximada como comportamiento de ensayo. Distinguir el punto privado aunque se corrija sin proveedor geográfico.

### B23 · Verificar la entrada real

**P0 · E03 · 19 h · USD 570 de equipo**

Como visitante quiero distinguir una referencia aproximada de un acceso válido para organizar la visita.

- Depende de B22, B08. Exige D04.
- Supuestos de diseño D02, D04. Reglas RN12, RN38.
- Aceptación · Sólo un acceso confirmado y autorizado como exacto genera indicaciones. Un cambio de contorno no cambia la entrada.
- Límite · Al reducir la precisión desaparecen el destino exacto, el enlace de navegación y sus coordenadas de la respuesta pública.
- **Criterio S1** · Exigir R, permiso exacto y entrada confirmada para navegar. Mover el acceso invalida su confirmación previa.

### B24 · Revisar el terreno

**P1 · E03 · 25 h · USD 760 de equipo**

Como operador quiero confirmar el contorno para diferenciar el predio de la fracción ofrecida.

- Depende de B20, B22. Exige D04.
- Supuestos de diseño D04. Reglas RN11, RN39.
- Aceptación · Se conserva la fuente del dibujo y su condición tentativa hasta revisión. El cálculo geométrico no reemplaza la medida comercial.
- Límite · Un polígono dudoso o repetido no duplica el área publicada. Un dibujo en píxeles no se usa como parcela georreferenciada.
- **Criterio S1** · Preservar fuente y carácter tentativo hasta revisar. El área dibujada no reemplaza la medida comercial.

### B25 · Cargar un lote individual

**P1 · E03 · 16 h · USD 485 de equipo**

Como vendedor quiero identificar el lote y su superficie dentro de un conjunto para evitar anunciar todo el predio.

- Depende de B20, B22. Exige D04.
- Supuestos de diseño D04. Reglas RN09, RN37, RN39.
- Aceptación · Dos lotes de un conjunto conservan referencias, medidas y ofertas separadas. Una reserva posterior sólo afectará al lote elegido.
- Límite · Si falta confirmar qué fracción se vende, se bloquea la publicación. No se calcula stock global del loteo.
- **Criterio S1** · Una referencia y una oferta por lote. La reserva del 7 no modifica el 8. Un plano de conjunto no crea disponibilidad.

## R06 · ZEN y cola transaccional

Semanas 11–12 · 114 h · USD 3.522,23 con entorno. Desarrollo, QA y Producto aportan 74, 25 y 15 h respectivamente.

**Salida esperada** · Ensayar RN08 por tipo y agencia con reversión y cola transaccional. La prueba técnica no equivale a la aprobación D12.

### B75 · Empaquetar ZEN en la API y el trabajador

**P0 · ET · 23 h · USD 710 de equipo**

Como responsable técnico quiero validar las tablas en cada imagen para evitar diferencias entre réplicas.

- Depende de B10, B11, B17, B83. Exige D02.
- Supuestos de diseño D02, D12. Reglas RN46, RN47.
- Aceptación · En la imagen Linux objetivo, API y trabajador cargan el mismo paquete y superan casos conocidos sin red. Se fijan SDK, arquitectura y versiones.
- Límite · Un archivo alterado, nodo no admitido o dependencia nativa ausente frena la nueva versión. Sigue disponible la última versión sana.
- **Criterio S1** · Comprobar localmente el mismo paquete RN08 en API y trabajador. Mantener RN31 y RN33 sin ejecución.

### B76 · Aislar y versionar las decisiones

**P0 · ET · 23 h · USD 690 de equipo**

Como operador de Coevo quiero identificar la política aplicada por agencia para poder explicar y revertir un resultado.

- Depende de B75, B12. Sin decisión directa adicional.
- Supuestos de diseño D03, D12. Reglas RN05, RN08, RN47.
- Aceptación · Dos agencias con el mismo identificador de oferta usan sus políticas asignadas. Falta de asignación, tipo inválido o salida inesperada bloquean la decisión.
- Límite · Persistir sólo versión, huella y códigos en el comando o aviso. Un reintento confirmado devuelve el mismo resultado sin ejecutar la regla otra vez.
- **Criterio S1** · Diferenciar política por agencia y versión. Una asignación desconocida bloquea sólo acciones que requieren decisión.

### B77 · Modelar mínimos por tipo en RN08

**P0 · E02 · 22 h · USD 670 de equipo**

Como responsable quiero saber qué falta según el tipo antes de aprobar una ficha.

- Depende de B20, B24, B76. Exige D04.
- Supuestos de diseño D04, D12. Reglas RN08, RN19, RN39.
- Aceptación · Con ejemplos acordados de campo, casa y lote, la tabla informa el faltante preciso. Un borrador incompleto sigue editable y privado.
- Límite · Los permisos, la zona, la referencia y el precio se verifican por separado. Un resultado conforme jamás publica ni autoriza por sí solo.
- **Criterio S1** · Cubrir tres casos por tipo y agencia. Campo exige ofrecida, casa cubierta y lote fracción y ofrecida confirmadas. Admitir ficha textual autorizada.

### B78 · Ensayar fallas y reversión del paquete

**P0 · ET · 16 h · USD 480 de equipo**

Como responsable de calidad quiero demostrar que una falla de decisión no impide retirar una oferta.

- Depende de B77. Sin decisión directa adicional.
- Supuestos de diseño D12. Reglas RN08, RN15, RN48.
- Aceptación · En el adaptador, forzar error, demora y paquete inválido. Las acciones obligatorias se detienen. La ruta de ocultación queda independiente.
- Límite · Restaurar el paquete aprobado anterior, comprobar huellas y repetir casos. Registrar divergencias en modo sombra sin efectos ni entradas privadas.
- **Criterio S1** · Ante error de RN08, bloquear exhibición dependiente. Probar reversión a lote sano sin impedir ocultar, rechazar o retirar con controles propios.

### B87 · Reclamar trabajos pendientes en forma atómica

**P0 · ET · 30 h · USD 915 de equipo**

Como operador quiero que dos trabajadores no confirmen la misma tarea.

- Depende de B12, B84, B85. Sin decisión directa adicional.
- Supuestos de diseño D02, D08. Reglas RN42, RN48.
- Aceptación · Usar trabajo como bandeja transaccional. Probar reversión de negocio y tarea juntos. Reclamar con vencimiento y un número de intento creciente.
- Límite · Al vencer la concesión otro trabajador reclama. El anterior no puede confirmar después. Probar reintento acotado y paso a revisión ante efecto incierto.
- **Criterio S1** · Un único trabajo de copia por intención y revisión. Un intento vencido no confirma. Registrar efecto y comando juntos.

## R07 · Objetos y fotos privadas

Semanas 13–14 · 106 h · USD 3.312,23 con entorno. Desarrollo, QA y Producto aportan 72, 23 y 11 h respectivamente.

**Salida esperada** · Usar originales privados y derivados revocables. Una ficha textual autorizada no necesita portada.

### B86 · Preparar almacenamiento privado de objetos

**P0 · E07 · 29 h · USD 895 de equipo**

Como agencia quiero conservar originales separados de las copias aptas para difusión.

- Depende de B17, B18, B83. Exige D02, D04.
- Supuestos de diseño D02, D04. Reglas RN14, RN49.
- Aceptación · Probar el adaptador compatible con S3 en ensayo, claves por agencia y revisión, control de tamaño y conciliación de cargas interrumpidas.
- Límite · Un original no se sirve por la ruta pública. Si falta el objeto se informa la falla. Identificar huérfanos y conservar evidencia antes de retirarlos.
- **Criterio S1** · Separar originales privados por agencia y revisión. No entregar el original aunque la ficha textual sea apta.

### B88 · Preparar derivados en segundo plano

**P1 · E07 · 21 h · USD 640 de equipo**

Como asesor quiero seguir trabajando mientras se prepara una imagen.

- Depende de B86, B87. Exige D04.
- Supuestos de diseño D04, D08. Reglas RN14, RN34, RN48.
- Aceptación · Procesar la copia autorizada fuera de la petición, con límite de concurrencia y una sola salida por revisión y encargo. El estado pendiente no cuenta como foto apta.
- Límite · Revocar entre lectura y confirmación. Revalidar, impedir difusión de la copia, controlar reintentos y mantener disponible el texto permitido.
- **Criterio S1** · Sólo una copia válida por encargo. Una revocación durante el procesamiento impide servir el resultado.

### B26 · Preparar fotos y portada

**P1 · E07 · 26 h · USD 805 de equipo**

Como editor quiero ordenar las imágenes autorizadas para elegir la portada de cada oferta.

- Depende de B17, B18, B86, B88. Sin decisión directa adicional.
- Supuestos de diseño D04. Reglas RN14, RN19.
- Aceptación · Se registra autorización, orden y portada. El panel vuelve a abrir sin fotos y muestra qué falta.
- Límite · Una carga interrumpida identifica los archivos pendientes. Reintentar no duplica imágenes ni sustituye la portada aceptada.
- **Criterio S1** · Aceptar cero fotos si la revisión textual está autorizada. No contar pendientes ni revocadas. Probar el límite de 30 fotos.

### B27 · Restringir la descarga de archivos

**P0 · E07 · 30 h · USD 915 de equipo**

Como responsable de agencia quiero controlar cada descarga para preservar fotos privadas y ubicaciones.

- Depende de B23, B26, B86. Sin decisión directa adicional.
- Supuestos de diseño D02, D04. Reglas RN12, RN38, RN49.
- Aceptación · Sólo se entrega la copia pública autorizada sin metadatos de ubicación. El original y los archivos de otra agencia quedan restringidos.
- Límite · Revocar permiso corta nuevas descargas por enlace anterior. Se comprueba el tratamiento de cachés y se registra el resultado.
- **Criterio S1** · Eliminar metadatos de ubicación del derivado. Tras revocar, rechazar también la URL antigua de descarga.

## R08 · Revisión y disponibilidad

Semanas 15–16 · 119 h · USD 3.647,23 con entorno. Desarrollo, QA y Producto aportan 74, 25 y 20 h respectivamente.

**Salida esperada** · Demostrar mínimos, aprobación exclusiva de R, reserva no automática, liberación con motivo y cierre compatible documentado con o sin reserva.

### B28 · Revisar la vista previa

**P1 · E02 · 28 h · USD 830 de equipo**

Como aprobador quiero ver exactamente lo que se difundirá para decidir la publicación.

- Depende de B20, B21, B23, B24, B25, B27, B78. Exige D04.
- Supuestos de diseño D04, D12. Reglas RN08, RN15, RN19.
- Aceptación · Revisar zona, medidas, precio y base, permisos y fotos aplicables. Aceptar cero fotos en modalidad textual autorizada. No inferir texto ni habilitar sugerencias.
- Límite · Una falta obligatoria o un cambio posterior invalida el visto bueno de esa versión. El contenido vigente no se altera. La previa presenta los faltantes de RN08.
- **Criterio S1** · Mostrar faltante preciso sin simular ficha apta. Probar casa sin cubierta, campo sin ofrecida y lote sin confirmar. Permitir texto autorizado sin fotos.

### B29 · Publicar una versión aprobada

**P0 · E02 · 28 h · USD 850 de equipo**

Como responsable quiero aprobar únicamente la revisión vigente y evitar que mi aprobación levante una ocultación.

- Depende de B01, B28, B77, B87. Exige D04.
- Supuestos de diseño D03, D04, D12. Reglas RN08, RN15, RN42.
- Aceptación · Con permiso y versión vigente se registra aprobador, fecha y versión. Se presenta sólo esa instantánea en la consulta pública.
- Límite · Un borrador posterior o una aprobación concurrente obsoleta no reemplaza lo ya publicado. Una referencia sin confirmar sigue oculta. Reevaluar RN08 al aprobar o mostrar. Rechazar u ocultar sigue posible ante fallo del motor.
- **Criterio S1** · R confirma la versión exacta. Rechazar faltantes al escribir con 422. Sin RN08 obligatorio responder 503, sin efectos comerciales.

### B30 · Reservar y liberar

**P0 · E05 · 25 h · USD 760 de equipo**

Como operador o responsable quiero reservar una oferta. Como responsable quiero liberarla con motivo sin alterar su visibilidad.

- Depende de B04, B29. Exige D05.
- Supuestos de diseño D01, D05. Reglas RN05, RN25.
- Aceptación · La reserva confirmada la retira de disponibles y mantiene el estado en su enlace. La liberación exige permiso y confirmación.
- Límite · Dos reservas simultáneas dejan un solo cambio. Liberar una oferta oculta no habilita su publicación.
- **Criterio S1** · R u O reservan. Excluir de disponibles. Sin vencimiento automático. Sólo R libera con motivo y la visibilidad previa se conserva.

### B31 · Cerrar y reofertar

**P0 · E05 · 25 h · USD 760 de equipo**

Como responsable quiero documentar un cierre compatible, con o sin reserva previa, y conservar su historial al reofertar.

- Depende de B03, B04, B30. Exige D05.
- Supuestos de diseño D01, D03, D05. Reglas RN25, RN26, RN27, RN40.
- Aceptación · La operación admite sólo su cierre compatible. El importe de venta es privado y opcional. La ausencia de monto sigue identificada.
- Límite · Un nuevo alquiler tiene otra referencia y enlace. La venta, importe y fecha permanecen en el registro anterior.
- **Criterio S1** · Ensayar cierre directo documentado por R sin inventar reserva. Si existe, consumirla. Separar monto privado de venta de precio público y reofertar con referencia nueva.

### B32 · Retirar la publicación

**P0 · E02 · 13 h · USD 390 de equipo**

Como editor autorizado quiero retirar una oferta para detener la difusión en los canales propios.

- Depende de B06, B27, B29. Exige D05.
- Supuestos de diseño D04, D05, D07. Reglas RN15, RN16, RN43.
- Aceptación · Retirar conserva el historial, bloquea enlaces de oferta y descargas nuevas y deja una respuesta neutra en la dirección anterior.
- Límite · Si el guardado es incierto se informa pendiente, se bloquea el reenvío y se consulta el estado antes de repetir.
- **Criterio S1** · Ocultar de inmediato ante riesgo. Resolver reserva antes de retirar. La baja local no cancela la verificación por canal.

## R09 · Catálogo y QR por referencia

Semanas 17–18 · 108 h · USD 3.337,23 con entorno. Desarrollo, QA y Producto aportan 70, 24 y 14 h respectivamente.

**Salida esperada** · Comprobar visibilidad por estado, filtros y QR. Mantener referencia sin redirigir una baja ni emitir nueva impresión comercial.

### B33 · Abrir una ficha con marca propia

**P1 · E04 · 28 h · USD 850 de equipo**

Como comprador quiero abrir el enlace sin cuenta para consultar el inmueble correcto desde mi teléfono.

- Depende de B14, B29, B30, B31, B32. Exige D05.
- Supuestos de diseño D03, D04, D05. Reglas RN14, RN16, RN19, RN20.
- Aceptación · Muestra marca, estado, precio con unidad, medidas, financiación informada, fotos y zona permitida. Consultar incluye la referencia y el contacto de la agencia.
- Límite · Un enlace reservado informa la reserva y uno retirado sólo la baja. Ninguno expone precio de cierre, coordenadas privadas ni otra oferta.
- **Criterio S1** · Mostrar ficha textual autorizada sin imágenes. Reserva visible indica «Reservada» sin acción de oferta. Oculta devuelve 404 y retirada 410.

### B34 · Filtrar el catálogo

**P1 · E04 · 28 h · USD 850 de equipo**

Como comprador quiero buscar por tipo, operación, zona, superficie y presupuesto para encontrar opciones comparables.

- Depende de B05, B20, B29, B30, B31, B32. Sin decisión directa adicional.
- Supuestos de diseño D04. Reglas RN17, RN30, RN32.
- Aceptación · «Más de 30 ha» excluye 30 y «hasta 30 ha» lo incluye. USD 100.000 incluye el campo de 50 ha a USD 2.000/ha.
- Límite · Un máximo numérico excluye precios incomparables. Si la selección desaparece al filtrar, no se puede compartir desde la selección anterior.
- **Criterio S1** · «Más de 50 ha» excluye 50. USD 100.000 incluye el total exacto. No usar terreno de 450 m² para superar 150 m² cubiertos si hay 120.

### B35 · Alternar entre mapa y lista

**P1 · E04 · 20 h · USD 620 de equipo**

Como visitante quiero ver el mismo conjunto en mapa y lista para continuar la búsqueda si falla el mapa.

- Depende de B22, B23, B34. Sin decisión directa adicional.
- Supuestos de diseño D04. Reglas RN10, RN12, RN17.
- Aceptación · Cambiar de vista conserva filtros y referencias. El mapa sólo sitúa resultados con geometría pública y explica cualquier omisión.
- Límite · Si falla el proveedor cartográfico, la lista confirmada y la ficha siguen accesibles. Si los datos fallan se informa indisponibilidad.
- **Criterio S1** · Conservar filtros entre mapa y lista. Nunca ubicar por acceso privado. Si falla el mapa mantener lista con datos fiables.

### B36 · Conservar QR e impresión existentes

**P1 · E04 · 11 h · USD 320 de equipo**

Como interesado quiero abrir una referencia impresa para comprobar si sigue disponible.

- Depende de B33. Exige D05.
- Supuestos de diseño D05. Reglas RN16, RN21.
- Aceptación · El QR de ficha existente abre su oferta. La impresión desde el navegador sólo usa información pública autorizada.
- Límite · Tras un retiro, el QR antiguo informa la baja y se impide generar una nueva impresión comercial. No se genera un PDF nuevo.
- **Criterio S1** · Impresión de navegador sólo desde oferta elegible. El QR no redirige a la reoferta. Una retirada bloquea una impresión comercial nueva.

### B89 · Demostrar acceso puntual y vigencia del QR

**P0 · E04 · 21 h · USD 640 de equipo**

Como visitante quiero abrir una ficha sin descargar la cartera completa.

- Depende de B33, B36, B84, B85. Sin decisión directa adicional.
- Supuestos de diseño D05. Reglas RN13, RN21, RN23.
- Aceptación · Obtener agencia y referencia por clave existente. Comparar planes, bytes y filas con dos tamaños de inventario. La lectura no agrega otras ofertas.
- Límite · Repetir con oculta, retirada, reservada y cerrada. Comprobar 404, 410 neutro o antecedente mínimo según corresponda. No devolver fotos revocadas.
- **Criterio S1** · Validar el enlace contra el primario por agencia y referencia. Comprobar retirada y vigencia con dos agencias.

## R10 · PostGIS, cupos y respuesta

Semanas 19–20 · 111 h · USD 3.452,23 con entorno. Desarrollo, QA y Producto aportan 74, 24 y 13 h respectivamente.

**Salida esperada** · Demostrar mapa, límites y vigencia entre dos dispositivos. Copiar o cancelar sin destinatario ni canal externo.

### B90 · Validar índices, paginado y costo espacial

**P0 · E04 · 32 h · USD 985 de equipo**

Como asesor quiero navegar por zonas sin descargar todos los inmuebles.

- Depende de B34, B35, B84. Sin decisión directa adicional.
- Supuestos de diseño D04. Reglas RN10, RN17, RN32.
- Aceptación · Probar GiST sobre geometría pública y consulta de ventana con ST_Intersects. Registrar planes y tiempos con agencias desiguales y filtros rurales.
- Límite · Con datos estables, página de 25 y límite de 100 sin huecos ni repetidos. Cursor ajeno o filtros alterados dan 400. Descartar respuestas de movimientos anteriores.
- **Criterio S1** · Filtrar geometría pública y comparar superficie y precio antes de redondear. Mantener paginación coherente sin exponer el punto privado.

### B91 · Controlar presión por agencia y ruta

**P0 · ET · 27 h · USD 825 de equipo**

Como responsable quiero que la actividad de otra agencia no impida retirar una oferta.

- Depende de B17, B84, B89, B90. Sin decisión directa adicional.
- Supuestos de diseño D02, D08. Reglas RN05, RN46, RN47.
- Aceptación · Limitar solicitudes y tareas caras por agencia y operación en la API. Usar NGINX para control grueso. Una cuota superada produce 429 y referencia de reintento.
- Límite · Saturar mapas y cargas en A. Probar consultas y baja en B y retiro en A con capacidad separada. Una dependencia obligatoria caída da 503.
- **Criterio S1** · Una agencia saturada no agota el margen para bloquear una oferta ni impide operar a la otra. Conservar evidencia del ensayo.

### B37 · Armar la respuesta

**P1 · E04 · 27 h · USD 830 de equipo**

Como vendedor quiero comprobar texto y enlace para preparar una respuesta sin destinatario ni envío.

- Depende de B07, B33, B34. Exige D05.
- Supuestos de diseño D06, D05, D10. Reglas RN01, RN20, RN22, RN24.
- Aceptación · La vista previa incluye referencia, operación, estado, precio con unidad, zona permitida y enlace. Revisar y copiar o cancelar. Sólo se puede adaptar el saludo genérico de forma local.
- Límite · No aceptar pedidos ni destinatarios. Copiar sólo texto y enlace vigentes tras B38. Cancelar no genera actividad de contacto. Sin apertura de canales ni envío.
- **Criterio S1** · Revisar referencia, estado, operación, zona permitida, precio y base o consulta expresa, y enlace. Sin pedido ni destinatario.

### B38 · Comprobar vigencia al salir

**P0 · E04 · 25 h · USD 755 de equipo**

Como vendedor quiero verificar la oferta antes de copiar para descartar una respuesta desactualizada.

- Depende de B30, B31, B32, B37, B89, B91. Sin decisión directa adicional.
- Supuestos de diseño D05, D10. Reglas RN16, RN23, RN24.
- Aceptación · Reservar, retirar o cambiar el precio desde el segundo teléfono. Antes de copiar se rechaza la versión anterior. La apertura de WhatsApp está fuera del ensayo.
- Límite · Si los datos no se pueden verificar, detener. Cambio de versión exige nueva revisión. No generar entrega, contacto ni seguimiento. Rechazar todo pedido recibido por una vía excluida.
- **Criterio S1** · Releer en el primario antes de copiar. Si cambia versión, disponibilidad o permiso, impedir la salida. Cancelar sin texto, entrega ni apertura externa.

## R11 · Prueba comercial y restauración

Semanas 21–22 · 110 h · USD 3.387,23 con entorno. Desarrollo, QA y Producto aportan 70, 24 y 16 h respectivamente.

**Salida esperada** · Probar tres ejemplos, comparar RN08 en sombra, medir restauración y preparar guía por canal. No atribuir resultados a la muestra final.

### B39 · Demostrar el circuito comercial

**P1 · E04 · 22 h · USD 645 de equipo**

Como responsable de Romero quiero probar un campo, una casa y un lote para revisar el flujo de punta a punta.

- Depende de B35, B36, B38, B90. Sin decisión directa adicional.
- Supuestos de diseño D05, D10. Reglas RN01, RN02, RN23.
- Aceptación · En dos teléfonos de ensayo se recorre alta, aprobación, búsqueda, respuesta y reserva con tres casos anónimos y dos agencias.
- Límite · Tras retirar, se reabre el enlace y se prueba la descarga anterior. Cualquier filtración o estado incorrecto bloquea la aceptación.
- **Criterio S1** · Recorrer campo, casa y lote individual en dos teléfonos. Los tres ejemplos no cuentan automáticamente como los doce pares de B63.

### B81 · Revalidar trabajos y cambios de versión

**P0 · ET · 18 h · USD 550 de equipo**

Como responsable del piloto quiero revalidar trabajos y cambios de versión para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Depende de B78, B87, B88. Sin decisión directa adicional.
- Supuestos de diseño D08, D12. Reglas RN08, RN23, RN48.
- Aceptación · Congelar una copia, revocar el permiso o cambiar la versión y reanudar. El intento antiguo no confirma. Una decisión RN08 anterior no habilita una nueva revisión.
- Límite · Probar caída de ZEN y vuelta atrás. Se bloquea sólo la acción dependiente. Retirar, ocultar y reservar siguen disponibles al integrar el circuito en B55 y B57.
- **Criterio S1** · Un intento vencido o una política antigua no puede validar una revisión nueva. Probar la denegación y las salidas independientes.

### B82 · Comparar resultados en modo sombra

**P0 · ET · 15 h · USD 460 de equipo**

Como responsable del piloto quiero comparar resultados en modo sombra para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Depende de B81, B29. Sin decisión directa adicional.
- Supuestos de diseño D04, D12. Reglas RN08, RN42, RN47.
- Aceptación · Contrastar los faltantes de RN08 con los casos acordados por agencia, tipo y versión, sin publicar ni generar avisos. Registrar discrepancias y duración.
- Límite · Clasificar y resolver cada discrepancia bloqueante y entregar evidencia para D12. Las pruebas integradas se repiten en B55 y B57.
- **Criterio S1** · Comparar en sombra los nueve escenarios por agencia sin escribir actividad de negocio. Registrar versión, diferencia, causa y resolución para D12.

### B48 · Recuperar tareas sin repetir efectos

**P0 · ET · 16 h · USD 480 de equipo**

Como responsable del piloto quiero recuperar tareas sin repetir efectos para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Depende de B87, B88, B81. Sin decisión directa adicional.
- Supuestos de diseño D08. Reglas RN48.
- Aceptación · Interrumpir, expirar y reclamar dos veces una copia. Sólo queda un efecto válido por clave y ningún intento vencido confirma.
- Límite · Agotados los reintentos, la tarea queda visible para conciliación y no se informa éxito. No se envían mensajes automáticos.
- **Criterio S1** · Reclamar tras vencimiento y conservar un solo efecto válido. Dejar a conciliación los resultados inciertos, sin crear otra intención.

### B54 · Restaurar base y archivos

**P0 · ET · 29 h · USD 895 de equipo**

Como operador técnico quiero recuperar una copia en aislamiento para medir la pérdida real antes del piloto.

- Depende de B12, B27, B31, B48, B86, B87. Exige D08.
- Supuestos de diseño D08. Reglas RN48, RN49.
- Aceptación · Se restauran base, versiones de objetos y permisos. Se cotejan conteos, importes, referencias y archivos privados por agencia.
- Límite · Se anotan punto recuperado, duración y faltantes. Una diferencia sin explicar o una meta incumplida impide usar datos reales.
- **Criterio S1** · Acordar umbrales antes de aceptar el ensayo. Restaurar base y versiones de objetos aisladas. Medir pérdida y tiempo, cotejar permisos y diferencias.

### B60a · Preparar guía y planilla de control

**P1 · E09 · 10 h · USD 300 de equipo**

Como responsable del piloto quiero preparar guía y planilla de control para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Depende de B39, B48. Exige D07.
- Supuestos de diseño D07, D08. Reglas RN03, RN43, RN45.
- Aceptación · Acordar con D07 quién conserva la planilla, verifica cada canal externo y documenta la baja. Identificar responsable y tiempo de revisión.
- Límite · Sin responsable no se usa el canal. Preparar registro de tiempos, soporte y vuelta atrás.
- **Criterio S1** · Fijar fuente y por cada canal titular, suplente, plazo, horario, escalamiento y constancia de baja. Bloquear el canal sin responsable.

## R12 · Fallas, alertas y recuperación

Semanas 23–24 · 111 h · USD 3.422,23 con entorno. Desarrollo, QA y Producto aportan 72, 26 y 13 h respectivamente.

**Salida esperada** · Recuperar datos, objetos, trabajos, permisos y reglas. Si faltan objetivos D08 ratificados o hay divergencia no aceptar B94.

### B55 · Simular fallos parciales

**P0 · ET · 29 h · USD 870 de equipo**

Como operador quiero distinguir un fallo de un guardado incierto para no repetir una venta.

- Depende de B11, B15, B35, B38, B48, B82, B84, B85, B91. Exige D08.
- Supuestos de diseño D08. Reglas RN16, RN47, RN48.
- Aceptación · En pruebas se interrumpe mapa, autenticación, API y respuesta de escritura. La lista sólo sigue si dispone de datos comprobables.
- Límite · Los registros correlacionan la petición sin datos privados. Se avisa al responsable y se concilia antes de reintentar un resultado incierto. Una falla de ZEN sólo detiene las decisiones que lo necesitan.
- **Criterio S1** · Cronometrar retorno manual y recuperación. Una reserva incierta se consulta por ET_01 antes de repetir con igual clave. Sin confirmación no ofrecer.

### B92 · Crear paneles y alertas operativas

**P0 · ET · 24 h · USD 730 de equipo**

Como guardia quiero detectar y diagnosticar demoras sin leer datos de clientes.

- Depende de B48, B55, B85, B87. Sin decisión directa adicional.
- Supuestos de diseño D02, D06, D08. Reglas RN03, RN47, RN48.
- Aceptación · Con Prometheus y Grafana visualizar p95, p99, errores, espera del pool, profundidad y edad de cola, intentos, retraso de réplica si existe y versión de ZEN.
- Límite · Provocar demora y fallo de exportación. Adjuntar alerta con responsable, procedimiento, tiempos y evidencia de normalización. Excluir datos personales y etiquetas ilimitadas.
- **Criterio S1** · Demostrar alerta, asignación, escalamiento y normalización sin información personal. Contrastar las mediciones con las metas acordadas.

### B93 · Ensayar saturación y recuperación de colas

**P0 · ET · 30 h · USD 915 de equipo**

Como responsable del piloto quiero ensayar saturación y recuperación de colas para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Depende de B48, B55, B87, B88, B91. Sin decisión directa adicional.
- Supuestos de diseño D07, D08. Reglas RN43, RN48, RN49.
- Aceptación · Saturar con imágenes sintéticas de dos agencias, pausar un consumidor y reanudar tras el vencimiento. Un intento antiguo no confirma. Verificar una copia válida por clave.
- Límite · Forzar respuesta incierta del almacén y conciliar antes de repetir. Verificar que una revocación impide servir la copia y que siguen funcionando retiros y operaciones de la otra agencia.
- **Criterio S1** · Bajo saturación comprobar revocación y baja. No aceptar confirmaciones de trabajos vencidos ni dos copias válidas.

### B94 · Verificar una recuperación integral del piloto

**P0 · ET · 28 h · USD 850 de equipo**

Como titular quiero comprobar que datos, objetos y decisiones pertenecen a la misma versión recuperada.

- Depende de B54, B78, B82, B92, B93. Exige D08.
- Supuestos de diseño D08, D12. Reglas RN47, RN48, RN49.
- Aceptación · Sobre la restauración de ensayo de B54, recuperar manifiesto JDM, conciliar trabajos y comprobar permisos, imágenes, referencias y versiones por agencia.
- Límite · Verificar ausencia de datos obsoletos sin caché, medir puntos y tiempos de recuperación y registrar faltantes. Cualquier diferencia sin explicar bloquea B57.
- **Criterio S1** · Restaurar base, fotos, permisos, cola y lote RN08 compatibles. Medir contra D08. Ninguna baja se reactiva. Sin metas o con diferencias pendientes no cerrar B57.

## R13 · Transición, regresión y permiso

Semanas 25–26 · 116 h · USD 3.552,23 con entorno. Desarrollo, QA y Producto aportan 72, 25 y 19 h respectivamente.

**Salida esperada** · B56, B60b, B57 y B59 en orden. Verificar D08 y D12 para B59. Acordar D10 antes de las dos firmas D17. B61 confirma el permiso real.

### B56 · Ensayar la transición del inventario

**P1 · E02 · 25 h · USD 760 de equipo**

Como responsable del piloto quiero ensayar la transición del inventario para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Depende de B01, B29, B39, B54. Sin decisión directa adicional.
- Supuestos de diseño D01, D07. Reglas RN15, RN45.
- Aceptación · Conciliar en aislamiento las once referencias, sus fuentes, importes, permisos, fotos, estados y responsables con la planilla. No migrar personas ni búsquedas.
- Límite · Probar vuelta a la fuente anterior, mantener ocultas las dudas y registrar las bajas para impedir reactivar retiradas.
- **Criterio S1** · Conciliar once referencias con la fuente verificada y preservar bajas. No copiar datos de compradores. Producir el inventario de prueba para B60b.

### B60b · Ensayar operación y vuelta al circuito manual

**P1 · E09 · 12 h · USD 370 de equipo**

Como responsable del piloto quiero ensayar operación y vuelta al circuito manual para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Depende de B56, B60a. Exige D07.
- Supuestos de diseño D07, D08, D17. Reglas RN03, RN43, RN45.
- Aceptación · Un operador repite alta, cambio y baja en ensayo. Anotar tiempos separados de Romero y Coevo y constancia de los canales externos aplicables.
- Límite · Verificar escalamiento, horario y retorno al proceso manual. Sin constancia, dejar pendiente. No conectar portales.
- **Criterio S1** · Tras B56 repetir alta, cambio, baja y retorno en dos canales simulados. Un comprobante faltante queda pendiente. Adjuntar AC3 antes de B57.

### B57 · Regresión del piloto de respuestas

**P0 · ET · 29 h · USD 870 de equipo**

Como responsable del piloto quiero regresión del piloto de respuestas para validar el circuito de respuesta sin habilitar las funciones diferidas.

- Depende de B17, B39, B48, B54, B55, B82, B92, B93, B94, B60b. Sin decisión directa adicional.
- Supuestos de diseño D07, D08, D12, D17. Reglas RN47, RN48.
- Aceptación · Repetir los ocho críticos, los criterios aplicables de A01–A10 y las 37 comprobaciones del piloto, incluida AC3 tras B60b, con dos agencias y dos teléfonos.
- Límite · Bloquear precio incorrecto, retiro obsoleto, exposición privada, falta de aislamiento, reintentos duplicados y caminos diferidos accesibles. No declarar aprobados A11–A14.
- **Criterio S1** · Repetir ocho críticos, A01–A10 acotados y 37 pruebas sobre la misma candidata. Incluir AC3, recuperación y casos RN08 por agencia. Conservar incidentes.

### B59 · Aceptar la candidata del piloto acotado

**P0 · ET · 31 h · USD 940 de equipo**

Como responsable de calidad quiero cerrar incidencias y repetir el ensayo para decidir si se habilita el piloto.

- Depende de B56, B57, B82, B94. Exige D08, D12.
- Supuestos de diseño D08, D12, D17. Reglas RN08, RN47, RN48.
- Aceptación · Repetir tras el último cambio en la versión candidata. Cada defecto bloqueante está corregido o aislado y verificado. Adjuntar evidencia B57, mismos lotes por réplica y retorno probado.
- Límite · Si quedan fallos críticos, la versión no se habilita aunque finalice el sprint. Se identifica quién puede detenerla y cómo revertirla. Comprobar D12 y que cada réplica use el mismo lote. Ensayar la vuelta atrás.
- **Criterio S1** · Exigir evidencia de D08 y D12, misma candidata y lote por agencia, restauración y retorno. Un cambio posterior exige volver a verificar antes de D17.

### B61 · Autorizar el ensayo con Romero

**P1 · ET · 19 h · USD 555 de equipo**

Como responsable de producto quiero acordar las pruebas para comparar el nuevo flujo con el actual.

- Depende de B39, B56, B59, B60b. Exige D08, D10, D17.
- Supuestos de diseño D08, D10, D17. Reglas RN02, RN03, RN47, RN50.
- Aceptación · Antes de la firma D17, dejar en D10 los doce casos anónimos, cuatro por tipo, los criterios, orden y cronometraje. Antes del inicio comprobar versión, soporte, guía y autorización.
- Límite · Sin autorización expresa de alcance y soporte, detener. Prohibir datos de contactos y envíos reales. El piloto no equivale a una autorización de tráfico.
- **Criterio S1** · Verificar muestra D10 ya acordada, B59, B60b y dos conformidades D17 vigentes. Registrar versión, ventana, soporte y quién detiene. Sin permiso bloquear B63.

## R14 · Prueba con Romero

Semanas 27–28 · 43 h · USD 1.277,23 con entorno. Desarrollo, QA y Producto aportan 20, 11 y 12 h respectivamente.

**Salida esperada** · Sólo tras B61. Comparar doce pares en diez días hábiles y evaluar B64 tras el corte. Si faltan pares, documentar y extender o interrumpir.

### B63 · Comparar doce respuestas

**P1 · E04 · 25 h · USD 710 de equipo**

Como responsable de Romero quiero comparar resultados equivalentes para comprobar el ahorro de tiempo.

- Depende de B61. Exige D10.
- Supuestos de diseño D06, D05, D10, D17. Reglas RN01, RN02, RN03, RN47.
- Aceptación · Comparar doce pares durante diez días hábiles. Registrar inicio, fin, fallos, repeticiones, tiempo de ambos equipos e incidentes por cada intento sin datos de clientes.
- Límite · Calcular medianas sobre los mismos pares válidos. Si faltan, registrar exclusiones y extender sin borrar intentos. Sin evidencia suficiente, B64 queda pendiente.
- **Criterio S1** · Diez días y doce pares. Alternar inicio, medir hasta corregir, preservar errores y minutos por equipo. Sustituir ambos lados si cambia el caso. Detener ante incidente crítico.

### B64 · Decidir la continuidad

**P1 · E09 · 18 h · USD 510 de equipo**

Como responsable de producto quiero conocer el costo y la disposición a pagar para decidir si conviene ampliar el servicio.

- Depende de B63, B60b. Exige D10.
- Supuestos de diseño D06, D07, D10. Reglas RN02, RN03, RN41, RN47.
- Aceptación · Tras el cierre de los diez días y de la muestra, comparar mediana, fallos y minutos activos totales por equipo. Registrar disposición de pago separada para alta, abono y soporte.
- Límite · Se registra avanzar, ajustar o detener, con evidencia y responsable. Una opinión favorable sola no habilita producción.
- **Criterio S1** · Tras el corte, comparar reducción propuesta del 30 %, errores y minutos totales. Consultar pago de alta, abono y soporte por separado. Registrar decisión y retiro de material según D06.

