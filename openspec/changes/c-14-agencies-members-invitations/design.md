# Diseño

## Context

C-04 dejó la sesión validada y el permiso por agencia. Lo que condiciona este diseño:

- La API nunca llama a Clerk y no tiene su clave secreta; hoy la tiene solo la web.
- El rol `inmorural_plataforma` existe sin inicio de sesión: lo habilita la ficha que lo use, que es esta.
- `persona` no guarda el correo. El registro público de Clerk está abierto.
- M12 pide cuatro estados; la base admite `activa` y `suspendida`.
- No hay proveedor de correo propio.

## Goals / Non-Goals

**Goals:** que ningún paso deje una inmobiliaria o una cuenta a medias, y que una contraseña temporal no sirva para operar ni quede escrita en ningún lado.

**Non-Goals:** sincronizar perfiles con Clerk, usar sus organizaciones o invitaciones, y resolver el límite general de pedidos (C-18).

## Decisions

### 1. La contraseña temporal se entrega en persona (aprobada el 2026-12-28)
La API la genera con el generador seguro del sistema (20 caracteres sin símbolos confundibles) y la devuelve una sola vez, con `Cache-Control: no-store`. Quien da el alta la pasa por el medio que use.

*Alternativas:* mandarla por correo exige un proveedor nuevo y contradice M11.

### 2. El cambio obligatorio lo controla la API
Una tabla `acceso_temporal` tiene una fila por persona con la contraseña sin cambiar: persona, agencia que la emitió, quién y vencimiento. Nunca la contraseña. `exigir` y `exigir_administrador` rechazan con 403 mientras exista la fila. `PUT /me/clave` rechaza la temporal (la reconoce por su huella; si venció, solo admite la que la persona ya eligió al recuperarla), la cambia, cierra las otras sesiones y borra la fila.

*Alternativas:*
- Marcarla como comprometida en Clerk (`set_compromised`): la documentación no aclara si el ingreso se rechaza o queda pendiente, ni si se puede deshacer, y no maneja vencimiento.
- Cambiarla desde el navegador: la API no podría saber si de verdad cambió.

La contraseña nueva pasa por la API, así que ese campo se declara secreto y se prueba que no aparezca en errores, registros ni trazas. Quien use «Olvidé mi contraseña» antes del cambio deja esa contraseña como definitiva (aprobado el 2026-12-28): la web la manda a `PUT /me/clave` y la API la acepta porque no coincide con la huella (SHA-256) de la temporal.

**Antes de elegir la contraseña se confirma el correo (aprobada el 2026-12-28).** Clerk manda un código a la dirección de la cuenta y la API no acepta `PUT /me/clave` hasta que figure confirmada por la propia persona (403, sin cambiar el contrato). Quien dio el alta conoce la contraseña temporal pero no recibe ese código, así que no puede completar el primer ingreso ni quedarse con la cuenta. No es una invitación: la contraseña temporal se sigue entregando en persona. Cierra la falla que encontró la prueba 9.5.

**Con el correo confirmado no hay otra contraseña temporal (aprobada el 2026-12-28).** La confirmación queda en Clerk aunque la persona no llegue a elegir su contraseña; con otra temporal, quien la pide podría elegirla en su lugar. El reemplazo responde 409 sin tocar el plazo. Si otra inmobiliaria suma a alguien que salió en ese estado, se pone una contraseña que nadie conoce y se responde «cuenta existente». En los dos casos la persona entra con «Olvidé mi contraseña».

### 3. Quien ya tiene cuenta se vincula por correo verificado (aprobada el 2026-12-28)
Se busca la cuenta en Clerk por correo exacto y se acepta solo si lo verificó la propia persona. **Uno creado por la API no cuenta como verificado:** Clerk lo marcaría así por defecto, y un encargado podría crear la cuenta de otra persona, elegir la contraseña y heredar el acceso cuando otra inmobiliaria sume ese correo. Por eso las cuentas se crean con el correo reservado, y queda verificado cuando la persona confirma un código.

Probado con Clerk de desarrollo el 2026-12-28: una cuenta reservada ingresa con la contraseña temporal; al cambiarla, la temporal se rechaza; una contraseña filtrada no se admite; y confirmar un código de ingreso por correo deja la dirección verificada por la persona. La recuperación de contraseña se comprobó en el navegador (tarea 9.2). Sin esa condición, alguien podría registrar un correo ajeno y recibir el acceso de otra persona. No se tocan su contraseña ni su nombre. El encargado se entera de que el correo ya tenía cuenta: es inevitable, porque no recibe contraseña.

Tres casos más, resueltos al cruzar altas y equipo (2026-12-28):

- **No terminó el primer ingreso que le dio otra inmobiliaria, y sigue vinculado:** 422, aunque el correo esté verificado. Quien lo sumó conoce la contraseña y podría elegir la definitiva; vincularlo le daría también el acceso nuevo.
- **No lo terminó y ya no está en ninguna:** se le emite otra contraseña y la anterior deja de servir. Nunca a quien administra la plataforma.
- **Vuelve a la misma inmobiliaria con su propia contraseña:** se lo reconoce aunque no haya confirmado el correo.

### 4. La API recibe la clave secreta de Clerk (aprobada el 2026-12-28)
Hace falta para crear usuarios y cambiar contraseñas. Va en un volumen propio, montado solo en la API, y se lee al arrancar como los demás secretos. Un único módulo (`auth/cuentas.py`) la usa y expone cinco acciones: buscar por correo, crear, cambiar la contraseña, comprobar si una contraseña es la actual y ver si la cuenta tiene otros medios de ingreso. Las llamadas se confirmaron con la especificación publicada por Clerk (2026-11-18). No admite rutas ni parámetros libres.

Se usa la biblioteca estándar, como en `cargar_claves.py`, con plazo corto y sin seguir redirecciones. Sin claves reales, el entorno de ensayo usa un reemplazo local y la API lo indica al arrancar.

*Alternativa:* que la web cree los usuarios. Se descarta porque el permiso lo decide la API.

### 5. Las solicitudes van en su propia tabla
`solicitud_alta` guarda pendiente, aprobada o rechazada. `agencia` sigue con `activa` y `suspendida`. La pantalla muestra los cuatro estados de M12: pendiente, habilitada, suspendida y rechazada.

Así un envío anónimo no crea inmobiliarias, no reserva direcciones web y no obliga a revisar cada consulta que hoy filtra por `activa`. **Cambia la forma prevista en M12, no su resultado.**

*Alternativa:* agregar los dos estados a `agencia`, que es lo que sugiere M12.

### 6. El alta se hace en tres pasos que se pueden repetir
1. Se valida todo y se anota el comando pendiente.
2. Fuera de toda transacción, se busca o crea el usuario en Clerk, con la clave de la operación en sus datos privados.
3. En una transacción se crean agencia, persona, vínculo, acceso temporal y actividad, y se confirma el comando.

Si falla el paso 3 queda una cuenta sin permisos. El reintento la reconoce por la marca y le pone otra contraseña, en vez de tomarla por una cuenta ajena. No se abre una transacción durante la llamada porque la API tiene solo tres conexiones de escritura.

### 7. Plataforma con su propio usuario de base
`inmorural_plataforma` pasa a iniciar sesión, con clave propia y una conexión por réplica. Gana leer los datos de contacto de las agencias, y leer y resolver solicitudes. Sigue sin ver cartera ni equipo: el nombre del encargado inicial sale de la solicitud. R14-S6 limitaba a P a identificador, estado y versión; las maquetas de C-04 muestran además localidad, encargado y contacto, y m2 lo aprobó el 2026-12-28.

De los comandos ve solo los propios. Para reactivar, una función responde si la agencia tiene un encargado activo, sin mostrar el equipo.

La API gana agregar personas y solicitudes, y nada sobre leer solicitudes.

### 8. Último encargado
Cada cambio de equipo bloquea primero la fila de la agencia y después cuenta los encargados activos. Dos bajas simultáneas quedan en fila.

### 9. Contrato

| Operación | Ruta | Quién | Cambio |
|---|---|---|---|
| E01_01 | `GET /me` | Sesión | Agrega `clave_temporal`: `vigente` o `vencida`; ausente si no hay nada pendiente |
| E01_02 | `POST /agencias` | P | Recibe `encargado` y devuelve el acceso |
| E01_03 a E01_05 | sin cambio de ruta | P / equipo / R | La agencia cambia `contacto` por `whatsapp` y `correo`, y suma provincia, localidad, matrícula y dirección |
| E01_06 a E01_10 | invitaciones | | Se eliminan |
| E01_11 y E01_12 | miembros | R y O / R | Agregan `clave_temporal`, solo visible para R |
| E01_13 | cambios de un miembro | R | Sin cambios |
| E01_14 | `POST /solicitudes` | Público | Nueva |
| E01_15 | `GET /solicitudes` | P | Nueva |
| E01_16 | `POST /solicitudes/{solicitudId}/resolucion` | P | Nueva |
| E01_17 | `GET /agencias` | P | Nueva; con contacto, encargado inicial y si el encargado inicial todavía no cambió su contraseña |
| E01_18 | `POST /agencias/{agenciaId}/miembros` | R | Nueva |
| E01_19 | `POST /agencias/{agenciaId}/miembros/{miembroId}/clave` | R | Nueva |
| E01_20 | `PUT /me/clave` | Sesión | Nueva |
| E01_21 | `POST /agencias/{agenciaId}/clave-inicial` | P | Nueva |

`E01_14` responde lo mismo para un correo nuevo y uno con solicitud pendiente. El alta manual guarda también una solicitud ya aprobada: así las dos altas comparten el camino y la plataforma obtiene de ahí el encargado inicial. Los números eliminados no se reutilizan. La tabla `invitacion` queda sin uso y la API pierde el permiso sobre ella; borrarla sería otro cambio, porque `membresia` la referencia.

### 10. Provincias y localidades
Una copia de Georef, reducida a identificador y nombre, se guarda en `packages/georef` con su fecha y fuente. La web muestra las listas y la API valida contra la misma copia, sin llamar a un servicio externo. C-06 puede usarla para los inmuebles.

### 11. Freno a la solicitud pública
NGINX limita `POST /api/v1/solicitudes` por dirección de origen: cinco seguidas y después una por minuto, que es el ritmo más bajo que admite. Cinco por hora, lo pensado al principio, exigiría un módulo aparte. No se agrega un CAPTCHA, que sería otro proveedor.

## Risks / Trade-offs

- **[La clave secreta de Clerk en la API permite tomar cualquier cuenta]** → volumen propio, un solo módulo con acciones cerradas y prueba de que no aparece en imágenes ni registros.
- **[Quien da el alta conoce la contraseña temporal]** → no sirve para operar, vence y se cierran las otras sesiones al cambiarla. Queda una ventana: esa persona podría entrar primero y elegir la contraseña. Clerk puede pedir además un código por correo en un equipo nuevo; no se cuenta con eso como control.
- **[Quien da el alta intenta completar el primer ingreso]** → la API exige el correo confirmado con un código que solo llega a su dueño. Quedan dos casos aceptados: si quien da el alta también lee ese correo, puede hacerlo, porque ya controla la dirección; y si entra con la temporal justo entre que la persona confirma el código y guarda su contraseña, ambos con sesión a la vez.
- **[Quien dio el alta conserva una sesión abierta]** → al elegir la contraseña se rechaza un token emitido antes que la temporal vigente. Queda una ventana: si la persona termina su ingreso antes de que venza ese token (un minuto), todavía sirve hasta vencer.
- **[Quien dio el alta deja otra entrada en la cuenta]** (un correo, un dispositivo o Google) → el primer ingreso no se completa si la cuenta tiene algo más que su correo y su contraseña. Hay que limpiarla desde el panel de Clerk.
- **[Reintentar con Clerk caído]** → renovar una contraseña temporal mueve el plazo antes de llamar a Clerk; si Clerk falla, una temporal vencida vuelve a servir siete días. Hallazgo bajo, sin corregir: solo con el correo sin confirmar, y quien la conoce no recibe el código.
- **[Recuperada y vencida]** → la API reconoce la recuperada porque es la actual y no es la temporal. Quien conoce la temporal, puede abrir sesión y la cambia desde Clerk, podría completar un ingreso vencido. Hallazgo bajo, aceptado: exige el correo ya confirmado por su dueño y un primer ingreso sin terminar.
- **[Muchas altas a la vez]** → se atienden de a una y esperan hasta cuatro; el resto recibe 429, para no ocupar la API de las demás inmobiliarias.
- **[Solicitud con el correo de otra persona]** → la pantalla de aprobación avisa que los datos no están comprobados. Una segunda solicitud con el mismo correo no se guarda ni se le informa a la plataforma.
- **[La persona no recibe el código]** → no puede completar el primer ingreso; el correo tiene que existir y ser suyo.
- **[Clerk caído]** → no hay altas ni cambios de contraseña; lo demás sigue.
- **[Varias personas detrás de una misma dirección]** → comparten el límite de solicitudes; el valor se ajusta al medir. Al desplegar hay que comprobar que NGINX vea la dirección real y no la de un intermediario.
- **[Configuración de Clerk]** → requisitos en cada instancia: Google y demás ingresos externos apagados, y la edición del correo restringida para las personas. La API lo controla en el primer ingreso, pero no después.
- **[Dos altas del mismo correo en réplicas distintas]** → solo durante un cambio de versión. Una termina en 409 y se repite.
- **[Datos personales en solicitudes]** → visibles solo para la plataforma. Su plazo de borrado depende de S13.

## Migration Plan

1. Pull request del contrato, solo.
2. Migración que agrega tablas, columnas opcionales y permisos. `agencia.contacto` se reparte en `correo` (si tiene «@») o `whatsapp`, y se conserva durante esta versión para poder volver atrás. Las agencias existentes quedan sin los datos que falten hasta que se editen.
3. `usuarios.py` crea la clave de plataforma y `cargar-claves-clerk.sh` copia la secreta al volumen de la API. Hay que volver a correrlo en cada entorno.
4. **Vuelta atrás:** la versión anterior funciona con el esquema nuevo, pero no exige el cambio de contraseña. Antes de volver hay que revisar los accesos temporales pendientes.

## UI Mockups

- Design system revision: 6
- Decision: yes (2026-12-28)
- Mockups: [mockups/index.html](mockups/index.html), 30 pantallas y estados
- Approval: approved (2026-12-28, by user), igualadas a las maquetas de C-04
- Preview: rendered (2026-12-28, `mockups/previews/`, 390x844 y 1440x900)
- Referencia: [maquetas de C-04](../archive/2026-12-27-c-04-auth-clerk-authz/mockups/index.html). Se agrega solo lo que ellas no muestran: motivos, errores, vencimiento y cambios de perfil.
- Visual verify: differences (2026-12-28), capturas en `mockups/verify/`, tomadas sobre `ca08beb`

Cambios pedidos y aprobados por el usuario el 2026-12-28, que mandan sobre las maquetas de C-04 en el panel:

- Fondo gris muy claro, sin flecha junto al perfil y menú desplegable en el celular.
- Buscador, filtros sin cantidades y acciones de cada fila en un menú (no estaban en la ficha).
- La lista usa todo el ancho; el detalle va en dos columnas en computadora.
- «Agregar persona» y su contraseña temporal van en una ventana emergente, con la explicación del perfil elegido en lugar de la lista de los tres.
- El código y la contraseña nueva tienen «Cerrar sesión»: sin eso no se podía salir a mitad del primer ingreso.
- El código de «Olvidé mi contraseña» y el de equipo nuevo usan los seis casilleros de la pantalla `codigo` de C-04, con «Reenviar el código».

### Comparación con las maquetas (9.3)

Se compararon a simple vista las 30 pantallas en teléfono y escritorio, con una API simulada y sin Clerk real. Sin fallas que frenen, desbordes ni errores de consola inesperados.

| Nivel | Pantalla | Diferencia | Estado |
|---|---|---|---|
| Importante | Lista de administración, si fallan las solicitudes | Decía que no había ninguna y las contaba en cero | Corregida después de las capturas, con prueba |
| Importante | `miembro-temporal` | No mostraba cuándo vence la contraseña | Corregida después de las capturas: `Miembro` suma `clave_vence_en`, que solo ve el encargado |
| Menor | `solicitud`, `rechazada` | Suma el aviso de datos sin comprobar, por la revisión de seguridad | Se mantiene; se corrigió el espacio |
| Menor | Portada | El enlace «Registrala» usaba el azul del navegador | Corregida después de las capturas |
| Menor | `solicitud-ocupada` | «Datos» sigue visible arriba del error | Se mantiene |
| Menor | `miembro-temporal` | Muestra el aviso de que quitar no se deshace, y «Cancelar» | Se mantiene |
| Menor | `clave-error` | Conserva la ayuda «Mínimo 15 caracteres» | Se mantiene |
| Menor | Equipo y cuenta | Perfiles y estados en masculino: el sistema no guarda el género | Se mantiene |
| Menor | Formularios, primer ingreso y solicitud | Letra de 16 px en los campos y de 13 px en algunas bajadas; «Ingresar» de 40 px en `/registrar` | Se mantiene |

No se capturaron la lista vacía con solicitudes sin cargar, el cambio de contraseña sin confirmar en `/ingresar` ni la pantalla general de error.

## Open Questions

1. ¿Cuánto tiempo se conservan las solicitudes resueltas? Se define con S13, antes de cargar datos reales.
