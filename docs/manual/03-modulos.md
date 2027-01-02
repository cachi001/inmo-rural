# 3. Catálogo de Módulos y Funcionalidades

[Índice](README.md) · Anterior: [2. Arquitectura](02-arquitectura.md) · Siguiente: [4. Procesos de negocio](04-procesos.md)

Las tablas de endpoints se generaron desde [openapi.json](../../Definitiva/anexos/openapi.json) y se contrastaron con el código: las 58 operaciones coinciden en identificador, método y ruta.

**Cómo leer las tablas**

- Todas las rutas llevan el prefijo `/api/v1`, salvo las sondas de salud.
- Los nombres en «Respuesta esperada» son esquemas del contrato.
- Los errores en común se explican en [3.1](#31-reglas-comunes-a-todos-los-módulos).
- El texto entre comillas de código al final de una regla es el valor que la API devuelve en `campos`.
- Una regla con código sin guion, como RN14, remite al dominio original.

```mermaid
---
config:
  xyChart:
    width: 900
    height: 502
    showDataLabel: true
  themeVariables:
    xyChart:
      plotColorPalette: "#7db1ee"
---
xychart-beta horizontal
    x-axis ["3.1 Reglas comunes", "3.2 Sesión y primer ingreso", "3.3 Alta de inmobiliarias", "3.4 Inmobiliaria y equipo", "3.5 Propiedades y ofertas", "3.6 Revisión y aprobación", "3.7 Visibilidad", "3.8 Reservas, ventas y alquileres", "3.9 Ubicación y contorno", "3.10 Fotos", "3.11 Catálogo, ficha y 3D", "3.12 Respuesta a consultas", "3.13 Canales externos"]
    y-axis "Operaciones" 0 --> 8
    bar [1, 2, 7, 7, 8, 4, 1, 8, 3, 5, 5, 3, 4]
```

*Figura 11. Operaciones de la API por módulo.*

```mermaid
---
config:
  xyChart:
    width: 900
    height: 570
    showDataLabel: true
  themeVariables:
    xyChart:
      plotColorPalette: "#7db1ee"
---
xychart-beta horizontal
    x-axis ["3.1 Reglas comunes", "3.2 Sesión y primer ingreso", "3.3 Alta de inmobiliarias", "3.4 Inmobiliaria y equipo", "3.5 Propiedades y ofertas", "3.6 Revisión y aprobación", "3.7 Visibilidad", "3.8 Reservas, ventas y alquileres", "3.9 Ubicación y contorno", "3.10 Fotos", "3.11 Catálogo, ficha y 3D", "3.12 Respuesta a consultas", "3.13 Canales externos", "3.14 Tareas en segundo plano", "3.15 Reapertura"]
    y-axis "Reglas" 0 --> 15
    bar [8, 9, 11, 13, 10, 13, 10, 12, 13, 8, 15, 9, 9, 5, 5]
```

*Figura 12. Reglas de negocio por módulo.*

---

## Cómo leer el contrato actualizado

La base y la propuesta tienen 49 rutas, 58 operaciones y 118 esquemas. Ambas muestran la versión 1.8.0-piloto.r14-s6. Usá el identificador de Git para distinguirlas. Las operaciones sin sesión son E01_14 y las cinco consultas públicas E04_01, E04_02, E04_03, E04_07 y E04_08.

El PR 70 modifica E02_12 para pedir difusión, E07_01 para recibir el nombre de la imagen y E07_02 para filtrar por oferta o verificar la recepción propia. La respuesta puede incluir portada y fecha del pedido. El PR 69 aporta el comportamiento del servidor y del panel.

El catálogo del PR 71 conserva la API de la base. Cambian la búsqueda, la recuperación de filtros, la presentación de fotos y la comprobación de disponibilidad antes de una consulta. [Consultar versiones](../actualizacion/versiones.md).

[Comparar versiones y fuentes](../actualizacion/versiones.md) · [Guía de carga](../actualizacion/carga.md)

## 3.1 Reglas comunes a todos los módulos

**Propósito.** Garantizar que cualquier cambio sea seguro de repetir, que nadie pise el trabajo de otro y que los errores tengan siempre la misma forma.

### Funcionalidades principales

- Registrar cada cambio junto con su clave, para poder repetir el pedido sin duplicar el efecto.
- Consultar qué pasó con un pedido cuando se cortó la conexión.
- Controlar la versión de cada dato antes de cambiarlo.
- Repartir la capacidad entre inmobiliarias y personas.
- Informar si el servicio está vivo y si puede atender.

### Reglas de negocio

- **RN-01** Toda operación que lleva `Idempotency-Key` guarda esa clave junto con el cambio, en la misma transacción: quedan los dos o ninguno. <sub>[ofertas/comandos.py](../../apps/api/inmorural_api/ofertas/comandos.py)</sub>
- **RN-02** Repetir la misma clave con el mismo pedido no repite el efecto. Con un pedido distinto responde 409. <sub>[ofertas/comandos.py](../../apps/api/inmorural_api/ofertas/comandos.py)</sub>
- **RN-03** Cada persona consulta solo el resultado de sus propias claves. <sub>[ofertas/rutas.py](../../apps/api/inmorural_api/ofertas/rutas.py)</sub>
- **RN-04** Si `X-Version-Esperada` no es la versión actual, responde 409. Cuando corresponde, incluye la versión vigente en `version_actual`. <sub>[inmorural_api/errores.py](../../apps/api/inmorural_api/errores.py)</sub>
- **RN-05** Un campo no declarado, un valor `null` o el carácter nulo invalidan el pedido (400). <sub>[ofertas/modelos.py](../../apps/api/inmorural_api/ofertas/modelos.py)</sub>
- **RN-06** Lo de otra inmobiliaria se responde igual que lo inexistente: 404. <sub>[auth/dependencias.py](../../apps/api/inmorural_api/auth/dependencias.py)</sub>
- **RN-07** Ninguna inmobiliaria ocupa más de la mitad de los lugares en curso de un tipo de pedido, salvo donde hay un único lugar: ahí se alternan los turnos. <sub>[limites/tipos.py](../../apps/api/inmorural_api/limites/tipos.py)</sub>
- **RN-08** Un pedido que no consigue lugar en su plazo se rechaza como demasiados pedidos (429). <sub>[limites/turnos.py](../../apps/api/inmorural_api/limites/turnos.py)</sub>

### Capacidad por tipo de pedido

Valores por réplica. El código los marca como provisorios hasta medir en el servidor definitivo.

| Tipo | En curso | En espera | Plazo | Operaciones |
|---|:---:|:---:|:---:|---|
| Catálogo | 2 | 40 | 2 s | E04_01, E04_02, E04_07, E04_08 |
| Fotos públicas | 4 | 60 | 5 s | E04_03 |
| Lecturas | 4 | 120 | 5 s | Las demás consultas |
| Guardados | 2 | 20 | 2 s | Los demás cambios |
| Bajas | 1 | 20 | 2 s | E02_13, E05_02, E05_04, E07_05, E09_05 |
| Cargas de fotos | 10 | 0 | — | E07_01 |
| Análisis de fotos | 1 | 10 | 10 s | Interno de E07_01 |
| Cuentas | 1 | 6 | 15 s | E01_02, E01_16, E01_18 a E01_21 |
| Plataforma | 1 | 20 | 2 s | E01_03, E01_15, E01_17 |

```mermaid
---
config:
  xyChart:
    width: 900
    height: 366
    showDataLabel: true
  themeVariables:
    xyChart:
      plotColorPalette: "#7db1ee"
---
xychart-beta horizontal
    x-axis ["Catálogo", "Fotos públicas", "Lecturas", "Guardados", "Bajas", "Cargas de fotos", "Análisis de fotos", "Cuentas", "Plataforma"]
    y-axis "Pedidos en curso" 0 --> 10
    bar [2, 4, 4, 2, 1, 10, 1, 1, 1]
```

*Figura 13. Pedidos que se atienden a la vez, por tipo.*

```mermaid
---
config:
  xyChart:
    width: 900
    height: 332
    showDataLabel: true
  themeVariables:
    xyChart:
      plotColorPalette: "#7db1ee"
---
xychart-beta horizontal
    x-axis ["Catálogo", "Fotos públicas", "Lecturas", "Guardados", "Bajas", "Análisis de fotos", "Cuentas", "Plataforma"]
    y-axis "Pedidos en espera" 0 --> 120
    bar [40, 60, 120, 20, 20, 10, 6, 20]
```

*Figura 14. Pedidos que pueden esperar su turno, por tipo. Las cargas de fotos no esperan.*

### Errores

Todos usan `application/problem+json`, con `type`, `title`, `status`, `code`, `detail` y `trace_id`. Pueden sumar `campos` y `version_actual`.

| Código | `code` | Cuándo |
|---|---|---|
| 400 | `pedido_invalido` | Faltan datos o tienen un formato incorrecto |
| 401 | `sin_identidad` | No hay sesión o no es válida |
| 403 | `sin_permiso` | El perfil no puede hacerlo |
| 404 | `no_encontrado` | No existe o no se puede revelar |
| 409 | `conflicto` | Cambió la versión, está duplicado o la clave ya se usó |
| 410 | `retirado` | La oferta se retiró |
| 405 | `metodo_no_admitido` | La dirección no admite esa acción |
| 413 | `demasiado_grande` | Archivo demasiado grande |
| 415 | `formato_no_admitido` | Archivo de otro tipo |
| 422 | `regla_incumplida` | Una regla de negocio no se cumple |
| 429 | `demasiados_pedidos` | No hay lugar en este momento |
| 500 | `error_interno` | Error no previsto |
| 503 | `no_disponible` | Falla la base, el almacén, Clerk o RN08, o lo público está cerrado |

### Endpoints

| ID | Método | Ruta | Descripción | Parámetros clave | Respuesta esperada |
|---|---|---|---|---|---|
| ET_01 | GET | `/agencias/{agenciaId}/comandos/{clave}` | Conciliar un resultado incierto | — | **200** `Resultado`<br>Errores: 400, 401, 403, 404, 429, 503 |
| — | GET | `/salud/vivo` (sin `/api/v1`) | Saber si el proceso responde | — | **200** `{"estado":"vivo"}` |
| — | GET | `/salud/listo` (sin `/api/v1`) | Saber si también responde la base | — | **200** `{"estado":"listo"}`<br>Errores: 503 |

---

## 3.2 Sesión y primer ingreso

**Propósito.** Mostrar a cada persona sus inmobiliarias y asegurar que solo ella conozca su contraseña definitiva.

**Pantallas:** `/ingresar`, `/panel`.

### Funcionalidades principales

- Consultar el perfil propio, si administra la plataforma y a qué inmobiliarias accede.
- Avisar que hay una contraseña temporal vigente o vencida.
- Elegir la contraseña definitiva en el primer ingreso.

### Reglas de negocio

- **RN-09** Solo se listan vínculos activos con inmobiliarias activas. <sub>[auth/rutas.py](../../apps/api/inmorural_api/auth/rutas.py)</sub>
- **RN-10** Una cuenta de Clerk sin persona registrada no accede a nada (403) y no se crea sola. <sub>[auth/dependencias.py](../../apps/api/inmorural_api/auth/dependencias.py)</sub>
- **RN-11** La contraseña definitiva tiene entre 15 y 72 caracteres. <sub>[auth/rutas.py](../../apps/api/inmorural_api/auth/rutas.py)</sub>
- **RN-12** Sin una contraseña temporal pendiente, el cambio responde 409. <sub>[auth/rutas.py](../../apps/api/inmorural_api/auth/rutas.py)</sub>
- **RN-13** La persona tiene que haber confirmado su correo (403). Así, quien le dio el alta no puede completar el ingreso en su lugar. <sub>[auth/rutas.py](../../apps/api/inmorural_api/auth/rutas.py)</sub>
- **RN-14** Una sesión anterior a la última contraseña emitida no puede elegir la definitiva (401). <sub>[auth/rutas.py](../../apps/api/inmorural_api/auth/rutas.py)</sub>
- **RN-15** La definitiva no puede ser igual a la temporal: 422, o 403 si la temporal ya venció. <sub>[auth/rutas.py](../../apps/api/inmorural_api/auth/rutas.py)</sub>
- **RN-16** Con la temporal vencida solo se admite la contraseña que la persona ya haya elegido con «Olvidé mi contraseña». <sub>[auth/rutas.py](../../apps/api/inmorural_api/auth/rutas.py)</sub>
- **RN-17** Si Clerk rechaza la contraseña o la cuenta tiene otros medios de ingreso agregados, responde 422. <sub>[auth/rutas.py](../../apps/api/inmorural_api/auth/rutas.py)</sub>

### Endpoints

| ID | Método | Ruta | Descripción | Parámetros clave | Respuesta esperada |
|---|---|---|---|---|---|
| E01_01 | GET | `/me` | Consultar mi perfil y las agencias activas | — | **200** `Sesion`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E01_20 | PUT | `/me/clave` | Elegir la contraseña propia | Cuerpo: `CambiarClave` | **204** sin cuerpo<br>Errores: 400, 401, 403, 409, 422, 429, 503 |

---

## 3.3 Alta y administración de inmobiliarias

**Propósito.** Permitir que una inmobiliaria pida sumarse y que la plataforma la apruebe, la registre, la suspenda o la reactive, sin ver su cartera.

**Pantallas:** `/registrar`, `/sumar`, `/administracion` y sus páginas de solicitudes, inmobiliarias y registro.

### Funcionalidades principales

- Recibir solicitudes de alta sin cuenta.
- Listar solicitudes e inmobiliarias, con filtro por estado.
- Aprobar una solicitud, eligiendo la dirección web definitiva, o rechazarla con motivo.
- Registrar una inmobiliaria a mano.
- Crear la cuenta del encargado inicial y entregar su contraseña temporal una sola vez.
- Suspender y reactivar.
- Reemplazar la contraseña inicial si el encargado todavía no la usó.

### Reglas de negocio

- **RN-18** La solicitud pública responde siempre «recibida», aunque el correo ya tenga una pendiente o la dirección web esté ocupada. Así no revela datos de otros. <sub>[plataforma/rutas.py](../../apps/api/inmorural_api/plataforma/rutas.py)</sub>
- **RN-19** La localidad tiene que existir y pertenecer a la provincia (400, `localidad_id`). <sub>[plataforma/rutas.py](../../apps/api/inmorural_api/plataforma/rutas.py)</sub>
- **RN-20** Son obligatorios nombre, dirección web, provincia, localidad, WhatsApp, correo y encargado. La matrícula es opcional. <sub>[plataforma/esquemas.py](../../apps/api/inmorural_api/plataforma/esquemas.py)</sub>
- **RN-21** La dirección web lleva minúsculas, números y guiones, hasta 40 caracteres, y no se repite (409, `slug`). <sub>[plataforma/altas.py](../../apps/api/inmorural_api/plataforma/altas.py)</sub>
- **RN-22** No se admiten como dirección web: `administracion`, `api`, `ingresar`, `lugares`, `nosotros`, `panel`, `propiedades`, `registrar`, `salud` y `sumar` (409, `slug`). <sub>[plataforma/esquemas.py](../../apps/api/inmorural_api/plataforma/esquemas.py)</sub>
- **RN-23** Rechazar exige motivo y no admite `agencia_id` ni `slug`. Aprobar exige esos dos y no admite motivo (400). <sub>[plataforma/rutas.py](../../apps/api/inmorural_api/plataforma/rutas.py)</sub>
- **RN-24** Una solicitud aprobada no se vuelve a resolver (409). Una rechazada sí se puede aprobar después, y conserva el motivo anterior. <sub>[plataforma/altas.py](../../apps/api/inmorural_api/plataforma/altas.py)</sub>
- **RN-25** La inmobiliaria, el vínculo del encargado, la contraseña pendiente y la solicitud aprobada se guardan juntos. Si algo falla no queda nada. <sub>[plataforma/altas.py](../../apps/api/inmorural_api/plataforma/altas.py)</sub>
- **RN-26** Repetir un alta ya hecha no vuelve a mostrar la contraseña: responde `ya_entregada`. <sub>[plataforma/altas.py](../../apps/api/inmorural_api/plataforma/altas.py)</sub>
- **RN-27** Suspender o reactivar exige motivo. Si ya está en ese estado responde 409. <sub>[plataforma/rutas.py](../../apps/api/inmorural_api/plataforma/rutas.py)</sub>
- **RN-28** No se reactiva una inmobiliaria sin encargado activo (422). <sub>[plataforma/rutas.py](../../apps/api/inmorural_api/plataforma/rutas.py)</sub>

La contraseña temporal también cumple las reglas de cuentas de [3.4](#34-inmobiliaria-y-equipo).

### Endpoints

| ID | Método | Ruta | Descripción | Parámetros clave | Respuesta esperada |
|---|---|---|---|---|---|
| E01_14 | POST | `/solicitudes` | Pedir el alta de una inmobiliaria | Cuerpo: `SolicitarAlta` | **202** `SolicitudRecibida`<br>Errores: 400, 429, 503 |
| E01_15 | GET | `/solicitudes` | Listar las solicitudes de alta | Query: `estado`, `cursor`, `limite` | **200** `PaginaSolicitud`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E01_16 | POST | `/solicitudes/{solicitudId}/resolucion` | Aprobar o rechazar una solicitud | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `ResolverSolicitud` | **200** `SolicitudResuelta`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E01_02 | POST | `/agencias` | Alta asistida de inmobiliaria | Cabeceras: `Idempotency-Key`<br>Cuerpo: `AltaAgencia` | **201** `AltaRealizada`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E01_17 | GET | `/agencias` | Listar las inmobiliarias | Query: `estado`, `cursor`, `limite` | **200** `PaginaAgenciaAdministrada`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E01_03 | PUT | `/agencias/{agenciaId}/estado` | Suspender o reactivar la agencia | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `EstadoAgencia` | **200** `EstadoPlataforma`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E01_21 | POST | `/agencias/{agenciaId}/clave-inicial` | Reemplazar la contraseña temporal del encargado inicial | Cabeceras: `Idempotency-Key` | **200** `Acceso`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |

---

## 3.4 Inmobiliaria y equipo

**Propósito.** Mantener los datos de contacto que ve el público y decidir quién trabaja en la inmobiliaria y con qué perfil.

**Pantallas:** `/panel/[slug]/inmobiliaria`, `/panel/[slug]/usuarios` y `/panel/[slug]/usuarios/[miembroId]`.

### Funcionalidades principales

- Ver y editar nombre, WhatsApp, correo, zona horaria, localidad, matrícula y dirección.
- Listar a las personas del equipo por antigüedad.
- Sumar a una persona nueva o a alguien que ya tiene cuenta.
- Cambiar el perfil, suspender, reactivar o revocar.
- Reemplazar una contraseña temporal que no se usó.

### Reglas de negocio

- **RN-29** El administrador de la plataforma que consulta una inmobiliaria ve solo identificador, estado y versión. <sub>[agencias/rutas.py](../../apps/api/inmorural_api/agencias/rutas.py)</sub>
- **RN-30** La zona horaria tiene que ser una zona real, no un valor propio del servidor (400, `zona_horaria`). <sub>[agencias/rutas.py](../../apps/api/inmorural_api/agencias/rutas.py)</sub>
- **RN-31** Al editar, omitir la matrícula o la dirección las borra. <sub>[agencias/modelos.py](../../apps/api/inmorural_api/agencias/modelos.py)</sub>
- **RN-32** Los cambios de vínculo siguen esta tabla. Cualquier otro responde 409. <sub>[agencias/equipo.py](../../apps/api/inmorural_api/agencias/equipo.py)</sub>

  | Acción | Desde | Queda |
  |---|---|---|
  | `activar` | pendiente, suspendida | activa |
  | `suspender` | activa | suspendida |
  | `revocar` | pendiente, activa, suspendida | revocada, definitiva |
  | `perfil` | activa | activa, con otro perfil |

- **RN-33** Todo cambio de vínculo exige motivo. El campo `perfil` va siempre con la acción `perfil`, y solo con ella (400). <sub>[agencias/rutas.py](../../apps/api/inmorural_api/agencias/rutas.py)</sub>
- **RN-34** La inmobiliaria no puede quedar sin un encargado activo (422). Los cambios se atienden de a uno, para que dos bajas simultáneas no la dejen vacía. <sub>[agencias/equipo.py](../../apps/api/inmorural_api/agencias/equipo.py)</sub>
- **RN-35** Si quien pide el cambio dejó de ser encargado mientras se atendía, responde 403. <sub>[agencias/equipo.py](../../apps/api/inmorural_api/agencias/equipo.py)</sub>
- **RN-36** Una persona tiene un solo vínculo vigente por inmobiliaria (409). Después de una revocación se la puede volver a sumar. <sub>[agencias/equipo.py](../../apps/api/inmorural_api/agencias/equipo.py)</sub>
- **RN-37** La contraseña temporal vale 7 días y se muestra una sola vez. <sub>[auth/acceso_temporal.py](../../apps/api/inmorural_api/auth/acceso_temporal.py)</sub>
- **RN-38** Quien ya tiene una cuenta confirmada entra con su contraseña: no se genera otra (`cuenta_existente`). <sub>[auth/acceso_temporal.py](../../apps/api/inmorural_api/auth/acceso_temporal.py)</sub>
- **RN-39** Si el correo tiene una cuenta sin confirmar, o falta terminar el primer ingreso que dio otra inmobiliaria, responde 422. <sub>[auth/acceso_temporal.py](../../apps/api/inmorural_api/auth/acceso_temporal.py)</sub>
- **RN-40** No se reemplaza la contraseña de quien ya confirmó su correo, ya eligió la suya o la recibió de otra inmobiliaria (409). <sub>[auth/acceso_temporal.py](../../apps/api/inmorural_api/auth/acceso_temporal.py)</sub>
- **RN-41** Las altas y los cambios de contraseña van de a uno, con hasta 15 segundos de espera. <sub>[auth/acceso_temporal.py](../../apps/api/inmorural_api/auth/acceso_temporal.py)</sub>

### Endpoints

| ID | Método | Ruta | Descripción | Parámetros clave | Respuesta esperada |
|---|---|---|---|---|---|
| E01_04 | GET | `/agencias/{agenciaId}` | Consultar configuración de marca | — | **200** `VistaAgencia`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E01_05 | PUT | `/agencias/{agenciaId}` | Editar identidad de la agencia | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `CambiarAgencia` | **200** `Agencia`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E01_11 | GET | `/agencias/{agenciaId}/miembros` | Listar integrantes de la agencia | Query: `cursor`, `limite` | **200** `PaginaMiembro`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E01_18 | POST | `/agencias/{agenciaId}/miembros` | Sumar una persona al equipo | Cabeceras: `Idempotency-Key`<br>Cuerpo: `SumarMiembro` | **201** `MiembroSumado`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E01_12 | GET | `/agencias/{agenciaId}/miembros/{miembroId}` | Revisar un vínculo | — | **200** `Miembro`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E01_13 | POST | `/agencias/{agenciaId}/miembros/{miembroId}/cambios` | Cambiar perfil o vigencia | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `CambiarMiembro` | **200** `Miembro`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E01_19 | POST | `/agencias/{agenciaId}/miembros/{miembroId}/clave` | Reemplazar la contraseña temporal de un integrante | Cabeceras: `Idempotency-Key` | **200** `Acceso`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |

---

## 3.5 Propiedades y ofertas

**Propósito.** Separar el bien físico, que se carga una vez, de cada negocio que se hace con él. La misma propiedad puede ofrecerse otra vez años después sin perder su historia.

**Pantallas:** `/panel/[slug]`, `/panel/[slug]/nueva`, `/panel/[slug]/propiedad/[ref]` y `/panel/[slug]/propiedad/[ref]/editar`.

### Funcionalidades principales

- Cargar campos, lotes, loteos, casas, departamentos y locales.
- Asociar un lote con su loteo.
- Abrir una oferta de venta o alquiler con una referencia propia.
- Guardar el contenido como borrador, completo o a medias.
- Buscar por código, tipo, referencia, visibilidad y disponibilidad.
- Consultar cualquier versión anterior.

### Reglas de negocio

- **RN-42** El código de la propiedad no se repite dentro de la inmobiliaria (409). <sub>[ofertas/rutas.py](../../apps/api/inmorural_api/ofertas/rutas.py)</sub>
- **RN-43** `conjunto_id` y `numero_lote` van juntos (400). Solo un lote puede pertenecer a un conjunto, y el conjunto tiene que ser un loteo (422). <sub>[ofertas/rutas.py](../../apps/api/inmorural_api/ofertas/rutas.py)</sub>
- **RN-44** Un loteo agrupa lotes: no se le puede abrir una oferta (422). <sub>[ofertas/rutas.py](../../apps/api/inmorural_api/ofertas/rutas.py)</sub>
- **RN-45** Una propiedad tiene una sola oferta abierta a la vez, y la referencia no se repite en la inmobiliaria (409). <sub>[ofertas/rutas.py](../../apps/api/inmorural_api/ofertas/rutas.py)</sub>
- **RN-46** Una oferta nueva empieza en borrador, disponible y con versión 1. <sub>[ofertas/rutas.py](../../apps/api/inmorural_api/ofertas/rutas.py)</sub>
- **RN-47** El precio tiene tres modos: `pendiente`, `consultar` o `informado`. El informado lleva importe mayor que cero, moneda USD o ARS, y base total o por hectárea. <sub>[ofertas/modelos.py](../../apps/api/inmorural_api/ofertas/modelos.py)</sub>
- **RN-48** Límites del borrador: título y zona, 80 caracteres; descripción, 2.000; hasta 12 destacados de 150 caracteres. <sub>[ofertas/modelos.py](../../apps/api/inmorural_api/ofertas/modelos.py)</sub>
- **RN-49** La lista de fotos admite hasta 30, sin repetir. Todas tienen que estar autorizadas y ser de la misma oferta (422, `fotos`). La primera es la portada (RN14). <sub>[fotos/asociar.py](../../apps/api/inmorural_api/fotos/asociar.py)</sub>
- **RN-50** No se edita una oferta retirada, vendida o alquilada (422), ni mientras haya una revisión enviada (409). <sub>[ofertas/rutas.py](../../apps/api/inmorural_api/ofertas/rutas.py)</sub>
- **RN-51** Si no hay un borrador abierto, guardar crea otra revisión, que hereda la ubicación de la anterior. También hereda las fotos si no se envía la lista. <sub>[ofertas/rutas.py](../../apps/api/inmorural_api/ofertas/rutas.py)</sub>

> La web repite los límites de textos y fotos antes de enviar, para avisar a tiempo. La API los vuelve a comprobar siempre.

### Endpoints

| ID | Método | Ruta | Descripción | Parámetros clave | Respuesta esperada |
|---|---|---|---|---|---|
| E02_01 | GET | `/agencias/{agenciaId}/inmuebles` | Consultar inmuebles | Query: `cursor`, `limite`, `tipo`, `codigo` | **200** `PaginaBien`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E02_02 | POST | `/agencias/{agenciaId}/inmuebles` | Cargar un activo físico | Cabeceras: `Idempotency-Key`<br>Cuerpo: `AltaBien` | **201** `Bien`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E02_03 | GET | `/agencias/{agenciaId}/inmuebles/{inmuebleId}` | Leer datos del activo | — | **200** `Bien`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E02_04 | POST | `/agencias/{agenciaId}/ofertas` | Abrir primera oferta | Cabeceras: `Idempotency-Key`<br>Cuerpo: `CrearOferta` | **201** `Oferta`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E02_05 | GET | `/agencias/{agenciaId}/ofertas` | Buscar ofertas internas | Query: `cursor`, `limite`, `referencia`, `inmueble_id`, `visibilidad`, `disponibilidad` | **200** `PaginaOferta`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E02_06 | GET | `/agencias/{agenciaId}/ofertas/{ofertaId}` | Leer oferta y versión | — | **200** `Oferta`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E02_08 | PUT | `/agencias/{agenciaId}/ofertas/{ofertaId}/borrador` | Guardar una revisión manual | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `Edicion` | **200** `Revision`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E02_09 | GET | `/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}` | Consultar una versión | — | **200** `Revision`<br>Errores: 400, 401, 403, 404, 429, 503 |

---

## 3.6 Revisión y aprobación

**Propósito.** Que nada salga al público sin que el encargado lo haya visto y sin constancia de que el propietario lo autorizó.

**Pantallas:** `/panel/[slug]/por-aprobar` y `/panel/[slug]/propiedad/[ref]/revision`.

### Funcionalidades principales

- Ver la ficha tal como quedaría publicada, o la lista de lo que falta.
- Registrar el permiso de difusión del propietario.
- Enviar, aprobar o rechazar.
- Reemplazar un borrador bloqueado por otro nuevo.
- Consultar la historia de decisiones.

### Estados de una revisión

```mermaid
stateDiagram-v2
    [*] --> borrador: guardar
    borrador --> en_revision: enviar
    borrador --> reemplazada: reemplazar_borrador
    en_revision --> aprobada: aprobar
    en_revision --> rechazada: rechazar
    aprobada --> sustituida: se aprueba otra
    rechazada --> [*]
    reemplazada --> [*]
    sustituida --> [*]
```

*Figura 15. Estados de una revisión.*

### Reglas de negocio

- **RN-52** Solo se envía un borrador (`revision_no_editable`) y solo se aprueba o rechaza una revisión enviada (`revision_no_enviada`). <sub>[revision/rutas.py](../../apps/api/inmorural_api/revision/rutas.py)</sub>
- **RN-53** El vendedor solo puede enviar. Aprobar, rechazar y reemplazar son del encargado (403). <sub>[revision/rutas.py](../../apps/api/inmorural_api/revision/rutas.py)</sub>
- **RN-54** Para enviar y para aprobar, la lista de faltantes tiene que estar vacía. Los controles son estos: <sub>[revision/faltantes.py](../../apps/api/inmorural_api/revision/faltantes.py)</sub>

  | Falta | Condición |
  |---|---|
  | `tipo_fuera_piloto` | No es campo, casa ni lote |
  | `ofrecida_m2` | Campo o lote sin superficie ofrecida (RN08) |
  | `cubierta_m2` | Casa sin superficie cubierta (RN08) |
  | `fraccion_confirmada` | Lote sin fracción confirmada por el encargado (RN08) |
  | `base_no_admitida` | Casa con precio por hectárea |
  | `precio_pendiente` | El precio sigue pendiente |
  | `titulo`, `zona` | Faltan |
  | `pendientes_sin_resolver` | Quedan datos marcados como pendientes |
  | `permiso_precision` | Ubicación exacta sin permiso vigente |
  | `total_fuera_rango` | El total supera 9.999.999.999.999.999,99 |

- **RN-55** Con precio por hectárea, el total es `importe × superficie ofrecida en m² ÷ 10.000`, redondeado a centavos. <sub>[revision/faltantes.py](../../apps/api/inmorural_api/revision/faltantes.py)</sub>
- **RN-56** Aprobar exige el permiso de difusión `autorizada` para esa misma revisión (`permiso_difusion`). <sub>[revision/rutas.py](../../apps/api/inmorural_api/revision/rutas.py)</sub>
- **RN-57** El permiso se registra solo sobre un borrador, con evidencia y una fecha que no sea futura (margen de 5 minutos). <sub>[revision/rutas.py](../../apps/api/inmorural_api/revision/rutas.py)</sub>
- **RN-58** Un permiso `bloqueada` no se cambia: hay que reemplazar el borrador (`difusion_bloqueada`). <sub>[revision/rutas.py](../../apps/api/inmorural_api/revision/rutas.py)</sub>
- **RN-59** Aprobar exige que todas las fotos sigan autorizadas y en orden, sin huecos (`fotos`). <sub>[revision/rutas.py](../../apps/api/inmorural_api/revision/rutas.py)</sub>
- **RN-60** Con la ubicación protegida o el permiso vencido no se aprueba otra ubicación exacta (`ubicacion_protegida`). <sub>[revision/rutas.py](../../apps/api/inmorural_api/revision/rutas.py)</sub>
- **RN-61** Al aprobar, la revisión anterior pasa a `sustituida` y la nueva es la pública. Un borrador se publica; una oferta oculta sigue oculta. <sub>[revision/rutas.py](../../apps/api/inmorural_api/revision/rutas.py)</sub>
- **RN-62** Rechazar y reemplazar exigen motivo (400). El borrador que reemplaza a otro conserva contenido y fotos, pero no el permiso de difusión. <sub>[revision/modelos.py](../../apps/api/inmorural_api/revision/modelos.py)</sub>
- **RN-63** Si RN08 falla, no se envía ni se aprueba: responde 503. <sub>[reglas/rn08.py](../../apps/api/inmorural_api/reglas/rn08.py)</sub>
- **RN-64** La vista previa de una oferta reservada o cerrada agrega `no_disponible` y no muestra la ficha. <sub>[revision/rutas.py](../../apps/api/inmorural_api/revision/rutas.py)</sub>

### Endpoints

| ID | Método | Ruta | Descripción | Parámetros clave | Respuesta esperada |
|---|---|---|---|---|---|
| E02_10 | PUT | `/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/difusion` | Confirmar vigencia y permiso | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `PermisoDifusion` | **200** `Revision`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E02_11 | GET | `/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/previa` | Revisar contenido y faltantes | — | **200** `VistaPrevia`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E02_12 | POST | `/agencias/{agenciaId}/ofertas/{ofertaId}/revision` | Enviar o resolver una revisión | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `DecidirRevision` | **200** `ResultadoRevision`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E02_14 | GET | `/agencias/{agenciaId}/ofertas/{ofertaId}/publicaciones` | Ver decisiones editoriales | Query: `cursor`, `limite` | **200** `PaginaEventoEditorial`<br>Errores: 400, 401, 403, 404, 429, 503 |

---

## 3.7 Visibilidad

**Propósito.** Sacar algo del público de inmediato, aunque otra parte del sistema falle.

**Pantalla:** acciones dentro de `/panel/[slug]/propiedad/[ref]`.

### Funcionalidades principales

- Ocultar y volver a mostrar.
- Proteger la ubicación: oculta y deja una barrera sobre el punto exacto.
- Retirar de forma definitiva.

### Visibilidad de una oferta

```mermaid
stateDiagram-v2
    [*] --> borrador
    borrador --> publicada: aprobar
    publicada --> oculta: ocultar o proteger_ubicacion
    oculta --> publicada: mostrar
    borrador --> retirada: retirar
    publicada --> retirada: retirar
    oculta --> retirada: retirar
    retirada --> [*]
```

*Figura 16. Visibilidad de una oferta.*

### Reglas de negocio

- **RN-65** Las cuatro acciones son del encargado y exigen motivo. <sub>[visibilidad/rutas.py](../../apps/api/inmorural_api/visibilidad/rutas.py)</sub>
- **RN-66** Solo se oculta lo publicado (`no_se_puede_ocultar`). <sub>[visibilidad/rutas.py](../../apps/api/inmorural_api/visibilidad/rutas.py)</sub>
- **RN-67** Se protege la ubicación de lo publicado o lo oculto (`no_se_puede_proteger`). Siempre queda oculto. <sub>[visibilidad/rutas.py](../../apps/api/inmorural_api/visibilidad/rutas.py)</sub>
- **RN-68** Solo se muestra lo oculto que esté disponible o reservado (`no_se_puede_mostrar`), y se vuelven a comprobar los faltantes y el permiso de difusión. <sub>[visibilidad/rutas.py](../../apps/api/inmorural_api/visibilidad/rutas.py)</sub>
- **RN-69** Una revisión con la ubicación protegida no se puede volver a mostrar: hay que aprobar otra con zona aproximada (`ubicacion_protegida`). <sub>[visibilidad/rutas.py](../../apps/api/inmorural_api/visibilidad/rutas.py)</sub>
- **RN-70** La barrera sale del historial y se levanta únicamente al mostrar otra revisión. No la levantan aprobar, liberar una reserva ni restaurar una copia. <sub>[visibilidad/barrera.py](../../apps/api/inmorural_api/visibilidad/barrera.py)</sub>
- **RN-71** No se retira con una reserva activa (`reserva_activa`), con una revisión enviada sin resolver en un borrador (`revision_en_decision`) ni sin ninguna revisión guardada (`sin_respaldo`). <sub>[visibilidad/rutas.py](../../apps/api/inmorural_api/visibilidad/rutas.py)</sub>
- **RN-72** Retirar es definitivo. Para ofrecer otra vez se abre una oferta nueva ([3.8](#38-reservas-ventas-y-alquileres)). <sub>[visibilidad/rutas.py](../../apps/api/inmorural_api/visibilidad/rutas.py)</sub>
- **RN-73** Ocultar, proteger y retirar no consultan RN08: funcionan aunque la regla falle. <sub>[visibilidad/rutas.py](../../apps/api/inmorural_api/visibilidad/rutas.py)</sub>
- **RN-74** Cada cambio sobre algo ya publicado invalida las respuestas preparadas. <sub>[visibilidad/rutas.py](../../apps/api/inmorural_api/visibilidad/rutas.py)</sub>

### Endpoints

| ID | Método | Ruta | Descripción | Parámetros clave | Respuesta esperada |
|---|---|---|---|---|---|
| E02_13 | POST | `/agencias/{agenciaId}/ofertas/{ofertaId}/visibilidad` | Ocultar, mostrar, proteger o retirar una oferta | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `CambioVisibilidad` | **200** `Oferta`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |

El cuerpo lleva `accion` (`ocultar`, `mostrar`, `proteger_ubicacion` o `retirar`) y `motivo`.

---

## 3.8 Reservas, ventas y alquileres

**Propósito.** Que una propiedad comprometida deje de ofrecerse en el momento, y guardar cómo terminó cada negocio.

**Pantalla:** acciones dentro de `/panel/[slug]/propiedad/[ref]`.

### Funcionalidades principales

- Reservar y liberar.
- Registrar la venta o el alquiler.
- Guardar el importe de venta en privado y corregirlo sin borrar el anterior.
- Consultar la historia de reservas y el cierre.
- Volver a ofrecer una propiedad cerrada o retirada.

### Disponibilidad de una oferta

```mermaid
stateDiagram-v2
    [*] --> disponible
    disponible --> reservada: reservar
    reservada --> disponible: liberar
    disponible --> vendida: cerrar venta
    reservada --> vendida: cerrar venta
    disponible --> alquilada: cerrar alquiler
    reservada --> alquilada: cerrar alquiler
    vendida --> [*]
    alquilada --> [*]
```

*Figura 17. Disponibilidad de una oferta.*

### Reglas de negocio

- **RN-75** Solo se reserva lo publicado y disponible, con confirmación explícita (`no_se_puede_reservar`). <sub>[disponibilidad/rutas.py](../../apps/api/inmorural_api/disponibilidad/rutas.py)</sub>
- **RN-76** Una oferta tiene una sola reserva activa. La base lo impide con un índice único. <sub>[versions/v0009_disponibilidad.py](../../apps/api/inmorural_api/db/migraciones/versions/v0009_disponibilidad.py)</sub>
- **RN-77** Liberar es del encargado, exige motivo y que la reserva siga activa (`reserva_terminada`). <sub>[disponibilidad/rutas.py](../../apps/api/inmorural_api/disponibilidad/rutas.py)</sub>
- **RN-78** Se cierra desde publicada y disponible, publicada y reservada, u oculta y reservada (`no_se_puede_cerrar`). <sub>[disponibilidad/rutas.py](../../apps/api/inmorural_api/disponibilidad/rutas.py)</sub>
- **RN-79** El tipo de cierre coincide con la operación: una venta no se cierra como alquiler (`tipo`). <sub>[disponibilidad/rutas.py](../../apps/api/inmorural_api/disponibilidad/rutas.py)</sub>
- **RN-80** La fecha de cierre va desde el año 2000 hasta ahora, con 5 minutos de margen (`fecha`). <sub>[disponibilidad/rutas.py](../../apps/api/inmorural_api/disponibilidad/rutas.py)</sub>
- **RN-81** Al cerrar, la reserva activa queda `consumida`. <sub>[disponibilidad/rutas.py](../../apps/api/inmorural_api/disponibilidad/rutas.py)</sub>
- **RN-82** El importe de venta es opcional, en dólares y privado. El vendedor ve si falta cargarlo, nunca cuánto es. <sub>[disponibilidad/modelos.py](../../apps/api/inmorural_api/disponibilidad/modelos.py)</sub>
- **RN-83** Solo las ventas llevan importe (`solo_ventas`). Corregirlo exige motivo y agrega una versión: la anterior se conserva. <sub>[disponibilidad/rutas.py](../../apps/api/inmorural_api/disponibilidad/rutas.py)</sub>
- **RN-84** Reservar, liberar y cerrar no cambian la visibilidad: lo oculto sigue oculto. <sub>[disponibilidad/rutas.py](../../apps/api/inmorural_api/disponibilidad/rutas.py)</sub>
- **RN-85** Solo se vuelve a ofrecer lo retirado, vendido o alquilado (`oferta_abierta`), con una referencia nueva (409, `referencia`). <sub>[disponibilidad/rutas.py](../../apps/api/inmorural_api/disponibilidad/rutas.py)</sub>
- **RN-86** La oferta nueva parte de la última revisión aprobada o, si no hay, de la última guardada. Empieza en borrador, con el precio pendiente y sin el permiso de difusión. <sub>[disponibilidad/rutas.py](../../apps/api/inmorural_api/disponibilidad/rutas.py)</sub>

### Endpoints

| ID | Método | Ruta | Descripción | Parámetros clave | Respuesta esperada |
|---|---|---|---|---|---|
| E05_01 | GET | `/agencias/{agenciaId}/ofertas/{ofertaId}/operaciones` | Consultar reservas y cierre | — | **200** `Historial`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E05_02 | POST | `/agencias/{agenciaId}/ofertas/{ofertaId}/reservas` | Reservar una oferta disponible | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `Reservar` | **200** `Reserva`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E05_03 | POST | `/agencias/{agenciaId}/ofertas/{ofertaId}/reservas/{reservaId}/liberacion` | Liberar una reserva | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `Motivo` | **200** `Reserva`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E05_04 | POST | `/agencias/{agenciaId}/ofertas/{ofertaId}/cierres` | Cerrar la operación | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `Cerrar` | **200** `Cierre`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E05_05 | GET | `/agencias/{agenciaId}/cierres/{cierreId}` | Consultar el hecho histórico | — | **200** `Cierre`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E05_06 | GET | `/agencias/{agenciaId}/cierres/{cierreId}/importes` | Leer importes privados | — | **200** `DetallePrivado`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E05_07 | POST | `/agencias/{agenciaId}/cierres/{cierreId}/importes` | Completar o corregir una venta | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `ImportePrivado` | **200** `DetallePrivado`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E05_08 | POST | `/agencias/{agenciaId}/ofertas/{ofertaId}/reofertas` | Abrir otro negocio | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `Reoferta` | **200** `Oferta`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |

---

## 3.9 Ubicación y contorno

**Propósito.** Guardar dónde está la propiedad para el equipo y decidir, por separado, qué puede ver el público.

**Pantalla:** `/panel/[slug]/propiedad/[ref]/ubicacion`.

### Funcionalidades principales

- Guardar por separado el punto privado, la zona pública y la entrada.
- Elegir la precisión: `cercania`, `paraje`, `zona`, `partido` o `exacta`.
- Permitir la guía de llegada, solo con ubicación exacta.
- Dibujar el contorno, indicar su fuente y calcular su superficie.
- Confirmar la fracción de un lote.
- Registrar o dar de baja el permiso del propietario para la ubicación exacta, desde el servidor.

### Reglas de negocio

- **RN-87** Con ubicación aproximada, la zona pública queda a 1.000 metros o más del punto privado y de la entrada (`zona_cercana`). La web avisa antes de guardar. <sub>[ubicacion/rutas.py](../../apps/api/inmorural_api/ubicacion/rutas.py)</sub>
- **RN-88** La ubicación exacta exige un permiso del propietario vigente (`permiso_precision`) y la entrada confirmada (400). <sub>[ubicacion/rutas.py](../../apps/api/inmorural_api/ubicacion/rutas.py)</sub>
- **RN-89** La guía de llegada solo va con ubicación exacta (400). <sub>[ubicacion/modelos.py](../../apps/api/inmorural_api/ubicacion/modelos.py)</sub>
- **RN-90** Confirmar la entrada y confirmar la fracción son del encargado (403). Los demás perfiles proponen, y su cambio no quita una confirmación si no movieron el punto o el contorno. <sub>[ubicacion/rutas.py](../../apps/api/inmorural_api/ubicacion/rutas.py)</sub>
- **RN-91** La entrada con un permiso registrado no se mueve (`entrada_respaldada`). <sub>[ubicacion/rutas.py](../../apps/api/inmorural_api/ubicacion/rutas.py)</sub>
- **RN-92** Solo se edita sobre un borrador (`revision_no_editable`) de una oferta que no esté retirada ni cerrada (`oferta_cerrada`). <sub>[ubicacion/rutas.py](../../apps/api/inmorural_api/ubicacion/rutas.py)</sub>
- **RN-93** El contorno se guarda después del lugar (`lugar_previo`) y siempre con su fuente, `manual` o `arba`. <sub>[lotes/rutas.py](../../apps/api/inmorural_api/lotes/rutas.py)</sub>
- **RN-94** El contorno no puede cruzarse ni medir menos de 1 m² (`contorno_invalido`). Tampoco superar 1.000.000 ha ni 5.000 vértices (`contorno_extenso`). <sub>[lotes/rutas.py](../../apps/api/inmorural_api/lotes/rutas.py)</sub>
- **RN-95** La superficie calculada es una referencia técnica: nunca reemplaza a la ofrecida. <sub>[ubicacion/modelos.py](../../apps/api/inmorural_api/ubicacion/modelos.py)</sub>
- **RN-96** El contorno se publica solo en el recorrido 3D y solo con ubicación exacta y permiso vigente. <sub>[versions/v0021_recorrido.py](../../apps/api/inmorural_api/db/migraciones/versions/v0021_recorrido.py)</sub>
- **RN-97** Solo un lote tiene fracción para confirmar (`fraccion_solo_lote`). <sub>[lotes/rutas.py](../../apps/api/inmorural_api/lotes/rutas.py)</sub>
- **RN-98** El permiso de ubicación exacta se registra sobre un borrador, con constancia y fechas de inicio y fin. <sub>[ubicacion/permiso.py](../../apps/api/inmorural_api/ubicacion/permiso.py)</sub>
- **RN-99** Dar de baja el permiso de lo que está publicado como exacto lo oculta y protege en la misma operación. <sub>[ubicacion/permiso.py](../../apps/api/inmorural_api/ubicacion/permiso.py)</sub>

> El permiso de ubicación exacta **no tiene pantalla ni endpoint**. Lo registra quien opera el servidor, a nombre de un encargado:
> `python -m inmorural_api.ubicacion.permiso alta|baja`

### Endpoints

| ID | Método | Ruta | Descripción | Parámetros clave | Respuesta esperada |
|---|---|---|---|---|---|
| E03_01 | GET | `/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/ubicacion` | Consultar geografía privada | — | **200** `Ubicacion`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E03_02 | PUT | `/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/lugar` | Editar ubicación y acceso | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `Lugar` | **200** `Ubicacion`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E03_03 | PUT | `/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}/parcela` | Delimitar la fracción ofrecida | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `Parcela` | **200** `Ubicacion`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |

---

## 3.10 Fotos

**Propósito.** Recibir fotos sin exponer los datos ocultos que trae el archivo, como el lugar donde se tomó, y publicar solo las autorizadas.

**Pantalla:** `/panel/[slug]/propiedad/[ref]/fotos`.

### Funcionalidades principales

- Subir fotos JPEG y PNG desde el teléfono o la computadora.
- Preparar en segundo plano una copia sin metadatos.
- Ver el estado y la copia.
- Autorizar con evidencia y revocar.
- Ordenar las fotos y elegir la portada, al guardar el borrador.

### Estados de una foto

```mermaid
stateDiagram-v2
    [*] --> pendiente: subir
    pendiente --> listo: copia preparada
    pendiente --> fallido: no se puede leer
    listo --> autorizado: autorizar
    pendiente --> revocado: revocar
    listo --> revocado: revocar
    autorizado --> revocado: revocar
    revocado --> [*]
    fallido --> [*]
```

*Figura 18. Estados de una foto.*

### Reglas de negocio

- **RN-100** Se admiten JPEG y PNG (415) de hasta 10 MiB y 50 millones de píxeles (413). <sub>[inmorural_comun/imagenes.py](../../packages/comun/inmorural_comun/imagenes.py)</sub>
- **RN-101** El tipo se reconoce por el contenido, no por lo que declara quien envía. <sub>[inmorural_comun/imagenes.py](../../packages/comun/inmorural_comun/imagenes.py)</sub>
- **RN-102** Se sube solo a un borrador (`revision_no_editable`) de una oferta no retirada ni cerrada (`oferta_cerrada`). <sub>[fotos/rutas.py](../../apps/api/inmorural_api/fotos/rutas.py)</sub>
- **RN-103** El original nunca sale de la aplicación. Solo se muestra la copia, y solo si está lista o autorizada. <sub>[fotos/rutas.py](../../apps/api/inmorural_api/fotos/rutas.py)</sub>
- **RN-104** La copia se arma de nuevo desde los píxeles y no conserva ningún metadato. <sub>[inmorural_comun/imagenes.py](../../packages/comun/inmorural_comun/imagenes.py)</sub>
- **RN-105** Se autoriza una foto lista; se revoca una pendiente, lista o autorizada. Fuera de eso, 409. Las dos acciones exigen evidencia. <sub>[fotos/rutas.py](../../apps/api/inmorural_api/fotos/rutas.py)</sub>
- **RN-106** Revocar saca la foto de todas las revisiones en el momento, incluida la publicada. Las demás suben un lugar y las respuestas preparadas vencen. <sub>[fotos/asociar.py](../../apps/api/inmorural_api/fotos/asociar.py)</sub>
- **RN-107** Si se revoca mientras se prepara la copia, gana la revocación. <sub>[fotos/__init__.py](../../apps/worker/inmorural_worker/fotos/__init__.py)</sub>

### Endpoints

| ID | Método | Ruta | Descripción | Parámetros clave | Respuesta esperada |
|---|---|---|---|---|---|
| E07_01 | POST | `/agencias/{agenciaId}/archivos` | Cargar foto al espacio privado | Cabeceras: `Idempotency-Key`, `X-Revision-Id`<br>Cuerpo: `image/jpeg`, `image/png` | **201** `Archivo`<br>Errores: 400, 401, 403, 404, 409, 413, 415, 422, 429, 503 |
| E07_02 | GET | `/agencias/{agenciaId}/archivos` | Listar archivos | Query: `cursor`, `limite` | **200** `PaginaArchivo`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E07_03 | GET | `/agencias/{agenciaId}/archivos/{archivoId}` | Ver estado de imagen | — | **200** `Archivo`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E07_04 | GET | `/agencias/{agenciaId}/archivos/{archivoId}/contenido` | Ver fotografía privada | — | **200** `image/jpeg / image/png`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E07_05 | POST | `/agencias/{agenciaId}/archivos/{archivoId}/permiso` | Autorizar o revocar | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `PermisoArchivo` | **200** `Archivo`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |

---

## 3.11 Catálogo, ficha pública y recorrido 3D

**Propósito.** Mostrar a cualquier persona, sin cuenta, solo lo que está publicado y autorizado en ese instante.

**Pantallas:** `/`, `/propiedades`, `/[slug]`, `/[slug]/[ref]`, `/[slug]/[ref]/qr` y `/[slug]/[ref]/recorrido`.

### Funcionalidades principales

- Buscar en una inmobiliaria o en todas.
- Filtrar por tipo, operación, zona, superficie, precio y ventana del mapa.
- Abrir la ficha desde un enlace o un código QR.
- Ver las fotos autorizadas.
- Recorrer el terreno en 3D, con los lotes vecinos cuando corresponde.

### Qué ve el visitante

| Situación de la oferta | Ficha | Catálogo |
|---|---|---|
| Publicada y disponible | Completa | Aparece |
| Publicada y reservada, vendida o alquilada | Solo un aviso, sin precio ni fotos | No aparece |
| Oculta, borrador o inexistente | 404 | No aparece |
| Exacta sin permiso vigente | 404 | No aparece |
| Retirada | 410 | No aparece |

```mermaid
flowchart LR
    P(["Alguien abre el enlace"]) --> Q{"Situación de la oferta"}
    Q -->|"Publicada y disponible"| A["Ficha completa"]
    Q -->|"Publicada y reservada,<br/>vendida o alquilada"| B["Solo un aviso,<br/>sin precio ni fotos"]
    Q -->|"Oculta, borrador o inexistente"| C["404"]
    Q -->|"Exacta sin permiso vigente"| C
    Q -->|"Retirada"| D["410"]
```

*Figura 19. Qué responde la ficha pública.*

### Reglas de negocio

- **RN-108** El catálogo muestra solo ofertas publicadas y disponibles, de inmobiliarias activas y de tipo campo, casa o lote. <sub>[versions/v0020_catalogo_general.py](../../apps/api/inmorural_api/db/migraciones/versions/v0020_catalogo_general.py)</sub>
- **RN-109** «Desde» incluye el valor y «más de» lo excluye (RN17). El máximo siempre se incluye. <sub>[catalogo/filtros.py](../../apps/api/inmorural_api/catalogo/filtros.py)</sub>
- **RN-110** Filtrar por superficie exige decir cuál: ofrecida, terreno o cubierta (400, `medida`). <sub>[catalogo/filtros.py](../../apps/api/inmorural_api/catalogo/filtros.py)</sub>
- **RN-111** Filtrar por precio exige la moneda (400, `moneda`). No hay conversión. <sub>[catalogo/filtros.py](../../apps/api/inmorural_api/catalogo/filtros.py)</sub>
- **RN-112** El filtro por precio máximo por hectárea solo encuentra ofertas con ese tipo de precio. <sub>[versions/v0020_catalogo_general.py](../../apps/api/inmorural_api/db/migraciones/versions/v0020_catalogo_general.py)</sub>
- **RN-113** Un filtro incompleto o contradictorio se rechaza: nunca se ignora (400). <sub>[catalogo/filtros.py](../../apps/api/inmorural_api/catalogo/filtros.py)</sub>
- **RN-114** La zona se busca por parte del texto, sin distinguir mayúsculas ni acentos. <sub>[versions/v0020_catalogo_general.py](../../apps/api/inmorural_api/db/migraciones/versions/v0020_catalogo_general.py)</sub>
- **RN-115** Los resultados van de la oferta más nueva a la más antigua, 25 por página y hasta 100. <sub>[catalogo/modelos.py](../../apps/api/inmorural_api/catalogo/modelos.py)</sub>
- **RN-116** El cursor de una búsqueda no sirve en otra (400, `cursor`). <sub>[catalogo/filtros.py](../../apps/api/inmorural_api/catalogo/filtros.py)</sub>
- **RN-117** Al buscar en el mapa se informa en `sin_punto` cuántas ofertas cumplen y no se pueden ubicar. Las exactas no muestran su punto en el catálogo. <sub>[versions/v0020_catalogo_general.py](../../apps/api/inmorural_api/db/migraciones/versions/v0020_catalogo_general.py)</sub>
- **RN-118** El catálogo de una inmobiliaria inexistente o suspendida responde 404. Si existe y no tiene ofertas, devuelve una lista vacía. <sub>[catalogo/rutas.py](../../apps/api/inmorural_api/catalogo/rutas.py)</sub>
- **RN-119** Cada foto vuelve a comprobar la publicación y los permisos en cada pedido. Una baja corta también los enlaces que ya circulaban. <sub>[publico/rutas.py](../../apps/api/inmorural_api/publico/rutas.py)</sub>
- **RN-120** Una ficha con el total fuera de rango no se entrega (404). <sub>[publico/rutas.py](../../apps/api/inmorural_api/publico/rutas.py)</sub>
- **RN-121** El recorrido 3D existe solo para ofertas disponibles con un punto público (404). <sub>[publico/rutas.py](../../apps/api/inmorural_api/publico/rutas.py)</sub>
- **RN-122** Los lotes vecinos se nombran solo si la ubicación de la oferta es exacta. Desde una aproximada revelarían dónde está. <sub>[publico/rutas.py](../../apps/api/inmorural_api/publico/rutas.py)</sub>

### Endpoints

| ID | Método | Ruta | Descripción | Parámetros clave | Respuesta esperada |
|---|---|---|---|---|---|
| E04_07 | GET | `/publico/ofertas` | Buscar en todas las inmobiliarias | Query: `cursor`, `limite`, `tipo`, `operacion`, `zona`, `medida`, `min_m2`, `max_m2`, `minimo_exclusivo`, `max_total`, `max_ha`, `moneda`, `bbox` | **200** `PaginaFicha`<br>Errores: 400, 429, 503 |
| E04_01 | GET | `/publico/{slug}/ofertas` | Buscar en mapa o lista | Query: `cursor`, `limite`, `tipo`, `operacion`, `zona`, `medida`, `min_m2`, `max_m2`, `minimo_exclusivo`, `max_total`, `max_ha`, `moneda`, `bbox` | **200** `PaginaFicha`<br>Errores: 400, 404, 429, 503 |
| E04_02 | GET | `/publico/{slug}/ofertas/{referencia}` | Consultar un enlace o QR | — | **200** `VistaPublica`<br>Errores: 400, 404, 410, 429, 503 |
| E04_08 | GET | `/publico/{slug}/ofertas/{referencia}/recorrido` | Consultar el recorrido 3D y sus lotes | — | **200** `Recorrido`<br>Errores: 400, 404, 410, 429, 503 |
| E04_03 | GET | `/publico/{slug}/ofertas/{referencia}/imagenes/{archivoId}` | Descargar imagen depurada | — | **200** `image/jpeg / image/png`<br>Errores: 400, 404, 410, 429, 503 |

---

## 3.12 Respuesta a consultas

**Propósito.** Dar a quien atiende un texto correcto y un enlace para compartir, con la garantía de que siguen vigentes al momento de copiarlos.

**Pantalla:** `/panel/[slug]/respuesta`.

### Funcionalidades principales

- Preparar una respuesta a partir de una oferta publicada.
- Volver a abrir una preparación propia.
- Copiar o compartir el texto con el enlace.
- Cancelarla.

### Texto que genera

```text
{título} (ref. {referencia}), en {zona}.
{En venta | En alquiler}, disponible · {superficie} · {precio}.
Fotos y ubicación: {enlace}
```

### Reglas de negocio

- **RN-123** Solo se prepara sobre una oferta publicada y disponible, con su permiso de ubicación vigente (`oferta_no_elegible`). <sub>[respuesta/rutas.py](../../apps/api/inmorural_api/respuesta/rutas.py)</sub>
- **RN-124** La versión comercial tiene que ser la actual (409). <sub>[respuesta/rutas.py](../../apps/api/inmorural_api/respuesta/rutas.py)</sub>
- **RN-125** La respuesta vence a los 30 minutos. <sub>[respuesta/rutas.py](../../apps/api/inmorural_api/respuesta/rutas.py)</sub>
- **RN-126** También vence si cambia lo publicado: precio, contenido, visibilidad, disponibilidad, permiso o estado de la inmobiliaria. <sub>[respuesta/rutas.py](../../apps/api/inmorural_api/respuesta/rutas.py)</sub>
- **RN-127** Una respuesta vencida o cancelada no entrega texto ni enlace. <sub>[respuesta/modelos.py](../../apps/api/inmorural_api/respuesta/modelos.py)</sub>
- **RN-128** Copiar vuelve a comprobar todo en el momento. Si venció responde 409. <sub>[respuesta/rutas.py](../../apps/api/inmorural_api/respuesta/rutas.py)</sub>
- **RN-129** Solo la ve y la usa quien la preparó (404 para el resto). <sub>[respuesta/rutas.py](../../apps/api/inmorural_api/respuesta/rutas.py)</sub>
- **RN-130** No se guardan destinatario, saludo, canal ni el texto. <sub>[respuesta/texto.py](../../apps/api/inmorural_api/respuesta/texto.py)</sub>
- **RN-131** El precio se muestra como «Precio a consultar» si no está informado. La superficie va en hectáreas para campos, en m² para lotes y en m² cubiertos para casas. <sub>[respuesta/texto.py](../../apps/api/inmorural_api/respuesta/texto.py)</sub>

### Endpoints

| ID | Método | Ruta | Descripción | Parámetros clave | Respuesta esperada |
|---|---|---|---|---|---|
| E04_04 | POST | `/agencias/{agenciaId}/preparaciones` | Preparar una respuesta | Cabeceras: `Idempotency-Key`<br>Cuerpo: `Preparar` | **201** `PreparacionCreada`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E04_05 | GET | `/agencias/{agenciaId}/preparaciones/{preparacionId}` | Recuperar una preparación propia | — | **200** `Preparacion`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E04_06 | POST | `/agencias/{agenciaId}/preparaciones/{preparacionId}/salida` | Revalidar para copiar o cancelar | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `Salida` | **200** `Habilitacion`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |

---

## 3.13 Canales externos

**Propósito.** Que un aviso no siga vivo en otro sitio cuando la propiedad ya no se ofrece. **El sistema no se conecta con esos sitios:** lleva la cuenta de lo que falta bajar y de quién lo confirmó.

**Pantallas:** `/panel/[slug]/canales` y `/panel/[slug]/canales/[numero]`. Guía de uso: [canales.md](../operacion/canales.md).

### Funcionalidades principales

- Configurar hasta dos canales con titular, suplente y plazo.
- Ver las bajas pendientes, vencidas y confirmadas.
- Confirmar una baja con una constancia escrita.

### Reglas de negocio

- **RN-132** Hay como máximo dos canales por inmobiliaria. <sub>[canales/rutas.py](../../apps/api/inmorural_api/canales/rutas.py)</sub>
- **RN-133** Titular y suplente son personas distintas (`suplente_id`), activas y con perfil de encargado o vendedor. <sub>[canales/rutas.py](../../apps/api/inmorural_api/canales/rutas.py)</sub>
- **RN-134** El plazo va de 1 a 168 horas y corre desde que la propiedad deja de ofrecerse. <sub>[canales/modelos.py](../../apps/api/inmorural_api/canales/modelos.py)</sub>
- **RN-135** No se cambia el nombre de un canal con bajas pendientes: esos avisos siguen en el sitio anterior (`nombre`). <sub>[canales/rutas.py](../../apps/api/inmorural_api/canales/rutas.py)</sub>
- **RN-136** Las bajas pendientes no se guardan: se calculan con las ofertas que dejaron de ofrecerse y los canales que ya existían. <sub>[canales/consultas.py](../../apps/api/inmorural_api/canales/consultas.py)</sub>
- **RN-137** Solo confirma el titular o el suplente de ese canal. Ni el encargado confirma por otro (403). <sub>[canales/rutas.py](../../apps/api/inmorural_api/canales/rutas.py)</sub>
- **RN-138** Si el titular o el suplente dejan de estar activos, el canal queda bloqueado y no se confirma nada (`canal_bloqueado`). <sub>[canales/rutas.py](../../apps/api/inmorural_api/canales/rutas.py)</sub>
- **RN-139** Si la propiedad volvió a ofrecerse, o la baja ya está confirmada, responde 409. <sub>[canales/rutas.py](../../apps/api/inmorural_api/canales/rutas.py)</sub>
- **RN-140** El resultado es `retirada` o `no_publicada`, siempre con constancia. <sub>[canales/modelos.py](../../apps/api/inmorural_api/canales/modelos.py)</sub>

> El sistema no manda avisos por una baja vencida: hay que mirar la pantalla «Canales».

### Endpoints

| ID | Método | Ruta | Descripción | Parámetros clave | Respuesta esperada |
|---|---|---|---|---|---|
| E09_02 | GET | `/agencias/{agenciaId}/canales` | Ver los canales y las bajas pendientes | — | **200** `Canales`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E09_04 | PUT | `/agencias/{agenciaId}/canales/{numero}` | Guardar un canal y sus responsables | Cabeceras: `Idempotency-Key`, `X-Version-Esperada`<br>Cuerpo: `GuardarCanal` | **200** `Canal`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |
| E09_06 | GET | `/agencias/{agenciaId}/ofertas/{ofertaId}/bajas` | Ver las bajas por canal de una oferta | — | **200** `BajasDeOferta`<br>Errores: 400, 401, 403, 404, 429, 503 |
| E09_05 | POST | `/agencias/{agenciaId}/ofertas/{ofertaId}/bajas` | Confirmar la baja en un canal | Cabeceras: `Idempotency-Key`<br>Cuerpo: `ConfirmarBaja` | **200** `BajaDeCanal`<br>Errores: 400, 401, 403, 404, 409, 422, 429, 503 |

En E09_04, `X-Version-Esperada` se omite al crear el canal.

---

## 3.14 Tareas en segundo plano

**Propósito.** Hacer lo lento sin frenar la pantalla. Hoy hay una sola tarea: `preparar_copia`, la copia sin metadatos de cada foto.

**Componente:** [apps/worker](../../apps/worker/inmorural_worker). Sin pantalla ni endpoints.

### Funcionalidades principales

- Tomar la siguiente tarea lista, alternando entre inmobiliarias.
- Reintentar con esperas crecientes.
- Separar para revisión lo que no se pudo completar.
- Avisar una vez por minuto que la cola avanza.

### Reglas de negocio

- **RN-141** La tarea se guarda en la misma transacción que el cambio que la pide. <sub>[trabajos/__init__.py](../../apps/api/inmorural_api/trabajos/__init__.py)</sub>
- **RN-142** Quien toma una tarea tiene 120 segundos. Al vencer, otro la puede retomar y el intento anterior ya no confirma. <sub>[cola/__init__.py](../../apps/worker/inmorural_worker/cola/__init__.py)</sub>
- **RN-143** Hay hasta 5 intentos, con esperas de 30 segundos, 2, 10 y 30 minutos. Después queda en `revision`. <sub>[cola/__init__.py](../../apps/worker/inmorural_worker/cola/__init__.py)</sub>
- **RN-144** Las tareas de una inmobiliaria suspendida no se atienden. <sub>[cola/__init__.py](../../apps/worker/inmorural_worker/cola/__init__.py)</sub>
- **RN-145** Antes de confirmar se revisa si quien pidió la tarea conserva su acceso. En modo `sombra`, el valor por defecto, solo queda anotado; en `activa`, la tarea pasa a `revision`. <sub>[cola/acceso.py](../../apps/worker/inmorural_worker/cola/acceso.py)</sub>

> `[PENDIENTE DE DEFINICIÓN / INFERIDO DEL CÓDIGO]` El código marca los tiempos y la cantidad de intentos como valores iniciales, a confirmar con las decisiones D02 y D08.

---

## 3.15 Reapertura después de una restauración

**Propósito.** Evitar que una copia vieja vuelva a publicar algo que ya se había dado de baja.

**Componente:** `python -m inmorural_api.recuperacion`. Sin pantalla ni endpoints: lo usa quien opera el servidor.

### Funcionalidades principales

| Comando | Qué hace |
|---|---|
| `cerrar` | Cierra lo público |
| `inmobiliarias` | Lista las inmobiliarias activas |
| `lista <inmobiliaria>` | Lista accesos, ofertas, fotos y ubicaciones exactas para confirmar |
| `panel` | Suspende los accesos marcados como baja, con lo público todavía cerrado |
| `comprobar` | Dice qué falta para reabrir |
| `reabrir` | Comprueba y, si no falta nada, abre lo público |
| `ultimo` | Muestra el momento del último cambio recuperado |

### Reglas de negocio

- **RN-146** Mientras está cerrado, el catálogo, las fichas, las fotos públicas, el recorrido y las respuestas dan 503. El panel y la solicitud de alta siguen abiertos. <sub>[inmorural_api/conciliacion.py](../../apps/api/inmorural_api/conciliacion.py)</sub>
- **RN-147** Si no se puede saber si está cerrado, se considera cerrado. <sub>[inmorural_api/conciliacion.py](../../apps/api/inmorural_api/conciliacion.py)</sub>
- **RN-148** Cada elemento de la lista lleva una decisión, quién la tomó y cuándo. Si después cambió, la decisión ya no vale. <sub>[recuperacion/__init__.py](../../apps/api/inmorural_api/recuperacion/__init__.py)</sub>
- **RN-149** No se abre el panel si una inmobiliaria que sigue activa quedaría sin encargado. <sub>[recuperacion/__main__.py](../../apps/api/inmorural_api/recuperacion/__main__.py)</sub>
- **RN-150** No se reabre si falta una foto en el almacén o si la base no está en la migración que espera la versión. <sub>[recuperacion/__main__.py](../../apps/api/inmorural_api/recuperacion/__main__.py)</sub>

---

## Resumen

| Dato | Cantidad |
|---|---|
| Módulos | 15 |
| Reglas de negocio | 150 |
| Operaciones de la API | 58, más 2 sondas de salud |

[Índice](README.md) · Anterior: [2. Arquitectura](02-arquitectura.md) · Siguiente: [4. Procesos de negocio](04-procesos.md)
