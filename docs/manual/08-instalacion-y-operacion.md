# 8. Guía de Instalación, Operación y Mantenimiento

[Índice](README.md) · Anterior: [7. Plan de pruebas](07-plan-de-pruebas.md)

Para quien levanta el proyecto en su equipo y para quien lo opera en un servidor. Los comandos se ejecutan **desde la raíz del repositorio**. En Windows, los que empiezan con `bash` se corren en Git Bash.

---

## Elegir el procedimiento de operación

Para desarrollo usá el arranque local con Compose. Para una instalación con servicios separados consultá infra/easypanel.md. El antecedente del 30 de diciembre registra la portada, la pantalla de ingreso y la ruta de salud. Sigue pendiente confirmar las imágenes activas, ingresar con una cuenta y completar la carga de una foto en ese entorno.

Antes de autorizar datos reales se necesitan respaldos externos recuperables, segundo factor para los perfiles críticos, alertas con acuse, responsables y una prueba de regreso. El responsable de salida debe cotejar el contenido desplegado con la versión que recibió la aprobación.

Identificá por separado el sitio de demostración y el entorno de la aplicación. La disponibilidad de las maquetas no comprueba el estado del servidor ni de sus copias de respaldo. [Consultar versiones](../actualizacion/versiones.md).

[Comparar versiones y fuentes](../actualizacion/versiones.md) · [Guía de carga](../actualizacion/carga.md)

## 8.1 Requisitos y variables de entorno

### Requisitos

| Necesario | Para qué |
|---|---|
| Docker con Compose | Todo el sistema corre en contenedores |
| Git | Bajar el repositorio |
| Bash (Git Bash en Windows) | Los guiones de `infra/` y `pruebas/` |
| Claves de una instancia de Clerk | Ingresar desde el navegador. Sin ellas todo levanta, pero nadie puede entrar |
| Conexión a internet | Descargar las imágenes, ingresar con Clerk y ver los mapas |

No hace falta instalar Python, Node ni PostgreSQL.

`[PENDIENTE DE DEFINICIÓN / INFERIDO DEL CÓDIGO]` No hay requisitos mínimos de servidor aprobados. La documentación propone un servidor de 16 GB y medir el consumo real. Los límites de memoria que declara Compose son 1 GB para la API, 1 GB para el trabajador, 512 MB para los respaldos y 256 MB para el almacén, además de los servicios de observación.

### Variables que se pueden cambiar

**Ninguna es obligatoria:** todas tienen un valor por defecto. Se definen antes de ejecutar Compose.

| Variable | Ejemplo o valor por defecto | Para qué sirve |
|---|---|---|
| `INMORURAL_NOMBRE` | `inmorural.localhost` | Nombre del sitio. Con otro nombre, la entrada responde 421 |
| `INMORURAL_PUERTO_HTTPS` | `8443` | Puerto del sitio |
| `INMORURAL_PUERTO_HTTP` | `8080` | Puerto que redirige a HTTPS |
| `INMORURAL_SITIO` | `https://inmorural.localhost:8443` | Dirección que llevan los enlaces y los códigos QR |
| `INMORURAL_VERSION` | `local` | Etiqueta de las imágenes. Conviene el commit |
| `INMORURAL_ORIGENES` | vacío | Otros sitios que pueden llamar a la API, separados por comas |
| `INMORURAL_CLERK_ORIGENES` | la dirección del sitio | Desde qué sitios puede venir una sesión |
| `INMORURAL_EXIGIR_SEGUNDO_FACTOR` | `no` | `si` lo exige para actuar como encargado |
| `INMORURAL_REVALIDAR_ACCESO` | `sombra` | `activa` frena las tareas de quien perdió el acceso; `sombra` solo lo anota |
| `INMORURAL_TRABAJADOR_SIN_TAREAS` | `0` | `1` deja al trabajador sin tomar tareas |
| `INMORURAL_PUERTO_JAEGER` | `16686` | Puerto de las trazas |
| `INMORURAL_PUERTO_GRAFANA` | `13000` | Puerto de los tableros |
| `INMORURAL_HISTORIAL` | `infra/entregas.log` | Dónde se anotan las entregas |
| `INMORURAL_PROYECTO` | `inmorural-restauracion` | Proyecto donde se restaura. Se usa `inmorural` en un servidor nuevo |
| `COMPOSE_PROJECT_NAME` | `inmorural` | Variable propia de Docker. Separa dos entornos en el mismo equipo |

### Variables que fija Compose

No se cambian a mano. Sirven para entender el código o diagnosticar.

| Variable | Valor | Quién la usa |
|---|---|---|
| `INMORURAL_BASE_USUARIO` | Uno por servicio, como `inmorural_api` | API, trabajador y preparación |
| `INMORURAL_BASE_SERVIDOR`, `_PUERTO`, `_NOMBRE` | `base`, `5432`, `inmorural` (del código) | API y trabajador |
| `INMORURAL_API_URL` | `http://api:8000` | Web |
| `INMORURAL_ALMACEN_URL` | `http://almacen:3900` | API y trabajador |
| `INMORURAL_ALMACEN_CUBETA` | `inmorural-fotos` | API y trabajador |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | `http://collector:4318` | API, trabajador y web |

### Claves

**Las claves no son variables de entorno.** Se generan solas en el primer arranque y quedan en volúmenes de Docker, uno por uso. Cada servicio monta solo el suyo.

Las que vienen de afuera se escriben en un archivo **fuera del proyecto** y se cargan con un guion:

| Dato | Ejemplo | Para qué | Cómo se carga |
|---|---|---|---|
| `NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY` | `pk_test_…` | Identificar la instancia de Clerk | `infra/cargar-claves-clerk.sh` |
| `CLERK_SECRET_KEY` | `sk_test_…` | Crear cuentas y cambiar contraseñas | El mismo |
| `ESRI_API_KEY` | opcional | Imagen del recorrido 3D. Sin ella se usa la del IGN sobre Sentinel-2 | El mismo |
| `INMORURAL_ADMIN_CORREO` | `administracion@ejemplo.com` | Cuenta de administración. Sin él se usa una de prueba | El mismo |
| `URL`, `REGION`, `CUBETA`, `CLAVE_ID`, `CLAVE_SECRETA` | datos del proveedor | Destino externo de los respaldos | `infra/respaldos/configurar.sh destino` |

---

## 8.2 Despliegue local

```mermaid
flowchart TB
    A["1. Bajar y levantar"] --> B["2. Abrir el sitio"] --> C["3. Cargar datos<br/>de ensayo"] --> D["4. Habilitar<br/>el ingreso"]
    D --> E["Claves de Clerk"] --> F["Vincular usuario"] --> G(["Listo para ingresar"])
```

*Figura 45. Pasos de la instalación local.*

### Paso 1. Bajar y levantar

```bash
git clone https://github.com/cachi001/inmo-rural.git
cd inmo-rural
docker compose -f infra/compose.yml up --build --wait
```

El comando termina cuando todo está listo. Crea las claves, la base, sus usuarios, las 23 migraciones y el almacén de fotos.

### Paso 2. Abrir el sitio

Entrá a <https://inmorural.localhost:8443>. El certificado es propio, así que el navegador pide aceptarlo.

### Paso 3. Cargar datos de ensayo

```bash
docker compose -f infra/compose.yml run --rm --build datos
```

Agrega dos inmobiliarias inventadas, `ensayo-norte` y `ensayo-sur`. Repetirlo no duplica nada. Si encuentra otra inmobiliaria en la base, se niega a correr.

### Paso 4. Habilitar el ingreso

1. En el panel de Clerk, configurá la instancia:
   - correo y contraseña, con los ingresos externos apagados;
   - 15 caracteres como mínimo y rechazo de contraseñas filtradas;
   - edición del correo restringida.
2. Guardá las dos claves en `~/.inmorural/credenciales/.env`, fuera del proyecto.
3. Cargalas y reiniciá la API y la web:

```bash
bash infra/cargar-claves-clerk.sh
```

```bash
docker compose -f infra/compose.yml up --build --wait --force-recreate api web
```

4. Vinculá un usuario de Clerk a una persona de ensayo:

```bash
docker compose -f infra/compose.yml run --rm --build datos python -m datos_sinteticos.vincular user_XXXX encargado-norte
```

También están `vendedor-norte`, `colaborador-norte`, `encargado-sur` y `persona-compartida`, que pertenece a las dos inmobiliarias. La cuenta de administración se explica en [infra/README](../../infra/README.md#cuenta-de-administración).

### Uso diario

| Para | Comando |
|---|---|
| Ver el estado | `docker compose -f infra/compose.yml ps` |
| Seguir los registros | `docker compose -f infra/compose.yml logs -f api` |
| Consultar la base | `docker compose -f infra/compose.yml exec base psql -U inmorural` |
| Aplicar un cambio de código | `docker compose -f infra/compose.yml up --build --wait` |
| Apagar, sin perder datos | `docker compose -f infra/compose.yml down` |

> **Cuidado:** agregar `-v` al apagar borra la base, las fotos y todas las claves. No se puede deshacer.

---

## 8.3 Entrega de una versión y vuelta atrás

### Qué falta para producción

El procedimiento de Compose se ensayó de forma aislada. Existe una instalación inicial documentada en EasyPanel. El estado operativo actual y la autorización para usar datos reales siguen pendientes.

| Tema | Situación |
|---|---|
| Servidor y proveedor | Hay un antecedente de EasyPanel en Hostinger. Confirmar capacidad, plan y versión en uso. |
| Dominio y titular | Confirmar el dominio operativo, la titularidad y quién renovará el servicio. |
| Certificado público | El certificado de Compose es local. Validar por separado la terminación TLS y la renovación del dominio público. |
| Entrada | Compose escucha en el equipo local. El acceso del servidor usa la entrada y el proxy de la plataforma. |
| Ingreso | Comprobar el ingreso con cuenta de ensayo del entorno correspondiente y el vínculo a la agencia. |
| Segundo factor | Verificar la activación y la recuperación de cuentas críticas con el proveedor. |
| Respaldos | Confirmar una copia externa y restaurar datos y fotos en una réplica aislada. |
| Avisos | Obtener acuse del titular y del suplente en un ensayo de guardia. |

[Guía del entorno con servicios separados](../../infra/easypanel.md)

### Preparar un entorno con Compose

Estos pasos salen de los guiones que existen. Los que dependen de la tabla anterior no se pueden completar todavía.

1. Instalar Docker con Compose y bajar el repositorio en la versión a entregar.
2. Definir `INMORURAL_NOMBRE` y los puertos. La dirección pública sale de ellos, salvo que se indique `INMORURAL_SITIO`.
3. Cargar las claves reales de Clerk con `INMORURAL_ADMIN_CORREO`.
4. Entregar la primera versión, como se explica abajo.
5. Cargar el destino de respaldos y exportar las claves de cifrado:

```bash
bash infra/respaldos/configurar.sh destino ~/respaldos/destino.env
```

```bash
bash infra/respaldos/configurar.sh claves ~/respaldos/claves.env
```

6. Guardar `claves.env` **fuera del servidor**. Sin ese archivo las copias no se pueden leer.
7. Ensayar una restauración antes de cargar datos reales:

```bash
bash infra/respaldos/ensayo.sh
```

### Entregar una versión

```mermaid
flowchart TB
    A(["Versión nueva"]) --> B["Construir las imágenes<br/>con su etiqueta"]
    B --> C["bash infra/entregar.sh versión"]
    C --> D{"¿Están todas<br/>las imágenes?"}
    D -->|No| R1(["Rechazada. No cambió nada"])
    D -->|Sí| E["Usuarios, migraciones y almacén"]
    E --> F{"¿Migró bien?"}
    F -->|No| R1
    F -->|Sí| G["Prueba API, trabajador y web<br/>nuevos, sin tráfico"]
    G --> H{"¿Responden en 60 s?"}
    H -->|No| R1
    H -->|Sí| I["Reemplaza los contenedores"]
    I --> J{"¿Quedó sano?"}
    J -->|No| R2(["Vuelve sola a la anterior"])
    J -->|Sí| K(["Entregada y anotada"])
```

*Figura 46. Pasos de una entrega.*

1. Construir las imágenes con la etiqueta de la versión. Se recomienda el commit:

```bash
export INMORURAL_VERSION=$(git rev-parse --short HEAD)
```

```bash
docker compose -f infra/compose.yml build
```

2. Entregar:

```bash
bash infra/entregar.sh "$INMORURAL_VERSION"
```

3. Revisar el resultado en `infra/entregas.log`. Puede decir `entregada`, `rechazada` con su motivo o `falló al reemplazar`.

El sitio se corta unos segundos durante el reemplazo. En dos mediciones locales del equipo fueron 9 y 17 segundos; en la verificación de este manual, 18.

### Volver atrás

Es el mismo comando, con la versión anterior:

```bash
bash infra/entregar.sh <version-anterior>
```

- Los datos se conservan. **La base no vuelve atrás**: por eso cada migración tiene que ser compatible con la versión anterior ([5.5](05-modelo-de-datos.md#55-migraciones)).
- Las imágenes de la versión anterior tienen que seguir en el servidor.

### Restaurar una copia

```bash
bash infra/respaldos/restaurar.sh destino.env claves.env ultimo
```

Se restaura en un proyecto aparte, sin tocar el que está en marcha. En lugar de `ultimo` se puede indicar un momento. Si se perdió todo, el recorrido completo está en [4.7](04-procesos.md#47-restauración-y-reapertura) y en [recuperación total](../../infra/recuperacion/README.md).

---

## 8.4 Registros y monitoreo

### Dónde mirar

```mermaid
flowchart LR
    S["API, trabajador<br/>y web"] --> C["Collector"]
    C --> L["Loki<br/>registros"] & J["Jaeger<br/>trazas"] & P["Prometheus<br/>métricas"]
    L & P --> G["Grafana"]
    P --> A["Alertmanager"] --> V["Registro local<br/>de avisos"]
```

*Figura 47. De dónde salen los registros, las trazas y los avisos.*

| Qué | Dónde | Se conserva |
|---|---|---|
| Registros recientes | `docker compose -f infra/compose.yml logs --since 15m api` | 3 archivos de 10 MB por servicio |
| Registros buscables | Loki, desde Grafana | 14 días |
| Trazas | Jaeger, <http://127.0.0.1:16686> | 7 días |
| Métricas y tableros | Grafana, <http://127.0.0.1:13000> | 30 días o 2 GB |
| Avisos | `docker compose -f infra/compose.yml logs avisos` | Como los registros recientes |
| Entregas | `infra/entregas.log` | Sin límite |

```mermaid
---
config:
  xyChart:
    width: 900
    height: 170
    showDataLabel: true
  themeVariables:
    xyChart:
      plotColorPalette: "#7db1ee"
---
xychart-beta horizontal
    x-axis ["Métricas (o 2 GB)", "Registros en Loki", "Trazas"]
    y-axis "Días" 0 --> 30
    bar [30, 14, 7]
```

*Figura 48. Días que se conserva cada dato de observación.*

Los puertos de Jaeger y Grafana no están abiertos de entrada. Se habilitan mientras corre este comando:

```bash
docker compose -f infra/compose.yml up visor
```

**Tableros:** Entrega, Base de datos, Tareas y Estado de la telemetría.

### Seguir un pedido

Todo error de la API trae un `trace_id`. Con ese valor, o con el identificador del comando, se arma el recorrido completo:

```bash
docker compose -f infra/compose.yml run --rm buscar <trace_id>
```

Los registros tienen mensajes fijos y solo campos permitidos. No llevan nombres, correos, direcciones ni contenido: si algo no aparece, es a propósito.

### Alertas

| Alerta | Cuándo avisa |
|---|---|
| [ApiNoDisponible](../../infra/alertas/README.md#apinodisponible) | La API o la base no responden desde hace 2 minutos |
| [WebNoDisponible](../../infra/alertas/README.md#webnodisponible) | La web no responde desde hace 2 minutos |
| [LecturasLentas](../../infra/alertas/README.md#lecturaslentas) | El percentil 95 supera 0,8 s durante 5 minutos |
| [EscriturasLentas](../../infra/alertas/README.md#escrituraslentas) | El percentil 95 supera 1,5 s durante 5 minutos |
| [ErroresDeLaApi](../../infra/alertas/README.md#erroresdelaapi) | Más del 1 % de errores durante 5 minutos |
| [TareaEnRevision](../../infra/alertas/README.md#tareaenrevision) | Una tarea agotó sus intentos |
| [TareaDemorada](../../infra/alertas/README.md#tareademorada) | Una tarea esperó más de 5 minutos |
| [TrabajadorDetenido](../../infra/alertas/README.md#trabajadordetenido) | La cola dejó de avanzar |
| [BajaSinCupo](../../infra/alertas/README.md#bajasincupo) | Una baja se rechazó por falta de lugar |
| [MuchosRechazosPorCupo](../../infra/alertas/README.md#muchosrechazosporcupo) | Hay muchos rechazos por falta de lugar |
| [SinTelemetria](../../infra/alertas/README.md#sintelemetria) | No llegan métricas desde hace 5 minutos |
| [RespaldoDetenido](../../infra/alertas/README.md#respaldodetenido) | Las copias dejaron de avanzar |

Cada enlace lleva los pasos a seguir. Los límites son provisorios.

**Nadie recibe estos avisos:** solo quedan en un registro local. Se decidió usar Sentry más adelante.

**Lo que ninguna alerta detecta:** el servidor entero caído, NGINX caído, Clerk o los mapas sin servicio, y la falta de un destino de respaldos.

### Mantenimiento periódico

Tareas que surgen del código. `[PENDIENTE DE DEFINICIÓN / INFERIDO DEL CÓDIGO]` La frecuencia y el responsable no están definidos.

- Mirar los avisos y el último renglón de los respaldos.
- Revisar en «Canales» si hay bajas vencidas. El sistema no las avisa.
- Listar las tareas en `revision` y las fotos a medias ([8.5](#85-errores-comunes)).
- Controlar el espacio en disco: las fotos y sus copias no se borran solas.
- Ensayar la restauración.
- Antes de pasar `INMORURAL_REVALIDAR_ACCESO` a `activa`, mirar en el tablero Tareas cuántas se habrían frenado.

---

## 8.5 Errores comunes

### Al instalar

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| El puerto está en uso | Otro programa usa 8443 u 8080 | Definir `INMORURAL_PUERTO_HTTPS` e `INMORURAL_PUERTO_HTTP` y levantar de nuevo |
| El navegador advierte sobre el certificado | Es propio, no público | Aceptarlo. Es lo esperado en local |
| Responde 421 | Se entró con otro nombre, como `127.0.0.1` | Usar el nombre del sitio o cambiar `INMORURAL_NOMBRE` |
| No se puede ingresar | Faltan las claves de Clerk | Cargarlas, como en el [paso 4](#paso-4-habilitar-el-ingreso) |
| Ingresa, pero recibe 403 | La cuenta de Clerk no está vinculada | Vincularla con `datos_sinteticos.vincular` |
| 401 después de cambiar la dirección | La sesión viene de un sitio no declarado | Revisar `INMORURAL_CLERK_ORIGENES` |
| Un servicio no arranca y nombra una clave | Falta ese archivo en su volumen | Volver a ejecutar `up`, que corre la preparación |
| Un guion falla con `mktemp` o «command not found» | Git Bash no puede escribir en `/tmp` o le faltan programas básicos, como `wc` | Definir `TMPDIR` con una carpeta propia y revisar la instalación de Git Bash |
| Falla una migración | El error nombra cuál | La base quedó en la anterior. Corregir y repetir |
| `datos` se niega a correr | Hay una inmobiliaria que no es de ensayo | Es a propósito: no mezcla datos reales con inventados |

### Al operar

```mermaid
flowchart TB
    A(["Responde 503"]) --> H["Anotar la hora"] --> B{"¿El panel<br/>funciona?"}
    B -->|Sí| C["Cerrado por una restauración:<br/>terminar la reapertura"]
    B -->|No| D["Ver el estado y levantar<br/>API y base"]
    D --> E{"¿Se recuperó antes<br/>de 30 minutos?"}
    E -->|Sí| F(["Seguir"])
    E -->|No| G(["Pasar a la planilla"])
```

*Figura 49. Primeros pasos si el sitio falla.*

| Síntoma | Qué hacer |
|---|---|
| **El sitio responde 503** | Ver `ps`. Si cayó la API o la base: `docker compose -f infra/compose.yml up -d --wait api base` |
| Lo público da 503 y el panel funciona | El sitio está cerrado por una restauración. Terminar la [reapertura](04-procesos.md#47-restauración-y-reapertura) |
| 429 | Demasiados pedidos a la vez. Esperar y repetir. Si es seguido, mirar `MuchosRechazosPorCupo` |
| 409 al guardar | Otra persona lo cambió antes. Recargar y repetir |
| 503 solo al enviar o aprobar | Falló la regla RN08. Se puede seguir ocultando y retirando |
| Una foto no pasa de «pendiente» | Mirar el trabajador y las tareas en `revision`, como se explica abajo |
| No se sabe si un cambio se guardó | Repetir con la misma clave o consultar su resultado. No hacerlo con otra clave |
| El mapa no aparece | Es un servicio de terceros. La lista, las fichas y las bajas siguen funcionando |
| Clerk no responde | Las sesiones abiertas siguen mientras duren. No se puede ingresar ni sumar gente |
| Las trazas no llegan | El sistema sigue atendiendo. Los registros quedan en `docker compose logs` |

**Si no se recupera, a los 30 minutos se pasa a la planilla.** Los pasos están en la [guía de canales](../operacion/canales.md#si-el-sistema-no-anda). La tabla completa, por tipo de corte, está en [fallas parciales](../../pruebas/fallas/README.md).

### Resolver tareas y fotos a medias

```mermaid
flowchart LR
    A["Listar las tareas<br/>en revisión"] --> B["Buscar la causa<br/>en los registros"] --> C["Corregirla"] --> D["Reintentar:<br/>cinco intentos más"]
```

*Figura 50. Cómo se resuelve una tarea en revisión.*

1. Ver qué quedó en `revision`:

```bash
docker compose -f infra/compose.yml exec -T worker python -m inmorural_worker.recuperacion tareas <agencia>
```

2. Buscar la causa en los registros y corregirla. Si no, volverá a fallar.
3. Reintentar. Recibe cinco intentos más:

```bash
docker compose -f infra/compose.yml exec -T worker python -m inmorural_worker.recuperacion reintentar <agencia> <tarea>
```

4. Listar las fotos fallidas y los archivos sin registro. Este comando no borra nada:

```bash
docker compose -f infra/compose.yml exec -T worker python -m inmorural_worker.recuperacion fotos <agencia>
```

**No cambiar el estado a mano en la base.** Una carga en curso también aparece sin registro: conviene mirar de nuevo más tarde.

### Registrar el permiso de una ubicación exacta

No tiene pantalla. Lo ejecuta quien opera el servidor, cuando un encargado ya verificó la constancia del propietario. La constancia se escribe después de ejecutar el comando, para que no quede en el historial:

```bash
docker compose -f infra/compose.yml exec -T api python -m inmorural_api.ubicacion.permiso alta --agencia <id> --revision <id> --persona <id> --version <n> --clave <uuid> --desde 2027-01-01T00:00:00-03:00 --hasta 2027-07-01T00:00:00-03:00
```

Con `baja`, sin fechas y con el motivo en lugar de la constancia, se retira. Es definitivo. El detalle está en [infra/README](../../infra/README.md#permiso-para-una-ubicación-exacta).

[Índice](README.md) · Anterior: [7. Plan de pruebas](07-plan-de-pruebas.md)
