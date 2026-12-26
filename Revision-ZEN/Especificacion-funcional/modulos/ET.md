# ET | Coordinación de decisiones y tolerancia a fallas

[Índice](../LEEME.md) · [Políticas](../../ZEN/Politicas.md) · [Versiones y persistencia](../datos/Modelo.md) · [Lista completa de trabajos](../../Backlog-MVP/Backlog-MVP-Coevo.md)

ET es trabajo transversal a los nueve módulos. El equipo de plataforma empaqueta el SDK, verifica el lote y administra el despliegue. Producto y Romero son responsables de las políticas comerciales. Quien edita una regla no obtiene facultad para aprobar una publicación o confirmar un aviso. En el MVP no se habilita edición desde el panel.

## R2 · Secuencia de control

1. Validar sesión, agencia, vínculo, permiso y pertenencia del recurso. Resolver un reintento confirmado antes de volver a evaluar, previa verificación de la autorización actual.
2. Obtener los hechos comerciales desde la API o el trabajador. Validar tipos, campos permitidos y vigencia del paquete por agencia. Determinar si la acción requiere ZEN.
3. Evaluar sólo entradas válidas. Rechazar salidas fuera del catálogo y resultados contradictorios con los límites duros. En sombra, informar la diferencia y no ejecutar el efecto candidato.
4. Al confirmar comprobar versiones, validez del contacto, permisos y vigencia del recurso según corresponda. Usar transacción para los cambios de dominio y su evidencia. Si la escritura queda incierta, consultar ET_01 y conciliar antes de repetir.
5. Al restaurar el servicio, recuperar el manifiesto y comprobar que las versiones de las imágenes y los modelos sean compatibles. Reprocesar sólo pendientes cuya elegibilidad pueda demostrarse.

## Aceptación del trabajo transversal

| ID | Sprint | Criterio 1 | Criterio 2 | Dependencias |
| --- | --- | --- | --- | --- |
| B09 | S02 | La matriz contiene versión, entrada, resultado y evidencia por hallazgo. Se repiten los ocho escenarios sobre datos de prueba. | Un fallo abierto bloquea el avance a la versión siguiente. La contención sólo vale si la ruta afectada queda inaccesible. | B01, B02, B03, B04, B05, B06, B07, B08 |
| B10 | S03 | En un entorno limpio arrancan NGINX, web, API y PostgreSQL con PostGIS. La guía explica cómo preparar datos sintéticos. | Al reiniciar la API los datos persisten. Las pruebas distinguen servicio iniciado de servicio listo y no exponen la base al navegador. | B09, D02 |
| B11 | S03 | Una lectura de prueba recorre NGINX, Next.js y la API por rutas diferenciadas. Se comprueban respuesta válida y error conocido. | La web no requiere acceso directo a la base. Si la API no responde, muestra indisponibilidad sin datos simulados. | B10 |
| B12 | S03 | Sobre una base limpia se verifican la extensión espacial, referencias por agencia, versiones y relación inmueble-oferta. | Una segunda ejecución no duplica registros. Ante una migración interrumpida se recupera el estado comprobado y se concilian recuentos. | B10, D02 |
| B75 | S07 | En la imagen Linux objetivo, API y trabajador cargan el mismo paquete y superan casos conocidos sin red. Se fijan SDK, arquitectura y versiones. | Un archivo alterado, nodo no admitido o dependencia nativa ausente frena la nueva versión. Sigue disponible la última versión sana. | B10, B11, B17, D02 |
| B76 | S07 | Dos agencias con el mismo identificador de oferta usan sus políticas asignadas. Falta de asignación, tipo inválido o salida inesperada bloquean la decisión. | Persistir sólo versión, huella y códigos en el comando o aviso. Un reintento confirmado devuelve el mismo resultado sin ejecutar la regla otra vez. | B75, B12 |
| B78 | S07 | En el adaptador, forzar error, demora y paquete inválido. Las acciones obligatorias se detienen. La ruta de ocultación queda independiente. | Restaurar el paquete aprobado anterior, comprobar huellas y repetir casos. Registrar divergencias en modo sombra sin efectos ni entradas privadas. | B77 |
| B81 | S13 | Congelar una tarea, cambiar la versión o reservar la oferta y reanudar. La API o el trabajador relee, reevalúa o anula antes del efecto. | Con ZEN indisponible los trabajos afectados esperan con límite y alerta. Descartar, ocultar, dar de baja y reservar siguen disponibles. | B78, B80 |
| B82 | S13 | Ejecutar una muestra sintética por agencia, modelo y versión en el adaptador. Registrar discrepancias, duración y errores sin crear efectos reales. | Clasificar y resolver cada discrepancia bloqueante y entregar evidencia para D12. Las pruebas integradas se repiten en B55 y B57. | B81 |
| B48 | S14 | Al interrumpir y reanudar el procesamiento de una marca sólo queda un efecto por clave. Se registra cada intento. | Agotados los reintentos, la tarea queda visible para conciliación y no se informa éxito. No se envían mensajes automáticos. | B46 |
| B54 | S16 | Se restauran base, versiones de objetos y permisos. Se cotejan conteos, importes, referencias y archivos privados por agencia. | Se anotan punto recuperado, duración y faltantes. Una diferencia sin explicar o una meta incumplida impide usar datos reales. | B12, B27, B31, B48, D08 |
| B55 | S16 | En pruebas se interrumpe mapa, autenticación, API y respuesta de escritura. La lista sólo sigue si dispone de datos comprobables. | Los registros correlacionan la petición sin datos privados. Se avisa al responsable y se concilia antes de reintentar un resultado incierto. Una falla de ZEN sólo detiene las decisiones que lo necesitan. | B11, B15, B35, B38, B48, B82, D08 |
| B57 | S17 | Se ejecutan los ocho críticos y A01 a A14 con dos agencias, dos teléfonos, reservas simultáneas y baja de permisos. Cada caso tiene evidencia. | Se comprueban enlaces antiguos, cachés, QR, descargas, avisos y lista por canal. Se registran y bloquean fallos de importe, vigencia, privacidad o aislamiento. Repetir las pruebas R2 con ambas agencias y la versión candidata. | B17, B39, B47, B50, B52, B53, B54, B55, B82 |
| B59 | S18 | Cada defecto bloqueante tiene prueba de corrección o aislamiento validado. Se cotejan versiones y se ejecuta la batería completa tras el último cambio. | Si quedan fallos críticos, la versión no se habilita aunque finalice el sprint. Se identifica quién puede detenerla y cómo revertirla. Comprobar D12 y que cada réplica use el mismo lote. Ensayar la vuelta atrás. | B56, B57, B82, D08, D12 |
| B61 | S18 | Romero revisa doce casos anónimos, cuatro por tipo, criterios de exactitud, orden alternado y método de cronometraje. Se ensaya sin mensajes reales. | Se documenta decisión de iniciar o aplazar, permisos de datos y soporte. Sin aprobación se sigue en entorno sintético. | B39, B56, B59, B60, D08 |
| B66 | S20 | Se documenta demanda prevista, presupuesto, guardia, jurisdicción de datos y límites de interrupción. Se registra la validación adicional con otras dos agencias o la decisión de aplazar. | Un ensayo repetible de búsquedas y escrituras registra latencias, errores y saturación. Se exige aprobación antes de contratar. | B64, D11 |
| B67 | S20 | La entrada y las réplicas de web y API conservan capacidad tras perder un host. Las pruebas de salud apartan las instancias no aptas. | Se mide la vuelta a servicio normal con carga acordada. La referencia propuesta es menos de 60 segundos sin rutas a datos de prueba. | B66, D11 |
| B68 | S21 | Se aísla el primario anterior y se comprueba un único escritor, extensión espacial y recuento de operaciones confirmadas. | En la pérdida de un nodo se ensaya conmutación en hasta cinco minutos con cero confirmadas perdidas. Sin garantías se suspenden escrituras. | B67, B54, D11 |
| B69 | S21 | Se ensaya recuperar la base hasta un punto con pérdida máxima propuesta de 15 minutos y reponer el servicio en hasta cuatro horas. | Se cotejan fotos y permisos bajo la meta propia acordada para objetos. Una inconsistencia impide reabrir las descargas. | B67, B54, D11 |
| B70 | S22 | Con carga aceptada se retira un componente por vez y se comprueban conmutación, alertas, tiempos y conciliación de comandos inciertos. | Se registran interrupciones y escrituras detenidas. Cualquier duplicación, acceso cruzado o pérdida de confirmadas bloquea el cambio. | B68, B69, B55 |
| B71 | S22 | Se ensaya con copia controlada, se detienen escrituras conflictivas, se comparan referencias y se revierte la ruta de entrada. | Se reconcilian cambios recibidos durante la transición y se documentan punto de corte y autoridad de reversión. | B68, B69, B56 |
| B72 | S23 | Se reejecutan los controles de B57 con el entorno distribuido. Hay evidencia de tiempos, presupuesto, guardia y plan de vuelta. | La decisión humana queda fechada. Un umbral incumplido o una revisión pendiente mantiene el tráfico anterior. | B70, B71, D11 |
| B73 | S23 | Se habilita sólo el grupo aprobado y se reconcilian operaciones, latencia, descargas y consultas con la fuente de referencia. | Ante un criterio de parada se interrumpe el despliegue y se ejecuta la vuelta ensayada antes de sumar agencias. | B72, D11 |
| B74 | S24 | Se revisan diez días hábiles de incidentes, tiempos de recuperación, costos y pendientes sin extrapolar a una caída regional. | Se firma ampliar, mantener limitado o revertir. Una falla crítica reabre su control y pospone la expansión. | B73, D11 |

## Prueba integrada PR32

Con un candidato que devuelve una salida desconocida, interrumpir la promoción y restituir la versión anterior. Repetir la previa y las coincidencias. Comprobar la misma huella en las réplicas, ausencia de duplicados, recuperación de la cola y continuidad de las bajas. Conservar evidencia para D12.

## Aprobación

D02 condiciona los ensayos técnicos. D04 y D06 fijan las políticas por caso. D12 reúne la versión, pruebas, fecha y responsables de la habilitación. D08 y D10 siguen condicionando el piloto en los trabajos correspondientes. D11 controla la salida distribuida. Una decisión de habilitación técnica no reemplaza la aprobación comercial de una ficha.
