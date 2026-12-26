# Cuestionario de facilitación · Romero y Coevo

[Guía de trabajo](Guia.md) · [Preguntas sin recomendaciones](Preguntas-Romero.md) · [Todos los impactos](Impactos-162.csv)

Las recomendaciones son propuestas. Ante otra respuesta, registrar la condición y el resultado, identificar las reglas y tareas que se revisarían, y dejar el impacto abierto hasta validarlo. Si falta acuerdo, registrar responsable, fecha y bloqueo. No ejecutar cambios desde esta guía.

## D01 · Cartera, importes y cierres

**R01 · Producto y Romero · páginas 3–4**

Romero elige la fuente que manda y quién confirma cada operación. Producto registra las excepciones.

**Tareas vinculadas en el plan** B01 R01, B03 R01, B04 R01.

**Evidencia para el acta** · Matriz de las once referencias con fuente, fecha, vigencia, autorización y motivo de ocultación. Adjuntar ejemplos de lectura y cierre.

**Si falta acuerdo** · B09 queda pendiente si alguna contradicción permite ofrecer una ficha o alterar un cierre.

### D01-01 · ¿Qué evidencia alcanza para dar por vigente cada una de las once referencias?

El campo de 188 ha tiene datos contradictorios. Un asesor recuerda que sigue en venta.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Confiar en el recuerdo | RN15 y RN16 impiden difundir sin respaldo. | B01 deja la ficha oculta. B09 exige probarlo. | B01 R01, B09 R02 |
| B · Validar cada referencia | RN15 exige fuente, permiso y versión. RN45 concilia las once. | B01 registra la decisión y B56 vuelve a cotejarla. | B01 R01, B56 R13 |
| C · Excluir la ficha dudosa | RN16 bloquea la oferta hasta aclararla. | B01 conserva el motivo. B56 la cuenta entre las once, sin publicarla. | B01 R01, B56 R13 |

**Recomiendo B** · Permite verificar cada oferta por separado sin frenar la revisión de las demás.

**Registrar** · Fuente válida, quién confirma y fecha de revisión.

### D01-02 · ¿Cómo se confirma el importe si cambia la puntuación?

El acta dice USD 12.500,00. Otro archivo indica 12.500 sin convención identificada.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Confirmar la lectura local | RN27 interpreta 12.500,00 como 12500,00 y exige revisar las dudas. | B03 prueba ambos valores. B31 verifica el cierre guardado. | B03 R01, B31 R08 |
| B · Aceptar dos convenciones | RN27 requeriría identificar la convención sin adivinarla. | Revisar B03 y B20. Estimar un selector si se pide. | B03 R01, B20 R05 |
| C · Resolver fuera del sistema | RN27 deja el importe dudoso sin confirmar. RN40 distingue faltante de cero. | B03 registra el cotejo. B31 sólo guarda el monto validado. | B03 R01, B31 R08 |

**Recomiendo A** · Mostrar el valor interpretado evita cambiar el monto por un error de formato.

**Registrar** · Formato aceptado y dos ejemplos que deban rechazarse.

### D01-03 · ¿Qué hecho permite reservar y quién puede confirmar el cierre?

Un operador recibe un acuerdo verbal. El responsable tiene el comprobante. Ambos usan teléfonos distintos.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Sólo el responsable reserva y cierra | RN05 restringiría la reserva que hoy también admite al operador. | Revisar B04, B13, B16 y B30. Repetir PR05. | B04 R01, B13 R03, B16 R04, B30 R08 |
| B · Operador o responsable reserva, responsable cierra | RN25 bloquea al confirmar. RN26 limita el cierre y su monto privado. | B04 y B30 prueban concurrencia. B31 controla el rol. | B04 R01, B30 R08, B31 R08 |
| C · El operador también cierra | RN05 y RN26 requieren ampliar permisos. Hoy se deniega. | Reabrir B13, B16 y B31 antes de cambiar la API. | B13 R03, B16 R04, B31 R08 |

**Recomiendo B** · Separa el bloqueo comercial rápido del cierre y de la consulta del importe privado.

**Registrar** · Hecho que dispara reserva, roles y comprobante de cierre.

### D01-04 · ¿Qué hacemos si el inmueble vendido vuelve como alquiler?

La venta de C-01 ya cerró. Una semana después se pide alquilar la misma casa.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Crear otra oferta | RN13 y RN26 conservan el inmueble y separan negocio e historial. | B04 impide conversión directa. B31 y PR07 verifican la reoferta. | B04 R01, B31 R08 |
| B · Editar la venta cerrada | RN25 y RN40 impiden sobrescribir el hecho histórico. | B04 debe rechazarlo. Si fue error de carga, revisar B31 con motivo. | B04 R01, B31 R08 |
| C · No reofertar todavía | RN16 mantiene la baja. RN26 conserva el monto privado. | B31 sigue disponible para después. B56 documenta la espera. | B31 R08, B56 R13 |

**Recomiendo A** · Otra referencia evita que el enlace viejo parezca ofrecer el nuevo negocio.

**Registrar** · Referencia nueva, responsable y procedimiento de rectificación.

**Pruebas relacionadas para revisar con el equipo**

| ID | Prueba | Resultado exigido en R14 |
| --- | --- | --- |
| PR05 | Dos reservas | Dos reservas simultáneas. Una sola reserva y evento, el segundo intento recibe 409. Verificar sin panel comercial. |
| PR07 | Nueva oferta e historial | Reofertar con otra referencia. Conservar el cierre y el importe exacto, privado mediante E05_06. El informe mensual queda pendiente. |
| PR11 | Precio por hectárea | Comprobar 50 ha por USD 2.000/ha en mapa y lista. Se excluye con tope 5.000 y entra con 100.000. Las sugerencias esperan. |
| AC3 | Planilla y canal manual | Cruzar once referencias, responsable, momento, baja y constancia por canal. Un canal sin prueba queda pendiente. Ensayar retorno sin reactivar ofertas. |

## D02 · Entorno y protección del ensayo

**R01 · Responsable técnico · páginas 5–6**

Romero identifica qué información debe quedar afuera. El responsable técnico autoriza el entorno y demuestra el aislamiento.

**Tareas vinculadas en el plan** B02 R01, B08 R01, B10 R02, B12 R02, B83 R03, B84 R03, B85 R03, B75 R06, B86 R07.

**Evidencia para el acta** · Acta técnica de alcance, datos sintéticos, mapa de prueba, restauración y comprobantes de contención, despliegue y reversión.

**Si falta acuerdo** · Sin contención verificada en B09, no iniciar B10. Un permiso comercial no autoriza cambios técnicos sensibles.

### D02-01 · ¿Qué información autorizan a reproducir en el entorno técnico?

Para repetir un error alcanza una oferta ficticia con importe y geometría conocidos.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Datos inventados de prueba | RN06 y RN45 separan la muestra de las fuentes operativas. | B02 aísla ejemplos. B12 carga datos controlados. | B02 R01, B12 R02 |
| B · Extracto acotado | RN45 exige revisar fuente, derechos y ausencia de personas. No sustituye la base sintética. | B02 mantiene el aislamiento. Revisar D06 antes de B56. | B02 R01, B56 R13 |
| C · Copia íntegra del negocio | RN28 y RN45 excluyen contactos y pedidos. La solicitud excede el ensayo. | Detener esa copia en B02. Redefinir datos antes de B12. | B02 R01, B12 R02 |

**Recomiendo A** · Un conjunto sintético permite repetir la prueba sin copiar la cartera real completa.

**Registrar** · Catálogo de datos admitidos, exclusiones y aprobación técnica.

### D02-02 · ¿Qué ubicación podemos usar para demostrar que una entrada es privada?

El contorno de un campo está a 800 m del portón. Se modifica el dibujo.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Un único punto para todo | RN10 y RN38 no se pueden comprobar con ese ejemplo. | B08 necesita otra muestra antes de dar por probado el acceso. | B08 R01 |
| B · Puntos ficticios separados | RN10 distingue las capas. RN38 conserva el destino al editar. | B08 compara antes y después. B22 y B23 repiten con PR08. | B08 R01, B22 R05, B23 R05 |
| C · Entrada real sin permiso | RN12 impide indicar el acceso. RN49 obliga a eliminar ubicación de las copias. | B08 sustituye la muestra. B27 verifica los metadatos. | B08 R01, B27 R07 |

**Recomiendo B** · Con dos puntos distintos se puede comprobar que la edición no mueve el acceso.

**Registrar** · Par de ubicaciones de prueba, precisión y resultado esperado.

### D02-03 · ¿Qué debe demostrar Coevo antes de levantar los servicios y cambiar datos de prueba?

Una migración se interrumpe después de crear parte del esquema.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Verificar y ensayar antes | RN47 exige evidencia de los ocho críticos. RN48 exige conciliación. | B09 precede a B10. B12 prueba interrupción y recuperación. | B09 R02, B10 R02, B12 R02 |
| B · Sólo mostrar que arranca | RN46 exige servicios separados. El arranque no prueba RN48. | B10 verifica disponibilidad. B12 continúa pendiente. | B10 R02, B12 R02 |
| C · No permitir cambios aún | RN47 conserva el bloqueo de actuaciones sensibles. | Documentar el límite en B09 y replanificar B10 y B12. | B09 R02, B10 R02, B12 R02 |

**Recomiendo A** · La recuperación ensayada da una salida verificable si se interrumpe el cambio.

**Registrar** · Autorizante técnico, versión, copia de prueba y registro de restauración.

### D02-04 · ¿Qué evidencia necesita el responsable técnico para autorizar una versión?

Una réplica tiene otras reglas y al aumentar la carga faltan conexiones para retirar una oferta.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Sólo una demostración comercial | RN47 no queda demostrada y RN46 sigue pendiente. | B83, B84 y B85 requieren pruebas técnicas. | B83 R03, B84 R03, B85 R03 |
| B · Entrega reversible y medible | RN46 separa servicios. RN47 exige versiones compatibles y trazas sin datos privados. | B83 prueba reversión, B84 reserva capacidad, B85 mide y B75 compara RN08. | B83 R03, B84 R03, B85 R03, B75 R06 |
| C · Exigir continuidad distribuida ya | RN50 sitúa la habilitación productiva fuera del ensayo. | Conservar B83 y B86. Estimar la etapa distribuida y D18 aparte. | B83 R03, B86 R07 |

**Recomiendo B** · Una versión debe poder retirarse sin perder la capacidad de frenar una publicación.

**Registrar** · Versión de servicios y reglas, cupos, alertas y responsable de revertir.

**Pruebas relacionadas para revisar con el equipo**

| ID | Prueba | Resultado exigido en R14 |
| --- | --- | --- |
| PR08 | Acceso privado | El destino original permanece intacto. El comprador sólo recibe el punto público. La foto depurada no lleva coordenadas. |
| PR33 | Entrega defectuosa | El tráfico se mantiene en la versión sana y se documenta reversión |
| PR34 | Reutilización de conexión | El recurso de A es denegado. B conserva su propia vista y sus límites |
| PR36 | Original y copia | El original nunca se publica. Los huérfanos se identifican y no se duplican copias |
| PR43 | Agencia saturada | Se controla el exceso con 429. La capacidad reservada permite las escrituras habilitadas y la lectura en B |
| PR46 | Restauración conjunta | Recuperar SQL, objetos y ZEN. Verificar permisos, ofertas, trabajos y copias revocadas. Repetir con avisos al activar E06. |

## D03 · Agencia, marca y permisos

**R03 · Romero y Coevo · páginas 7–8**

Romero propone los responsables comerciales. Coevo documenta la matriz y valida el acceso con dos agencias de ensayo.

**Tareas vinculadas en el plan** B13 R03, B14 R04, B15 R04, B16 R04.

**Evidencia para el acta** · Matriz firmada por acción y rol, identidad visual y canal institucional de ensayo, autorización para implementar acceso y prueba de revocación.

**Si falta acuerdo** · Mientras una atribución no esté acordada permanece denegada. Sin autorización de acceso, B15 y B16 no pueden darse por aceptados.

### D03-01 · ¿Qué nombre, dirección del catálogo y canal identifican a la agencia de ensayo?

Dos agencias tienen la referencia C-01. Una ficha se abre desde un QR antiguo.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Marca autorizada y canal de ensayo | RN04 separa agencias. RN20 permite el contacto institucional de prueba. | B14 configura ambas agencias. B33 comprueba la marca. | B14 R04, B33 R09 |
| B · Marca ficticia diferenciada | RN04 conserva la identidad única. RN20 limita el canal al ensayo. | B14 documenta el alias. No cerrar el aspecto de marca en B33 sin aprobación. | B14 R04, B33 R09 |
| C · Usar la cuenta de un comprador | RN20 y RN28 excluyen datos de compradores. | B13 descarta el dato. B14 queda pendiente de canal apto. | B13 R03, B14 R04 |

**Recomiendo A** · Una dirección propia permite comprobar que el enlace llega a la agencia correcta.

**Registrar** · Nombre, identificador de prueba, marca autorizada y canal sin destinatarios.

### D03-02 · ¿Cuándo puede entrar alguien invitado por la agencia?

Aceptó la invitación y se identificó con Clerk. El responsable todavía no activó su vínculo.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Con aceptar la invitación | RN06 exige además sesión verificable y vínculo activo. | B15 debe denegar. B17 prueba invitación no activada. | B15 R04, B17 R04 |
| B · Al activar el vínculo correcto | RN04, RN05 y RN06 exigen agencia, identidad y permiso local por acción. | B13 registra autorización. B15 y B16 verifican acceso y revocación. | B13 R03, B15 R04, B16 R04 |
| C · Con una cuenta compartida | RN05 y RN42 perderían atribución individual. | B13 pide identidades separadas. B15 no habilita la cuenta común. | B13 R03, B15 R04 |

**Recomiendo B** · Identificar a una persona no decide en qué inmobiliaria puede trabajar.

**Registrar** · Quién activa, quién revoca y quién autoriza implementar el acceso.

### D03-03 · ¿Qué puede hacer el asesor y qué se reserva a la persona responsable?

Un operador cargó fotos y desea aprobar su propia ficha para salir rápido.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Operador prepara, responsable decide | RN05 y RN15 reservan aprobación y retiro al responsable. RN25 admite reserva del operador. | B13 fija roles. B16, B29 y B31 prueban la separación. | B13 R03, B16 R04, B29 R08, B31 R08 |
| B · Todos aprueban y cierran | RN05 y RN26 cambiarían permisos e importes privados. Hoy se rechaza. | Revisar B13, B16 y B31 junto con D01 y D04. | B13 R03, B16 R04, B31 R08 |
| C · Dos aprobadores obligatorios | RN15 necesitaría dos conformidades por versión. | Reestimar B16 y B29, modelo y pruebas de concurrencia. | B16 R04, B29 R08 |

**Recomiendo A** · La aprobación identificada permite saber quién autorizó cada versión.

**Registrar** · Matriz de alta, revisión, aprobación, reserva, retiro, cierre y lectura del importe.

### D03-04 · ¿Qué acceso necesita soporte y quién reemplaza al último responsable?

Soporte ayuda a cargar una foto en la agencia A. La agencia B usa la misma referencia.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Sin acceso de soporte | RN05 deniega la intervención directa. RN03 exige cubrirla internamente. | B13 asigna tareas a Romero. B16 prueba la denegación. | B13 R03, B16 R04 |
| B · Soporte asignado con límites | RN05 restringe soporte a su agencia. RN15 mantiene la aprobación en el responsable. | B16 y B17 prueban revocación y PR02 protege al último responsable. | B16 R04, B17 R04 |
| C · Acceso general por trabajar en Coevo | RN04 y RN05 prohíben permisos comerciales implícitos. | B16 bloquea el acceso. PR01 en B17 demuestra el aislamiento. | B16 R04, B17 R04 |

**Recomiendo B** · Una asignación por agencia limita la intervención y deja una persona a cargo.

**Registrar** · Asignación, tareas permitidas, suplente y fecha de revisión del acceso.

**Pruebas relacionadas para revisar con el equipo**

| ID | Prueba | Resultado exigido en R14 |
| --- | --- | --- |
| PR01 | Revocación con dos agencias | En A se deniega la siguiente petición y se conserva el historial. En B la cuenta puede continuar con su propio perfil. |
| PR02 | Último responsable | Una transacción se rechaza. La agencia conserva al menos una persona habilitada para administrarla. |
| PR20 | Política aislada | Se deniega la consulta en A. B sólo usa su lote asignado. |
| PR34 | Reutilización de conexión | El recurso de A es denegado. B conserva su propia vista y sus límites |
| AC1 | Acceso a funciones aplazadas | Probar accesos directos y tareas de seguimiento, importación, avisos y video. No se aceptan, ni se guardan contactos ni se envían mensajes. |

## D06 · Muestra, uso y custodia

**R03 · Romero y Coevo · páginas 9–10**

Romero y Coevo acuerdan qué casos pueden usarse, para qué y hasta cuándo. El CRM queda para otra decisión posterior.

**Tareas vinculadas en el plan** B13 R03.

**Evidencia para el acta** · Inventario de campos permitidos, finalidad, custodio, acceso, fecha de eliminación y método de verificación de la baja del material.

**Si falta acuerdo** · Sin acuerdo, limitar B13 a ensayos internos sintéticos. No incorporar consultas identificadas ni recopilar nuevos contactos.

### D06-01 · ¿Qué puede quedar de una consulta para repetirla sin identificar al comprador?

Un mensaje contiene nombre, teléfono, presupuesto y una referencia familiar que permite reconocerlo.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Caso reconstruido sin identidad | RN02 mide un caso anónimo. RN28 y RN29 impiden guardar comprador y pedido. | B13 aprueba el ejemplo. B63 usa un código sin datos personales. | B13 R03, B63 R14 |
| B · Transcripción recortada | RN28 exige retirar identificadores también indirectos. RN07 excluye pegar texto en la oferta. | B13 revisa y reescribe fuera del producto. Si hay dudas, reemplazar en B63. | B13 R03, B63 R14 |
| C · Chat o captura original | RN28 y RN44 excluyen el ingreso de compradores y formularios. | B13 rechaza esa fuente. B17 y AC1 comprueban exclusión. | B13 R03, B17 R04 |

**Recomiendo A** · Recrear la necesidad comercial evita conservar texto, números o combinaciones identificables.

**Registrar** · Listado de campos admitidos y un ejemplo depurado.

### D06-02 · ¿Para qué se pueden utilizar los casos una vez seleccionados?

Tras comparar los tiempos, un asesor propone guardar la consulta para avisar si baja el precio.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Sólo formación interna | RN02 limita el uso a lo autorizado. No hay medición comercial válida con esa muestra. | B13 documenta el límite. B61 necesita otra muestra aprobada. | B13 R03, B61 R13 |
| B · Comparación acordada con Romero | RN02 registra tiempos. RN31 y RN33 permanecen apagadas. | B13 define el uso. B63 compara y B64 evalúa sin avisos. | B13 R03, B63 R14, B64 R14 |
| C · Seguimiento posterior | RN28, RN29 y RN33 exigirían otro acuerdo y control de baja. | Reabrir D06 completa y estimar B41, B42, B44 y B80 fuera del piloto. | B41 diferida, B42 diferida, B44 diferida, B80 diferida |

**Recomiendo B** · Un permiso para medir no acredita autorización para recontactar.

**Registrar** · Finalidad autorizada y usos expresamente excluidos.

### D06-03 · ¿Quién puede ver los casos y las evidencias del ensayo?

Un técnico necesita investigar un error. Le alcanza el código del caso y la versión.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Sólo custodia de Romero | RN03 asigna a Romero la conservación. RN47 exige evidencia verificable. | B13 pacta revisión supervisada. B57 debe poder comprobar resultados. | B13 R03, B57 R13 |
| B · Acceso limitado por función | RN05 limita acciones. RN47 permite evidencia técnica sin datos del cliente. | B13 fija custodios. B85 y B92 verifican trazas depuradas. | B13 R03, B85 R03, B92 R12 |
| C · Enlace abierto al equipo completo | RN05 y RN06 son incompatibles con acceso sin control al material privado. | B13 cambia el medio. B17 verifica la restricción. | B13 R03, B17 R04 |

**Recomiendo B** · Separar evidencias y accesos reduce la información que circula durante el soporte.

**Registrar** · Custodio, perfiles autorizados, ubicación y evidencia de revocación.

### D06-04 · ¿Cuándo se elimina o revisa el material de prueba y quién lo comprueba?

Al terminar B64 queda una hoja de casos, un registro de intentos y una copia del entorno.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Fecha acordada por conjunto | RN03 asigna custodia. RN47 conserva constancia mínima del control. | B13 anota plazos. Añadir verificación manual al acta de B64. | B13 R03, B64 R14 |
| B · Conservar sólo resultados agregados | RN02 admite medición. RN47 exige cerrar la revisión antes de retirar el detalle. | B63 conserva evidencia hasta el cotejo. B64 registra qué queda. | B63 R14, B64 R14 |
| C · Sin plazo ni custodio | RN03 queda sin responsable y D06 no se puede cerrar. | B13 mantiene el pendiente. B61 no usa esa muestra. | B13 R03, B61 R13 |

**Recomiendo A** · Una fecha y un responsable hacen verificable el cierre de la custodia.

**Registrar** · Fecha o criterio, responsable, alcance de copias y constancia de retiro.

**Pruebas relacionadas para revisar con el equipo**

| ID | Prueba | Resultado exigido en R14 |
| --- | --- | --- |
| AC1 | Acceso a funciones aplazadas | Probar accesos directos y tareas de seguimiento, importación, avisos y video. No se aceptan, ni se guardan contactos ni se envían mensajes. |
| AC2 | Salida sin pedido | Intentar asociar un pedido o un teléfono de cliente. Rechazar el camino excluido. La simulación sin datos personales revalida la ficha y no contacta. |
| PR35 | Exportador fuera de servicio | Detener el exportador y verificar escritura con ET_01. Sin datos personales ni efectos duplicados. Repetir con el panel y Loki al incorporarlos. |
| PR44 | Guardia y métricas | Se correlaciona el incidente, se activa la alerta y se acredita la recuperación sin exponer datos del usuario |

## D04 · Requisitos para publicar

**R04 · Romero y producto · páginas 11–14**

Romero y Producto definen mínimos por tipo. Coevo traduce sólo los faltantes adicionales a RN08 y prueba el resto en el backend.

**Tareas vinculadas en el plan** B18 R04, B20 R05, B22 R05, B23 R05, B24 R05, B25 R05, B77 R06, B86 R07, B88 R07, B28 R08, B29 R08.

**Evidencia para el acta** · Tabla de mínimos por tipo con ejemplo apto, incompleto y límite. Registrar unidades, moneda, precisión, derechos de fotos y responsable de aprobar.

**Si falta acuerdo** · Sin mínimos acordados, conservar borradores y frenar la publicación afectada en B28 y B29. No aprobar el lote en D12.

### D04-01 · ¿Qué debe tener un campo para pasar de borrador a revisión?

La oferta dice 28,5 ha a USD 2.000 por hectárea. Falta confirmar si se vende toda la fracción.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Exigir hectáreas ofrecidas confirmadas | RN08 pide el dato si falta. RN30 y RN32 calculan 285.000 m² y USD 57.000 al confirmar. | B18 y B20 capturan datos. B77 y B28 prueban el faltante. | B18 R04, B20 R05, B77 R06, B28 R08 |
| B · Sólo exigir superficie si es por ha | RN08 variaría por base. RN32 sigue impidiendo cálculos sin superficie. | Ajustar B77 y B28. B34 debe excluir mediciones no comparables. | B77 R06, B28 R08, B34 R09 |
| C · Usar el área que dibuja el mapa | RN11 y RN39 prohíben sustituir la medida comercial por el dibujo. | B24 conserva el dato tentativo. B28 pide confirmación. | B24 R05, B28 R08 |

**Recomiendo A** · Sin superficie ofrecida confirmada, el total calculado puede corresponder a otra fracción.

**Registrar** · Mínimos comunes y rurales, fuente de la superficie y mensaje de faltante.

### D04-02 · ¿Qué medidas debe mostrar una casa y cuáles pueden faltar?

Terreno de 450 m², 120 m² cubiertos. El filtro pide más de 150 m² cubiertos.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Exigir ambas superficies | RN08 marcaría la ausencia de cualquiera. RN17 compara la clase solicitada. | B20 distingue medidas. B77 prueba dos faltantes. | B20 R05, B77 R06 |
| B · Exigir cubierta y separar terreno | RN08 requiere cubierta como mínimo propuesto. RN17 excluye el ejemplo del filtro. | B20 y B77 documentan el mínimo. B34 verifica los 120 m². | B20 R05, B77 R06, B34 R09 |
| C · Permitir ambas sin informar | RN08 se relaja. RN17 no admite el inmueble en un filtro que exige una medida ausente. | Revisar B77, B28 y B34 con casa sin medidas. | B77 R06, B28 R08, B34 R09 |

**Recomiendo B** · Un terreno grande no cumple por sí solo un pedido de superficie cubierta.

**Registrar** · Campos obligatorios para casa y criterio para faltantes.

### D04-03 · ¿Qué unidad se ofrece cuando llega un plano de loteo?

El lote 7 tiene 600 m² y está reservado. Del lote 8 sólo se conoce el dibujo.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Ofrecer el conjunto como disponible | RN09 y RN37 impiden inferir el stock a partir de un plano. | B25 separa lotes. Una gestión integral requiere estimación aparte. | B25 R05 |
| B · Una oferta por lote confirmado | RN37 separa estados. RN39 exige confirmar fracción. RN08 informa faltantes acordados. | B24 y B25 revisan el lote 8. B77 y PR09 cubren el bloqueo. | B24 R05, B25 R05, B77 R06 |
| C · Retener el loteo hasta completar todo | RN37 mantiene estados individuales. RN15 admite no aprobar todavía. | B25 guarda borradores. B29 espera autorización por lote. | B25 R05, B29 R08 |

**Recomiendo B** · Cada fracción necesita identidad y disponibilidad propias.

**Registrar** · Nomenclatura de lote, fuente, superficie ofrecida y evidencia de autorización.

### D04-04 · ¿Cuándo se muestra un precio, cuándo queda pendiente y cuándo figura «a consultar»?

Una casa sin precio tiene una nota que sólo dice «consultar financiación». Otra sí autoriza ocultar el precio.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Precio confirmado o elección expresa | RN19 separa consulta de pendiente. RN32 compara USD o ARS sin conversión automática. | B20 y B28 rechazan ambigüedad. B33 omite financiación no informada. | B20 R05, B28 R08, B33 R09 |
| B · Siempre exigir precio confirmado | RN08 añadiría el mínimo y restringiría la excepción de RN19. | Revisar B77 y B28. Ajustar B33 para ese tipo de ficha. | B77 R06, B28 R08, B33 R09 |
| C · Convertir moneda automáticamente | RN32 cambiaría. Harían falta fuente, fecha y método de cambio. | Mantener B20 y B34 por moneda. Estimar conversión aparte. | B20 R05, B34 R09 |

**Recomiendo A** · La falta de un dato no debería aparentar una estrategia comercial.

**Registrar** · Monedas permitidas, bases de precio y aprobación de «a consultar».

### D04-05 · ¿Cómo se interpretan los límites de superficie y presupuesto?

50 ha a USD 2.000/ha. El tope es USD 100.000. Otro filtro pide «más de 50 ha».

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Respetar las palabras del filtro | RN17 excluye «más de 50» e incluye «hasta 100.000». RN32 calcula el total. | B20, B34 y B35 verifican el límite con PR11 y PR24. | B20 R05, B34 R09, B35 R09 |
| B · Aceptar una tolerancia | RN17 requeriría un margen explícito y acordado. El piloto aplica el límite literal. | Revisar B34 y B90. Cotizar margen y prueba antes de ampliar. | B34 R09, B90 R10 |
| C · Comparar contra USD 2.000 como total | RN32 impide mezclar precio unitario y total. | B05 y B34 rechazan ese cálculo. PR11 prueba también USD 5.000. | B05 R01, B34 R09 |

**Recomiendo A** · La misma consulta debe devolver lo mismo en mapa y lista sin redondear primero.

**Registrar** · Ejemplos por debajo, iguales y por encima de cada límite.

### D04-06 · ¿Qué ubicación puede ver un visitante y cuándo se indica el acceso exacto?

El dueño permite mostrar la zona, pero pide que el camino al portón quede reservado.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Siempre aproximada | RN10 publica sólo zona. RN12 no habilita orientación exacta. | B22 y B35 comprueban la capa pública. B23 conserva el acceso privado. | B22 R05, B35 R09, B23 R05 |
| B · Aproximada salvo permiso expreso | RN12 y RN38 exigen entrada confirmada y autorización del responsable. | B22, B23 y B27 comprueban ficha, navegación y foto con PR08. | B22 R05, B23 R05, B27 R07 |
| C · Mostrar el centro del polígono como entrada | RN11 y RN12 no lo reconocen como acceso. | B23 bloquea indicaciones. B24 conserva la geometría por separado. | B23 R05, B24 R05 |

**Recomiendo B** · Permite buscar por zona sin convertir el contorno en una indicación de llegada.

**Registrar** · Precisión por tipo, autorizante y prueba de lo que debe quedar oculto.

### D04-07 · ¿Se puede publicar sin fotos y qué pasa si se revoca la portada?

Hay dos imágenes. Una no tiene permiso y la otra aún está procesándose.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Admitir ficha textual autorizada | RN19 admite texto. RN14 y RN49 excluyen imágenes pendientes o revocadas. | B26 y B88 impiden contarlas. B27 y B33 prueban la vista sin foto. | B26 R07, B88 R07, B27 R07, B33 R09 |
| B · Exigir portada autorizada | RN08 exige una portada apta. RN49 corta su descarga al revocar. Frenar difusión incompleta. | B77, B26 y B29 aplican el mínimo. Repetir PR14 y PR39. | B77 R06, B26 R07, B29 R08 |
| C · Usar originales mientras se procesa | RN14 y RN49 prohíben exponer originales y ubicación privada. | B86 protege el original. B88 mantiene la copia pendiente. | B86 R07, B88 R07 |

**Recomiendo A** · Una ficha textual puede seguir siendo útil cuando ninguna foto es apta, si se autoriza esa modalidad.

**Registrar** · Mínimo por tipo, prueba de derechos, portada y acción ante revocación.

### D04-08 · ¿Quién aprueba una versión y qué cambios obligan a revisarla de nuevo?

Una casa ya publicada cambia de USD 90.000 a USD 95.000 en un borrador.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Actualizar el enlace al guardar | RN15 exige aprobación de la nueva versión y RN23 impide copiar datos no vigentes. | B21 y B29 deben impedirlo. PR03 comprueba el enlace anterior. | B21 R05, B29 R08 |
| B · Responsable aprueba cada versión | RN08 señala faltantes. RN15 exige fecha, versión y responsable. Ocultar sigue disponible. | B28 revisa y B29 registra. B32 corta la difusión si hay riesgo. | B28 R08, B29 R08, B32 R08 |
| C · Permitir aprobación automática de ZEN | RN08 no otorga permisos ni acredita voluntad. RN05 y RN15 siguen en la API. | B77 sólo devuelve faltantes. B29 rechaza automatizar la firma. | B77 R06, B29 R08 |

**Recomiendo B** · El enlace debe conservar la última revisión aprobada mientras se comprueba la corrección.

**Registrar** · Aprobador, cambios sensibles y procedimiento urgente para ocultar.

**Pruebas relacionadas para revisar con el equipo**

| ID | Prueba | Resultado exigido en R14 |
| --- | --- | --- |
| PR08 | Acceso privado | El destino original permanece intacto. El comprador sólo recibe el punto público. La foto depurada no lleva coordenadas. |
| PR09 | Parcela sin validar | Mantener pendiente de revisión y no deducir área ni acceso del dibujo. Confirmar la superficie de cada fracción. |
| PR11 | Precio por hectárea | Comprobar 50 ha por USD 2.000/ha en mapa y lista. Se excluye con tope 5.000 y entra con 100.000. Las sugerencias esperan. |
| PR14 | Imagen revocada | La descarga queda denegada. La ficha omite esa imagen o se oculta si la portada es obligatoria. Una copia descargada no se borra a distancia. |
| PR21 | Mínimos y permisos | La previa identifica faltante, la escritura falla con 422 y se conserva la versión publicada anterior. |
| PR23 | Dato privado | Sólo se transmite el indicador de medida y los otros campos permitidos. El contorno sigue privado. |
| PR24 | Paridad del filtro | Contrastar límites, moneda y base de precio entre mapa y lista. Repetir contra coincidencias cuando E06 esté disponible. |
| PR29 | Foto revocada | No contar la foto ni difundirla. La edición concurrente requiere recarga. |
| PR41 | Ventana espacial | Sólo se presenta la última búsqueda y jamás la geometría privada. El plan espacial queda registrado |
| PR42 | Cursor y topes | Límite máximo 100, 25 por defecto, sin huecos ni duplicados. Cursor incongruente da 400 y ambos topes se respetan |

## D05 · Reserva, baja y respuesta

**R08 · Responsable comercial · páginas 15–17**

El responsable comercial acuerda con Romero qué ve cada persona y qué se puede copiar cuando cambia la disponibilidad.

**Tareas vinculadas en el plan** B30 R08, B31 R08, B32 R08, B33 R09, B36 R09, B37 R10.

**Evidencia para el acta** · Matriz por estado con texto permitido, actuación ante reserva, permiso de cierre directo, impresión, QR y ejemplo de salida sin destinatario.

**Si falta acuerdo** · Si faltan criterios de vigencia, frenar la respuesta. Si se pide abrir un canal, resolver el cambio de alcance antes de B37 y D10.

### D05-01 · ¿Qué debe mostrar un enlace ya compartido cuando se reserva la propiedad?

Un interesado abre el enlace anterior justo después de que otro operador confirma la reserva.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Indicar «Reservada» sin ofrecer | RN16 y RN25 sacan la oferta de disponibles. RN23 frena la copia anterior. | B30 y B33 muestran estado. B38 y PR10 comprueban bloqueo. | B30 R08, B33 R09, B38 R10 |
| B · Ocultar deliberadamente la publicación | RN15 permite ocultar. RN25 mantiene la reserva aunque se oculte. | B30 distingue estados. B33 prueba 404 mientras siga oculta. | B30 R08, B33 R09 |
| C · Ofrecer hasta cobrar una seña | RN25 bloquearía desde la reserva. El piloto no gestiona cobros. | Mantener B30 bloqueante. Revisar qué hecho es reserva en D01. | B30 R08 |

**Recomiendo A** · Comunicar el estado evita seguir ofreciendo algo bloqueado.

**Registrar** · Texto exacto del estado y datos que deben desaparecer.

### D05-02 · ¿Qué permite levantar una reserva o retirar una oferta reservada?

Han pasado 48 horas. Nadie confirmó la cancelación y el dueño pide retirar la publicación.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Liberar automáticamente | RN25 exige confirmación. El plazo automático cambiaría la regla. | Reestimar B30 y trabajo programado. Conservar bloqueo entretanto. | B30 R08 |
| B · Confirmación del responsable | RN25 exige motivo y versión. RN15 permite ocultar antes de resolver y retirar. | B30 libera con confirmación. B32 retira tras resolver la reserva. | B30 R08, B32 R08 |
| C · Delegar la liberación al operador | RN05 y RN25 cambiarían el permiso vigente. | Reabrir B13, B16 y B30. Mantener denegación hasta aprobar. | B13 R03, B16 R04, B30 R08 |

**Recomiendo B** · Un vencimiento supuesto puede volver a ofrecer el inmueble por error.

**Registrar** · Responsable de liberar, motivo, plazo de revisión y orden para retirar.

### D05-03 · ¿Se admite cerrar una venta o alquiler sin reserva previa?

La escritura está confirmada, pero la oferta nunca figuró como reservada.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Siempre exigir reserva | RN25 restringe la transición directa. RN26 conserva operación e historial. | B31 bloquea cierre directo. B30 exige la reserva antes de cerrar. | B31 R08, B30 R08 |
| B · Permitir cierre directo documentado | RN25 valida tipo y versión. RN26 reserva al responsable el importe privado de venta. | B31 prueba venta y alquiler con y sin reserva. B04 evita doble cierre. | B31 R08, B04 R01 |
| C · Cambiar de venta a alquiler al cerrar | RN25 prohíbe el cierre incompatible. RN26 requiere otra oferta. | B04 rechaza. B31 reoferta con nueva referencia si corresponde. | B04 R01, B31 R08 |

**Recomiendo B** · Un cierre respaldado evita inventar una reserva. Acordar los supuestos de excepción.

**Registrar** · Casos de cierre directo, respaldo, rol y fecha efectiva.

### D05-04 · ¿Qué puede seguir mostrando una impresión o un QR antiguo?

Un cartel impreso antes de la baja sigue en la calle. También queda un PDF guardado por un tercero.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · QR estable y baja visible | RN21 preserva referencia. RN15 impide nueva impresión comercial tras retiro. | B36 usa el navegador. B89 y PR40 verifican respuesta 410. | B36 R09, B89 R09 |
| B · Ocultar temporalmente | RN15 distingue ocultación y retiro. RN21 no cambia el destino del QR. | B33 y B36 comprueban 404 mientras se mantenga oculta. | B33 R09, B36 R09 |
| C · Redirigir a otra oferta | RN13 y RN21 exigen conservar la identidad del enlace. | B36 y B89 deben impedirla. Las alternativas quedan fuera del piloto. | B36 R09, B89 R09 |

**Recomiendo A** · Podemos controlar futuras consultas y nuevas impresiones, no recuperar copias ya entregadas.

**Registrar** · Mensaje de retiro y procedimiento para material ya distribuido.

### D05-05 · ¿Qué datos debe contener la respuesta y cuándo se interrumpe?

Se prepara «Campo, 50 ha, USD 2.000/ha». Antes de copiar, otra persona modifica el precio o reserva.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Revisar y volver a consultar | RN22 incluye operación, estado, precio y base, zona, referencia y enlace. RN23 exige vigencia. | B37 prepara y B38 vuelve a leer. Si cambia, descartar y repetir PR10. | B37 R10, B38 R10 |
| B · Copiar aunque falle la consulta | RN16 y RN23 bloquean si no hay estado fiable. | B38 interrumpe. B55 simula indisponibilidad. | B38 R10, B55 R12 |
| C · Editar el precio en el mensaje | RN15 y RN22 requieren usar la revisión aprobada. Sólo el saludo genérico es local. | B37 impide la sustitución. B29 procesa una corrección. | B37 R10, B29 R08 |

**Recomiendo A** · La comprobación final evita reutilizar un precio o una disponibilidad que ya cambiaron.

**Registrar** · Texto modelo, base de precio, precisión permitida y saludo autorizado.

### D05-06 · ¿Dónde termina el ensayo de respuesta?

El vendedor quiere abrir WhatsApp para mostrar cómo quedaría el mensaje sin enviarlo.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Abrir el canal sin enviar | RN24 excluye incluso la apertura. Requiere decidir otro alcance. | Revisar B37, B38, AC2 y D10 antes de cambiar el contrato. | B37 R10, B38 R10 |
| B · Preparar, copiar o cancelar | RN01 y RN24 permiten copia local sin destinatario ni registro de entrega. | B37 y B38 rechazan pedido, teléfono y apertura. B63 mide hasta estar listo. | B37 R10, B38 R10, B63 R14 |
| C · Enviar a un comprador | RN28 y RN24 lo excluyen. D06 y D17 no cubren comunicación real. | Detener B61 para esa modalidad. Estimar otro piloto y revisar B44. | B61 R13, B44 diferida |

**Recomiendo B** · La copia local mide preparación sin solicitar teléfonos ni abrir una vía de envío.

**Registrar** · Punto de corte para el cronómetro y acciones prohibidas.

**Pruebas relacionadas para revisar con el equipo**

| ID | Prueba | Resultado exigido en R14 |
| --- | --- | --- |
| PR04 | Retiro al editar | La nueva versión queda aprobada y oculta. El enlace responde 404 hasta mostrar con autorización vigente. |
| PR05 | Dos reservas | Dos reservas simultáneas. Una sola reserva y evento, el segundo intento recibe 409. Verificar sin panel comercial. |
| PR06 | Confirmación perdida | El usuario autorizado recupera el mismo ID de reserva. Si el contenido cambia con esa clave, se recibe 409. |
| PR07 | Nueva oferta e historial | Reofertar con otra referencia. Conservar el cierre y el importe exacto, privado mediante E05_06. El informe mensual queda pendiente. |
| PR10 | Reserva durante la respuesta | Bloquear la preparación abierta tras reservar desde otro dispositivo. No permitir salida ni crear un aviso. |
| PR40 | QR puntual | Se recupera una oferta por índice sin materializar el catálogo. La retirada da 410 y la otra agencia no cambia |
| AC2 | Salida sin pedido | Intentar asociar un pedido o un teléfono de cliente. Rechazar el camino excluido. La simulación sin datos personales revalida la ficha y no contacta. |

## D07 · Planilla y canales externos

**R11 · Operación de Coevo · páginas 18–19**

Romero describe su operación actual. Operaciones de Coevo acuerda quién mantiene cada registro y ensaya el retorno.

**Tareas vinculadas en el plan** B60a R11, B60b R13.

**Evidencia para el acta** · Planilla de dos canales de prueba con referencia, responsable, suplente, plazo, fecha, estado, comprobante y excepciones. Guía probada por un operador.

**Si falta acuerdo** · Canal sin responsable queda bloqueado. Sin retorno probado, AC3 queda pendiente y no se puede cerrar B57.

### D07-01 · ¿Dónde se resuelve una diferencia entre planilla y catálogo de ensayo?

La planilla dice retirada y la copia de prueba sigue disponible.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Tomar siempre la edición más reciente | RN45 exige contrastar estados. RN16 impide ofrecer ante duda. | B56 investiga el desacuerdo y no da por válido el último cambio. | B56 R13 |
| B · Conciliar antes de reactivar | RN45 compara las once referencias. RN15 conserva la baja mientras se verifica. | B56 identifica la diferencia. B60b demuestra retorno sin reactivar. | B56 R13, B60b R13 |
| C · Sincronización automática | RN43 y RN45 prevén operación asistida. Cambiaría el alcance de integración. | Mantener B60a manual. Analizar B40 y B53 y estimar sincronización aparte. | B60a R11, B40 diferida, B53 diferida |

**Recomiendo B** · Mientras se investiga, evitar ofrecer la referencia discordante.

**Registrar** · Fuente de contraste, responsable y orden de corrección.

### D07-02 · ¿Quién controla cada canal y cuánto puede tardar?

El canal de prueba 1 tiene responsable. En el segundo, la única persona asignada está ausente.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Titular y suplente identificados | RN03 y RN43 asignan responsable, plazo y evidencia por canal. | B60a documenta el acuerdo. B60b cronometra dos canales de prueba. | B60a R11, B60b R13 |
| B · Coevo asume la tarea | RN03 obliga a registrar dedicación de Coevo separada del tiempo de Romero. | B60a define horario. B63 mide la asistencia y B64 revisa su costo. | B60a R11, B63 R14, B64 R14 |
| C · Nadie responde por el canal | RN43 deja ese canal bloqueado. RN03 exige resolver la asignación. | B60a consigna exclusión. Reponer un canal de prueba para AC3 en B60b. | B60a R11, B60b R13 |

**Recomiendo A** · Un nombre, un reemplazo y un plazo permiten detectar una baja desatendida.

**Registrar** · Por canal, rol, suplencia, plazo en horas, horario y escalamiento.

### D07-03 · ¿Qué prueba alcanza para marcar una baja externa como completa?

La ficha interna responde «retirada», pero el segundo canal de ensayo aún la muestra.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Basta la baja local | RN43 mantiene pendiente cada canal sin verificación propia. | B32 corta la difusión local. B60b conserva el pendiente. | B32 R08, B60b R13 |
| B · Comprobar cada canal | RN43 exige referencia, canal, fecha, responsable y constancia. | B60b prueba una baja confirmada y una pendiente con AC3. | B60b R13 |
| C · Automatizar seguimiento de portales | RN43 dejaría de ser sólo manual. No autoriza conexiones reales. | Evaluar B51 y B52 postergados. B60b continúa con canales simulados. | B51 diferida, B52 diferida, B60b R13 |

**Recomiendo B** · La acción local y la comprobación externa son dos hechos diferentes.

**Registrar** · Comprobante por canal, momento, responsable y plazo de nueva comprobación.

### D07-04 · ¿Cómo volverían a la planilla si el catálogo deja de ser fiable?

La última copia recuperada aún muestra una oferta que había sido retirada.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Congelar y conciliar antes de seguir | RN16 corta ofertas inciertas. RN45 exige verificar bajas y responsables. | B60b prueba la guía tras B56. B57 repite AC3 con esa evidencia. | B60b R13, B56 R13, B57 R13 |
| B · Reutilizar la última copia sin cotejo | RN45 y RN48 exigen revisar diferencias antes de reanudar. | B60b y B57 quedan abiertos hasta corregir la prueba. | B60b R13, B57 R13 |
| C · Depender de soporte sin guía | RN03 requiere escalamiento y responsable. Falta demostrar el retorno. | Completar B60a y repetir B60b antes de B57. | B60a R11, B60b R13, B57 R13 |

**Recomiendo A** · Un operador debe poder volver a la fuente acordada sin reintroducir bajas.

**Registrar** · Quién ordena la vuelta, última fuente verificada, pendientes y prueba de retorno.

**Pruebas relacionadas para revisar con el equipo**

| ID | Prueba | Resultado exigido en R14 |
| --- | --- | --- |
| AC3 | Planilla y canal manual | Cruzar once referencias, responsable, momento, baja y constancia por canal. Un canal sin prueba queda pendiente. Ensayar retorno sin reactivar ofertas. |
| PR40 | QR puntual | Se recupera una oferta por índice sin materializar el catálogo. La retirada da 410 y la otra agencia no cambia |

## D08 · Recuperación y soporte

**R11 · Responsable del servicio · páginas 20–21**

Romero expresa cuánto puede perder y cuánto puede esperar. El responsable del servicio acuerda objetivos y aporta mediciones antes de aceptar la versión.

**Tareas vinculadas en el plan** B54 R11, B55 R12, B94 R12, B59 R13, B61 R13.

**Evidencia para el acta** · Acta con pérdida y tiempo tolerables, tiempos medidos, objetos recuperados, pendientes, soporte, retorno manual y versión restaurada.

**Si falta acuerdo** · Sin metas acordadas o con diferencias sin explicar, no dar por superada la restauración. B94 pendiente impide B57 y B59.

### D08-01 · ¿Cuánto trabajo habría que poder recuperar tras una falla?

Una copia llega a las 10.00 y se interrumpe el servicio a las 10.25. Hay 25 minutos por conciliar.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Fijar un límite verificable | RN48 exige comparar lo recuperado y conciliar operaciones dudosas, incluso dentro del límite. | B54 mide la pérdida. B94 repite con imágenes y reglas. | B54 R11, B94 R12 |
| B · Exigir cero pérdida garantizada | RN48 exige evidencia. RN50 no promete continuidad distribuida en el piloto. | B54 mide lo logrado. Reestimar la garantía antes de B59. | B54 R11, B59 R13 |
| C · Sin límite acordado | RN47 no permite concluir que la recuperación fue aceptable. | B54 registra el ensayo. D08 y B59 siguen pendientes. | B54 R11, B59 R13 |

**Recomiendo A** · Expresar la pérdida tolerable en minutos y hechos permite comprobarla en una restauración.

**Registrar** · Máxima pérdida en minutos, operaciones a reconciliar siempre y autorizante.

### D08-02 · ¿Cuánto puede estar detenido el circuito y cuándo se vuelve a la planilla?

Una interrupción de 40 minutos afecta las consultas. La planilla verificada está disponible.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Esperar sin límite | RN03 y RN47 quedan sin criterio de escalamiento ni aceptación. | B55 mide el caso. B61 no acredita soporte hasta acordarlo. | B55 R12, B61 R13 |
| B · Fijar dos umbrales y medirlos | RN16 impide ofrecer sin vigencia. RN48 exige restaurar y verificar antes de volver. | B55 cronometra. B60b ensaya el paso manual y B94 la recuperación. | B55 R12, B60b R13, B94 R12 |
| C · Exigir conmutación instantánea | RN50 difiere las garantías distribuidas y D18. | No prometerla en B59. Separar evaluación de continuidad productiva. | B59 R13 |

**Recomiendo B** · Distinguir el momento de pasar a manual del plazo máximo para recuperar el servicio.

**Registrar** · Minutos hasta el retorno manual, recuperación máxima y quién ordena cada paso.

### D08-03 · ¿Qué elementos deben recuperarse juntos para volver a operar?

El inventario vuelve, pero una foto revocada reaparece y una réplica usa reglas anteriores.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Sólo registros de inmuebles | RN49 y RN48 quedarían sin verificar objetos y efectos pendientes. | B54 no acredita recuperación integral. B94 sigue abierto. | B54 R11, B94 R12 |
| B · Base, objetos, permisos, cola y RN08 | RN48 concilia trabajos y versiones. RN49 mantiene revocaciones incluso al restaurar. | B54 y B94 ejecutan PR46. B59 recibe el acta de diferencias resueltas. | B54 R11, B94 R12, B59 R13 |
| C · Volver sólo con ficha textual | RN19 necesita modalidad autorizada. RN49 impide reutilizar fotos dudosas. | Revisar D04 y B33. No sustituye B94 ni permite omitir PR46. | B33 R09, B94 R12 |

**Recomiendo B** · Un catálogo que abre puede seguir exponiendo material que ya no se autorizó.

**Registrar** · Inventario de base, versiones de fotos, permisos, trabajos y paquete RN08.

### D08-04 · ¿Quién responde si se corta la conexión al confirmar una reserva?

El teléfono no muestra confirmación. El operador está por tocar otra vez «Reservar».

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Consultar y conciliar el intento | RN48 exige consultar el resultado y conservar la clave. RN03 identifica al responsable. | B55 simula la pérdida. B92 alerta y B61 verifica la cobertura. | B55 R12, B92 R12, B61 R13 |
| B · Repetir con una clave nueva | RN48 no admite interpretar una respuesta ausente como operación fallida. | B30 y B55 deben impedir el reintento ciego. Repetir PR06. | B30 R08, B55 R12 |
| C · Fuera de horario, dejar pendiente | RN03 requiere turno de revisión. RN16 frena cualquier oferta de estado incierto. | B60a fija escalamiento. B61 limita el ensayo al horario cubierto. | B60a R11, B61 R13 |

**Recomiendo A** · Un segundo intento nuevo puede duplicar efectos si el primer cambio quedó guardado.

**Registrar** · Horario, canal interno, responsable, suplencia, tiempo de respuesta y escalamiento.

**Pruebas relacionadas para revisar con el equipo**

| ID | Prueba | Resultado exigido en R14 |
| --- | --- | --- |
| PR06 | Confirmación perdida | El usuario autorizado recupera el mismo ID de reserva. Si el contenido cambia con esa clave, se recibe 409. |
| PR35 | Exportador fuera de servicio | Detener el exportador y verificar escritura con ET_01. Sin datos personales ni efectos duplicados. Repetir con el panel y Loki al incorporarlos. |
| PR38 | Concesión vencida | Reclamar dos veces el trabajo de una imagen tras vencer la concesión. El primer intento no confirma y queda una sola copia. |
| PR44 | Guardia y métricas | Se correlaciona el incidente, se activa la alerta y se acredita la recuperación sin exponer datos del usuario |
| PR45 | Carga interrumpida | Interrumpir una tanda de copias privadas en dos agencias. Conciliar salida incierta y garantizar capacidad de baja durante la carga. |
| PR46 | Restauración conjunta | Recuperar SQL, objetos y ZEN. Verificar permisos, ofertas, trabajos y copias revocadas. Repetir con avisos al activar E06. |

## D10 · Medición y decisión comercial

**R13 · Producto y Romero · páginas 22–25**

Producto y Romero acuerdan el método antes de D17. B63 recoge resultados y B64 decide recién después del corte.

**Tareas vinculadas en el plan** B61 R13, B63 R14, B64 R14.

**Evidencia para el acta** · Protocolo con doce pares, orden, tiempos, reemplazos, errores, incidentes, esfuerzo de ambos equipos, agenda y criterios de pago. No precargar resultados.

**Si falta acuerdo** · Sin protocolo no autorizar el ensayo. Con muestra incompleta no concluir B64. Un incidente crítico obliga a detener y revisar.

### D10-01 · ¿Qué consultas representan el trabajo que quieren comparar?

Hay once referencias en cartera y se necesitan doce consultas. Una misma oferta puede responder preguntas distintas.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Usar sólo las tres demostraciones | RN02 permite ensayo de método. RN41 no autoriza generalizar resultados. | B39 conserva la demostración. B63 todavía necesita doce pares. | B39 R11, B63 R14 |
| B · Cuatro campos, cuatro casas y cuatro lotes | RN02 compara doce casos anónimos, con igual consigna para ambos métodos. | B61 fija la muestra. B63 mide diez días hábiles y registra exclusiones. | B61 R13, B63 R14 |
| C · Elegir sólo los casos más rápidos | RN02 perdería comparabilidad y RN47 la evidencia de selección. | Rehacer la muestra en B61. B64 no concluye con selección posterior. | B61 R13, B64 R14 |

**Recomiendo B** · Separar inventario y casos evita crear una propiedad ficticia sólo para completar el conteo.

**Registrar** · Doce códigos, tipo, consigna, referencia y respuesta esperada por precio, zona y vigencia.

### D10-02 · ¿Qué resultado se considera correcto y cuándo se para el reloj?

La respuesta sale en 35 s, pero omite la base por ha. Se corrige y queda completa a los 70 s.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Hasta texto y enlace correctos | RN22 y RN23 exigen datos vigentes. RN02 registra 70 s y el error inicial. | B37 y B38 verifican datos. B63 conserva el intento y el total. | B37 R10, B38 R10, B63 R14 |
| B · Hasta el primer borrador | RN22 queda incompleta. RN02 sólo admitiría esa marca como tiempo auxiliar. | B63 registra 35 s aparte. No usarlo para cerrar B64. | B63 R14, B64 R14 |
| C · Hasta el mensaje entregado | RN24 excluye abrir un canal y acreditar entrega. | Redefinir D05 y B61 antes de otra prueba. B63 no mide entregas. | B61 R13, B63 R14 |

**Recomiendo A** · Medir sólo el primer intento premiaría una respuesta incompleta.

**Registrar** · Inicio, final, campos obligatorios y cómo imputar correcciones.

### D10-03 · ¿Cómo se evita que el segundo método gane porque ya conocen el caso?

En C01 se empieza por la planilla. En C02 se empieza por Coevo. Ambos métodos usan el mismo teléfono por par.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Alternar el primer método | RN02 conserva pares comparables. RN47 permite reconstruir la prueba. | B61 aprueba el orden. B63 anota método y secuencia. | B61 R13, B63 R14 |
| B · Siempre empezar por la planilla | RN02 necesitaría documentar el posible efecto de repetición. | Revisar el protocolo de B61. B64 debe declarar esa limitación. | B61 R13, B64 R14 |
| C · Usar consultas distintas | RN02 no permite emparejar tiempos de preguntas diferentes. | B63 marca el par incompleto. Repetir antes de B64. | B63 R14, B64 R14 |

**Recomiendo A** · Alternar el orden reduce el efecto de aprendizaje y deja el procedimiento reproducible.

**Registrar** · Orden de cada caso, dispositivo, operador, condiciones y excepciones.

### D10-04 · ¿Qué hacemos si un intento falla o falta una respuesta de un método?

Falta una casa. Quedan once pares y un intento fallido de dos minutos.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Completar el faltante con cero | RN02 distingue tiempo ausente de cero medido. RN47 exige evidencia. | B63 marca incompleto. B64 no usa esa mediana. | B63 R14, B64 R14 |
| B · Repetir o sustituir el par completo | RN02 conserva intentos y fallos. RN47 registra motivo y equivalente de la misma categoría. | B63 repite ambos métodos si cambia el caso. Extender si faltan pares. | B63 R14 |
| C · Cerrar con once pares | RN02 admite una lectura parcial descriptiva, sin acreditar los doce. | B64 queda pendiente o documenta interrupción sin conclusión de éxito. | B64 R14 |

**Recomiendo B** · Conservar el intento y sustituir sólo según un criterio previo evita elegir resultados favorables.

**Registrar** · Reemplazo por tipo, causa de exclusión, reintentos y límite para extender.

### D10-05 · ¿Qué mejora de tiempo justificaría seguir evaluando?

Mediana de planilla de 100 s frente a 70 s en Coevo. La reducción es del 30 %.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Probar una meta del 30 % | RN02 compara uno menos el cociente de medianas. RN41 no mide demanda. | B61 registra la meta. B63 calcula y B64 revisa las demás condiciones. | B61 R13, B63 R14, B64 R14 |
| B · Exigir otro porcentaje | RN02 conserva el cálculo y cambia el objetivo antes de medir. | B61 fija el porcentaje en Tarifas C14 del control R14. Repetir el ejemplo. | B61 R13 |
| C · Usar sólo segundos absolutos | RN02 cambia la métrica principal. Con base cero se revisan segundos sin dividir. | Ajustar B63 y la hoja de control antes de B64. No cambiar tras ver datos. | B63 R14, B64 R14 |

**Recomiendo A** · El 30 % es una hipótesis medible. Debe acordarse antes de observar resultados.

**Registrar** · Umbral, fórmula y tratamiento si la mediana base es cero.

### D10-06 · ¿Qué pesa más si se responde más rápido pero aumenta el trabajo o hay errores?

De 100 a 60 s hay 40 % de mejora, pero se suman 24 fallos y una hora de asistencia.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Avanzar sólo por tiempo | RN47 exige revisar incidentes. RN03 obliga a medir ambos equipos. | B64 debe marcar revisión, aunque B63 alcance la meta. | B64 R14, B63 R14 |
| B · No aumentar fallos y reducir trabajo total | RN02 mide fallos y RN03 suma minutos de alta, cambio y consulta una sola vez. | B63 conserva intentos y minutos. B64 revisa si suben errores o no hay ahorro. | B63 R14, B64 R14 |
| C · Hubo una exposición o un precio erróneo | RN47 obliga a detener también ante cruce de agencias u oferta retirada como vigente. | Interrumpir B63, conservar evidencia y volver a B57 y B59 antes de otra autorización. | B63 R14, B57 R13, B59 R13 |

**Recomiendo B** · Evita confundir velocidad con calidad o trasladar trabajo de Romero a Coevo.

**Registrar** · Errores tolerables, minutos por equipo y condición de detención.

### D10-07 · ¿Qué estarían dispuestos a pagar si el resultado cumple lo acordado?

Se acepta un alta única, el abono queda condicionado y se pide cotizar ayuda por separado.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Compromiso identificable | RN03 separa asistencia y dedicación. RN41 no transforma la muestra en demanda comprobada. | B61 acuerda la pregunta. B64 documenta los tres conceptos y evidencia, sin cobrar. | B61 R13, B64 R14 |
| B · Interés condicionado | RN03 requiere precisar qué tareas o costo faltan y quién resuelve. | B64 registra condición, responsable y fecha. Revisar la propuesta. | B64 R14 |
| C · No pagarían | RN02 conserva resultados aunque no exista compromiso económico. | B64 registra motivo y decide ajustar o detener, sin aprobar la expansión. | B64 R14 |

**Recomiendo A** · Una opinión favorable no define quién paga, cuánto ni qué asistencia necesita.

**Registrar** · Alta, abono y soporte con monto, moneda, frecuencia, condición y decisor por concepto.

### D10-08 · ¿Cuándo podrán analizar el resultado después del último caso?

El día hábil diez termina al cierre de la jornada. B64 tiene 8 h de desarrollo, 4 de QA y 6 de producto.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Cerrar el día diez si alcanza | RN47 exige corte completo antes de evaluar. No anticipar el resultado. | B63 debe finalizar antes de B64. Demostrar capacidad posterior al corte. | B63 R14, B64 R14 |
| B · Reservar una ventana posterior | RN02 y RN47 preservan los diez días y el orden de decisión. | Mover B64 si hace falta. Sus 18 h y USD 510 ya están incluidos. Estimar sólo excedentes. | B64 R14 |
| C · Acortar la observación | RN02 cambiaría el protocolo. No equivale al ensayo acordado. | Reabrir D10 y B61. No dar por completo B63 con días faltantes. | B61 R13, B63 R14 |

**Recomiendo B** · Con una persona por perfil y jornadas de ocho horas, ese corte requiere al menos el día hábil siguiente.

**Registrar** · Agenda del corte, personas disponibles, fecha de revisión y extensión admisible.

**Pruebas relacionadas para revisar con el equipo**

| ID | Prueba | Resultado exigido en R14 |
| --- | --- | --- |
| AC2 | Salida sin pedido | Intentar asociar un pedido o un teléfono de cliente. Rechazar el camino excluido. La simulación sin datos personales revalida la ficha y no contacta. |
| AC3 | Planilla y canal manual | Cruzar once referencias, responsable, momento, baja y constancia por canal. Un canal sin prueba queda pendiente. Ensayar retorno sin reactivar ofertas. |
| PR10 | Reserva durante la respuesta | Bloquear la preparación abierta tras reservar desde otro dispositivo. No permitir salida ni crear un aviso. |
| PR11 | Precio por hectárea | Comprobar 50 ha por USD 2.000/ha en mapa y lista. Se excluye con tope 5.000 y entra con 100.000. Las sugerencias esperan. |
| PR24 | Paridad del filtro | Contrastar límites, moneda y base de precio entre mapa y lista. Repetir contra coincidencias cuando E06 esté disponible. |

## D12 · Reglas de publicación en ZEN

**R13 · Producto, Romero y técnica · páginas 26–27**

Romero valida el resultado esperado. Producto compara los ejemplos y el equipo técnico demuestra versión, aislamiento y reversión.

**Tareas vinculadas en el plan** B59 R13.

**Evidencia para el acta** · Acta del lote RN08 con versión, agencia, tabla D04, ejemplos, diferencias resueltas, resultado en sombra, versión anterior y prueba de retorno.

**Si falta acuerdo** · D12 no se firma si hay discrepancias bloqueantes o no se puede revertir. B59 espera y D17 no puede emitirse.

### D12-01 · ¿Qué puede decidir el motor de reglas en esta prueba?

Un campo cumple mínimos pero lo intenta publicar un operador sin permiso.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Únicamente mínimos de publicación | RN08 devuelve faltantes por tipo y versión. RN05 y RN15 exigen permiso y aprobación humana. | B77 configura y B29 valida. B59 acepta sólo ese lote. | B77 R06, B29 R08, B59 R13 |
| B · Activar coincidencias y avisos | RN31 y RN33 están desactivadas. Requieren pedidos y acuerdo D06 ampliado. | Estimar B79, B80 y B44 fuera del piloto. B17 controla exclusión. | B79 diferida, B80 diferida, B44 diferida, B17 R04 |
| C · Dejar que el motor publique | RN08 no puede sustituir RN05 ni RN15. | B29 debe denegar. B59 no acepta una versión con esa conducta. | B29 R08, B59 R13 |

**Recomiendo A** · El motor explica qué falta. La autorización y la publicación siguen bajo control humano y de la API.

**Registrar** · Lista de decisiones permitidas y acciones que nunca delega Romero.

### D12-02 · ¿Qué ejemplos demostrarían que la tabla refleja la práctica de Romero?

Un campo sin superficie, una casa sin portada y un lote sin confirmar. La respuesta correcta depende de D04.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Revisar sólo ejemplos completos | RN08 no quedaría probada ante faltantes. RN47 requiere evidencia de los bloqueos. | Ampliar B77 y B82 antes de B59. | B77 R06, B82 R11, B59 R13 |
| B · Probar completos, incompletos y límites | RN08 identifica el dato exacto. RN47 contrasta resultado esperado y observado. | B77 y B82 comparan casos. B28 repite PR21 y PR29. | B77 R06, B82 R11, B28 R08 |
| C · Aceptar cualquier advertencia genérica | RN08 debe identificar el faltante preciso por versión. | Corregir B77 y la vista previa B28. Repetir PR21. | B77 R06, B28 R08 |

**Recomiendo B** · Los casos contrarios detectan reglas demasiado permisivas y bloqueos indebidos.

**Registrar** · Caso válido, faltante, límite y texto esperado por tipo y agencia.

### D12-03 · ¿Qué hacer si dos agencias o dos réplicas evalúan distinto?

Ambas agencias tienen C-01. Una exige portada y la otra no. Dos réplicas de la primera discrepan.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Comparar por agencia y versión | RN05 aísla la agencia. RN08 aplica su lote y RN47 bloquea diferencias sin explicar. | B76 separa políticas. B82 compara en sombra sin efectos. B59 contrasta réplicas. | B76 R06, B82 R11, B59 R13 |
| B · Usar una tabla común acordada | RN08 puede coincidir si D04 es idéntica. RN05 exige asignación por agencia. | B76 verifica ambas asignaciones. B82 y PR20 prueban aislamiento. | B76 R06, B82 R11 |
| C · Continuar pese a diferencias internas | RN47 impide aceptar una discrepancia bloqueante o una asignación incierta. | B82 conserva evidencia. B59 espera corrección y repetición. | B82 R11, B59 R13 |

**Recomiendo A** · Una diferencia acordada entre agencias es válida. Una diferencia inexplicada dentro de la misma versión bloquea el cambio.

**Registrar** · Agencia, versión asignada, resultado previsto, discrepancias y quién las resuelve.

### D12-04 · ¿Qué operaciones deben seguir disponibles al fallar la evaluación?

Una versión nueva de la regla falla al revisar una ficha. A la vez se pide ocultar otra oferta.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Detener también las bajas | RN15 permite ocultar y retirar con sus controles aunque RN08 no responda. | B78 y B32 deben probar la salida segura. B59 espera PR22. | B78 R06, B32 R08, B59 R13 |
| B · Frenar lo dependiente y volver a la versión sana | RN08 no habilita difusión ante duda. RN15 permite ocultar. RN48 controla la reversión. | B78 prueba retorno. B81 revalida y B59 exige PR32. | B78 R06, B81 R11, B59 R13 |
| C · Aprobar por defecto mientras falla | RN08 y RN47 prohíben tratar el error como conformidad. | B28 y B29 bloquean. Repetir B57 antes de aceptar. | B28 R08, B29 R08, B57 R13 |

**Recomiendo B** · Un error del motor no debe dejar una ficha expuesta contra la voluntad del responsable.

**Registrar** · Quién ordena volver, versión sana, acciones permitidas y evidencia del ensayo.

**Pruebas relacionadas para revisar con el equipo**

| ID | Prueba | Resultado exigido en R14 |
| --- | --- | --- |
| PR20 | Política aislada | Se deniega la consulta en A. B sólo usa su lote asignado. |
| PR21 | Mínimos y permisos | La previa identifica faltante, la escritura falla con 422 y se conserva la versión publicada anterior. |
| PR22 | Denegación y salida segura | Mostrar requiere ZEN y da 503. Ocultar y retirar respetan permisos y dominio sin esperar al motor. |
| PR29 | Foto revocada | No contar la foto ni difundirla. La edición concurrente requiere recarga. |
| PR30 | Modo sombra | Provocar divergencia RN08 en sombra. Debe quedar sólo registro técnico, sin actividad de negocio. |
| PR32 | Promoción y reversión | Paquete RN08 incompatible. Detener promoción y volver al lote anterior. Repetir con los otros modelos al reincorporarlos. |
| PR46 | Restauración conjunta | Recuperar SQL, objetos y ZEN. Verificar permisos, ofertas, trabajos y copias revocadas. Repetir con avisos al activar E06. |

## D17 · Autorización para empezar

**R13 · Romero y titular del servicio · páginas 28–29**

Romero y el titular del servicio firman sólo después de B59 y B60b. B61 verifica la correspondencia del permiso con lo que se va a probar.

**Tareas vinculadas en el plan** B61 R13.

**Evidencia para el acta** · Acta conjunta con alcance, versión, lote RN08, muestra, fechas, soporte, responsables de detener y retorno. Adjuntar D08, D10, D12, B57, B59 y B60b.

**Si falta acuerdo** · Sin autorización expresa de ambas partes, continuar únicamente con ensayos internos. Un cambio de alcance requiere nueva revisión. D18 es otra etapa.

### D17-01 · ¿Qué versión y qué evidencia tienen delante para decidir si se inicia?

El acta de aceptación es de V7. El entorno muestra V8 tras un cambio posterior.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Misma candidata con evidencia completa | RN47 vincula caso, versión y resultado. RN50 limita la autorización al piloto. | B57 reúne la regresión. B59 acepta y B61 verifica la coincidencia. | B57 R13, B59 R13, B61 R13 |
| B · Hay un cambio posterior | RN47 obliga a revisar la nueva candidata y repetir verificaciones. | Reabrir B57 y B59. No iniciar B63 con la autorización anterior. | B57 R13, B59 R13, B63 R14 |
| C · Faltan casos o comprobantes | RN47 deja el control incompleto aunque la demostración funcione. | Completar B57 y B59. B61 espera evidencia válida. | B57 R13, B59 R13, B61 R13 |

**Recomiendo A** · Los resultados de otra versión no certifican la que se va a entregar a Romero.

**Registrar** · Identificador de candidata, lote, actas B57 y B59, ocho críticos y 37 pruebas.

### D17-02 · ¿Qué actividades autorizan exactamente las dos partes?

Se propone compartir el enlace con clientes o guardar una lista de interesados para después.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Sólo ejercicios internos de Coevo | RN50 no concede permiso para iniciar el ensayo con Romero. | B61 queda pendiente y B63 no comienza. | B61 R13, B63 R14 |
| B · Ensayo acotado con Romero | RN50 permite sólo esta prueba. RN24 y RN28 excluyen envío y captación. | B61 verifica D08, D10 y D12. B63 sólo usa la muestra acordada. | B61 R13, B63 R14 |
| C · Tráfico productivo o contactos reales | RN50 reserva producción para D18. RN28 requiere otro alcance. | No ampliar B61. Replanificar D06, validación distribuida y D18. | B61 R13 |

**Recomiendo B** · La firma debe describir quién participa, los doce casos y los límites del entorno.

**Registrar** · Participantes por rol, agencia, versión, fechas y exclusiones expresas.

### D17-03 · ¿Quién puede detener la prueba y cómo se retoma el trabajo manual?

Se presenta como vigente una oferta retirada. El soporte principal no responde.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Detener, preservar y volver al circuito probado | RN47 detiene el ensayo. RN45 reconcilia la cartera y RN03 activa el escalamiento. | B60b y B57 demuestran AC3. B61 identifica quién detiene B63 y coordina retorno. | B60b R13, B57 R13, B61 R13, B63 R14 |
| B · Seguir hasta la próxima reunión | RN16 y RN47 impiden continuar con información errónea. | Interrumpir B63 y revisar B55 y B59 antes de reanudar. | B63 R14, B55 R12, B59 R13 |
| C · No hay suplente ni retorno probado | RN03 y RN48 quedan sin evidencia operativa suficiente. | Completar B60a y B60b. Repetir B57 y posponer B61. | B60a R11, B60b R13, B57 R13, B61 R13 |

**Recomiendo A** · La detención no puede depender de localizar a una única persona mientras persiste el riesgo.

**Registrar** · Rol autorizado de cada parte, suplente, canal de emergencia y criterio para reiniciar.

### D17-04 · ¿Existe conformidad expresa de ambas partes para estas condiciones y fechas?

Romero confirma verbalmente. Falta la firma del titular del servicio o la ventana ya venció.

| Opción | Qué cambia en las reglas | Acción sobre el backlog | Tareas y sprints |
| --- | --- | --- | --- |
| A · Autorización incompleta o condicionada | RN50 no habilita el inicio. RN47 conserva la condición sin cerrar. | B61 registra el pendiente y mantiene B63 bloqueado. | B61 R13, B63 R14 |
| B · Ambas partes confirman el alcance vigente | RN50 habilita sólo el ensayo firmado tras la aceptación. RN47 exige evidencia válida. | B61 verifica las dos firmas después de B59 y B60b. Sólo entonces iniciar B63. | B61 R13, B59 R13, B60b R13, B63 R14 |
| C · Una parte rechaza o retira el permiso | RN50 deja sin autorización esta ejecución. RN03 activa la comunicación interna. | Cancelar o detener B63. Documentar el motivo y revisar condiciones antes de otra D17. | B63 R14 |

**Recomiendo B** · Separar la conformidad comercial del permiso formal impide dar por iniciado un piloto condicionado.

**Registrar** · Dos referencias de firma, fechas de vigencia y acta de verificación B61.

**Pruebas relacionadas para revisar con el equipo**

| ID | Prueba | Resultado exigido en R14 |
| --- | --- | --- |
| AC1 | Acceso a funciones aplazadas | Probar accesos directos y tareas de seguimiento, importación, avisos y video. No se aceptan, ni se guardan contactos ni se envían mensajes. |
| AC2 | Salida sin pedido | Intentar asociar un pedido o un teléfono de cliente. Rechazar el camino excluido. La simulación sin datos personales revalida la ficha y no contacta. |
| AC3 | Planilla y canal manual | Cruzar once referencias, responsable, momento, baja y constancia por canal. Un canal sin prueba queda pendiente. Ensayar retorno sin reactivar ofertas. |
| PR46 | Restauración conjunta | Recuperar SQL, objetos y ZEN. Verificar permisos, ofertas, trabajos y copias revocadas. Repetir con avisos al activar E06. |

