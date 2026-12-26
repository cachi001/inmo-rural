# Coevo Inmobiliarias · Revisión de seguridad de la arquitectura y la infraestructura

**Análisis para decidir.** No cambia R14-S6 ni autoriza el piloto. Redactada el 26 de diciembre de 2026.

## Alcance y límites

- **Revisado:** arquitectura R3 y especificación R14-S6 (reglas, módulos, API, modelo de datos), laboratorio de infraestructura R3 y auditoría de la aplicación actual.
- **No es una prueba de penetración.** No se atacó ni se ejecutó ningún sistema.
- **La infraestructura del piloto no existe todavía.** No hay en este repositorio configuración de NGINX, Dockerfiles ni compose de producción. Sus puntos son huecos de diseño.
- **La aplicación actual no se volvió a revisar.** Lo que se dice de ella viene de la auditoría (en [planillas y auditoría](anexos/planillas-y-auditoria.zip)) del commit `21a9866`; puede haber cambiado.
- "No encontré" significa que no apareció al buscar en los documentos de R14-S6. Puede estar resuelto en otra parte.

## Dictamen

El diseño **controla bien quién puede hacer qué** entre agencias. Lo que falta es casi todo lo que protege **la plataforma que lo ejecuta**: acceso de administradores, transporte, secretos, base de datos, respaldos, dependencias y respuesta a incidentes. Recomiendo cerrar los puntos P0 antes de cargar datos reales.

## Lo que ya está bien planteado

| Control | Referencia |
| --- | --- |
| La API comprueba sesión, agencia activa y vínculo local en cada acción; la revocación rige en la siguiente | RN05, RN06, E01 |
| PostgreSQL privado, y el navegador no llega a la base ni al motor de reglas | RN46 |
| Respuesta 404 neutra, sin revelar si existe un recurso ajeno | Contratos |
| Claves de idempotencia y versión esperada contra repeticiones y cambios simultáneos | RN48 |
| Fotos originales privadas, copia sin metadatos de ubicación y sin caché compartida | E07, E04_03 |
| Cupos con respuesta 429 en las 49 operaciones de la API | openapi.json, B91 |
| Trazas sin teléfonos, mensajes ni coordenadas | B85 |
| Si no se puede verificar un permiso, no se entrega contenido (503) | Arquitectura R3 |

## Falencias y mejoras

**P0:** antes de usar datos reales. **P1:** antes de abrir el piloto. La prioridad es una propuesta.

```mermaid
flowchart LR
  V["Visitante anónimo"] -->|"S05, S08"| N["NGINX"]
  U["Personal de agencia y plataforma"] -->|"S01, S02"| N
  N -->|"S03, S06"| A["API"]
  A -->|"S04"| D[("PostgreSQL")]
  A -->|"S07"| O[("Fotos")]
  D -->|"S09"| B["Respaldos"]
```

| ID | P | Falencia | Riesgo | Qué hacer | Cómo comprobarlo |
| --- | --- | --- | --- | --- | --- |
| S01 | P0 | No encontré segundo factor (MFA) para ningún perfil | Una contraseña robada de R o de P da control de una agencia o de la plataforma | MFA obligatorio en Clerk para P y R; recomendable para O y S. La API debe exigirlo en acciones sensibles | Sin segundo factor, suspender una agencia o gestionar vínculos se rechaza |
| S02 | P1 | No se fija cómo valida la API el token: emisor, audiencia, origen autorizado y duración | Se podría aceptar un token emitido para otra aplicación o seguir usando uno robado | Validar firma, `iss`, vencimiento y `azp` o audiencia; sesiones cortas | Pruebas con token vencido, de otra instancia y de otro origen |
| S03 | P0 | No encontré TLS, HSTS, CORS, CSRF ni cabeceras de seguridad | Interceptación, contenido inyectado o llamadas desde sitios ajenos | HTTPS obligatorio con HSTS; CORS con lista cerrada; CSP; si la web usa cookies, protección CSRF | Revisión automática de cabeceras y pedido desde un origen no permitido |
| S04 | P0 | El aislamiento entre agencias depende de la aplicación; no encontré roles de base ni seguridad por fila | Un solo error en una consulta expone datos de otra agencia | Usuario de base sin privilegios de dueño, distinto para API, trabajador y migraciones; evaluar seguridad por fila (RLS) | Consulta sin filtro de agencia con el usuario de la API no devuelve datos ajenos |
| S05 | P1 | Los cupos se reparten por agencia y operación; no encontré un límite por origen para anónimos | Un solo visitante puede agotar el cupo público de una agencia o copiar su catálogo | Límite por IP en NGINX, además del cupo por agencia; tamaño máximo de página y de ventana del mapa | Saturar desde un origen y consultar desde otro |
| S06 | P0 | No hay definición de dónde viven los secretos ni cómo se rotan | Una clave filtrada en el repositorio o la imagen da acceso a base, fotos o identidad | Secretos fuera del código e imágenes, distintos por entorno, con rotación y escaneo en cada cambio | El escaneo falla ante una clave de prueba; ensayar una rotación |
| S07 | P1 | La carga acepta JPEG o PNG; B86 pide control de tamaño, pero no encontré límites de bytes ni de dimensiones | Una imagen armada para expandirse agota memoria del trabajador | Límite de bytes en NGINX y API y de píxeles antes de decodificar; comprobar el contenido real y volver a codificar | Archivo gigante, extensión falsa e imagen de dimensiones extremas se rechazan |
| S08 | P1 | El comprobante de invitación es un texto de 1 a 150 caracteres, sin exigencia de azar, y quien invita elige el vencimiento sin máximo declarado | Invitaciones adivinables o válidas durante meses | Generarlo en el servidor con al menos 128 bits, guardar sólo su huella y limitar la vigencia | Vencido, reutilizado y adivinado se rechazan |
| S09 | P0 | Hay ensayo de restauración (B54, B94), pero no encontré cifrado, control de acceso ni copia fuera del servidor | Se filtra la base entera desde un respaldo, o se pierde junto con el servidor | Respaldos cifrados, en otro lugar, con acceso separado y retención definida | Restaurar desde la copia externa con la clave custodiada |
| S10 | P1 | No encontré que el registro de actividad sea inalterable ni que se registren accesos denegados | No se puede probar qué pasó ni detectar un intento de cruce entre agencias | El usuario de la API sólo inserta actividad; registrar y alertar denegaciones repetidas y acciones de P, OP-P y OP-D | Intentar modificar un registro falla; los rechazos repetidos disparan alerta |
| S11 | P1 | No encontré control de dependencias ni de imágenes; el laboratorio usa etiquetas móviles (`node:24-alpine`, `redis:8-alpine`) | Entra una versión vulnerable o distinta sin que nadie la apruebe | Versiones e imágenes fijadas por resumen, escaneo bloqueante y contenedores sin root | La integración falla ante una vulnerabilidad crítica |
| S12 | P1 | RN47 detiene el piloto ante un incidente, pero no define contención, aviso ni plazos | Respuesta improvisada ante una filtración | Procedimiento con responsables: cortar sesiones, rotar claves, preservar evidencia y avisar | Simulacro con tiempos registrados |
| S13 | P1 | No encontré el encuadre legal de los datos personales (correos, identidades, ubicaciones privadas) | Incumplimiento y falta de reglas de conservación y borrado | Validar con un profesional las obligaciones de la Ley 25.326 y el uso de proveedores en el exterior | Dictamen y tabla de retención aprobados |

El diseño prevé **una sola instalación**: una caída del servidor detiene todo. La especificación lo reconoce. Es un riesgo de disponibilidad a aceptar de forma explícita en D08.

### Laboratorio de infraestructura

Está bien aislado: red interna, sin puertos publicados y datos efímeros. La contraseña escrita en el archivo y Redis sin contraseña son aceptables **sólo ahí**. No debe usarse como base del compose del piloto.

## Orden de trabajo

Se ordena por prioridad y, dentro de cada una, por el sprint en que la tarea relacionada de S6 construye esa parte.

### Primero las P0

| Orden | Falencia | Sprint y tarea | Se da por hecha cuando |
| --- | --- | --- | --- |
| 1 | S06 Secretos | R02 · B10 | Los servicios arrancan sin claves en el código ni en las imágenes, y el escaneo detecta una de prueba |
| 2 | S04 Aislamiento en la base | R02 · B12 | La API usa un usuario limitado y está decidido si habrá seguridad por fila |
| 3 | S03 HTTPS, CORS y cabeceras | R03 · B11 | NGINX y la API pasan la revisión de cabeceras y rechazan un origen ajeno |
| 4 | S01 Segundo factor | R04 · B15 | P y R no pueden hacer acciones sensibles sin MFA |
| 5 | S09 Respaldos | Decidir en R02; probar en R11 · B54 | Se restaura desde una copia cifrada y externa |

S06 va primero porque los demás puntos usan claves. S04 y S09 se deciden al principio porque cambiarlos con la base construida cuesta más.

### Después las P1

| Orden | Falencia | Sprint y tarea |
| --- | --- | --- |
| 6 | S11 Dependencias e imágenes | R03 · B83 |
| 7 | S10 Registro y accesos denegados | R03 · B85; alertas en R12 · B92 |
| 8 | S02 Validación del token | R04 · B15 |
| 9 | S08 Invitaciones | R04 · E01 |
| 10 | S07 Límites de imágenes | R07 · B86 |
| 11 | S05 Límite por origen | R10 · B91 |
| 12 | S13 Datos personales y ley | Consultar temprano; cerrar antes de datos reales |
| 13 | S12 Respuesta a incidentes | Antes de R13 · B57 |

Las horas de estas mejoras **no están estimadas** ni incluidas en el plan de S6. Sumarlas puede mover los sprints.

## Aplicación actual

No está publicada (confirmado el 26 de diciembre de 2026), así que estos puntos no exponen hoy a usuarios. Deben resolverse o verificarse **antes de publicarla**. Según la auditoría del commit `21a9866`:

| Hallazgo | Problema |
| --- | --- |
| H30 (P1) | El contenedor de fotos es público y ocultar una ficha no retira sus imágenes |
| H29 (P0) | Dos pantallas de ensayo responden en producción |
| H32 (P1) | Sin base de datos, la compilación pública muestra el catálogo de muestra |
| H05 (P0) | Una ficha oculta todavía se puede ofrecer con su enlace |
| H25 (P0) | Preparar un video puede mover el punto publicado |

