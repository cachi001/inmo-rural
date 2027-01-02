# 2. Arquitectura del Sistema e Infraestructura

[Índice](README.md) · Anterior: [1. Visión general](01-vision-general.md) · Siguiente: [3. Módulos](03-modulos.md)

Fuentes: [compose.yml](../../infra/compose.yml), [infra/README.md](../../infra/README.md), [principal.py](../../apps/api/inmorural_api/principal.py), [auth/](../../apps/api/inmorural_api/auth) y los archivos de dependencias.

## Dos formas de ejecutar el sistema

Compose reúne los servicios en la PC y en los ensayos. La guía de EasyPanel en Hostinger documenta siete servicios separados. En ese esquema, la entrada trabaja detrás del proxy y la preparación agrupa usuarios, migraciones, administrador y almacén. El procedimiento de entrega de Compose no se aplica automáticamente a EasyPanel.

Se incorporaron ajustes para nombres largos de servicios y para el nombre interno del almacén. En la referencia integrada también cambió la portada. La versión efectiva del servidor y los servicios de respaldo y alerta requieren verificación independiente.

El sitio de maquetas es estático e independiente del panel, la API y el almacenamiento. Los cambios en el proyecto no actualizan automáticamente la copia publicada. [Consultar versiones](../actualizacion/versiones.md).

[Comparar versiones y fuentes](../actualizacion/versiones.md) · [Guía de carga](../actualizacion/carga.md)

## 2.1 Estilo arquitectónico

**Monolito modular en cliente-servidor, con un trabajador aparte.** Una sola API concentra todas las reglas. Está dividida por función de negocio, y las tareas lentas se atienden en otro proceso.

```text
inmo-rural/
├── apps/
│   ├── api/inmorural_api/     API: una carpeta por módulo de negocio
│   ├── worker/                Trabajador de segundo plano
│   └── web/                   Sitio público y panel (Next.js)
├── packages/
│   ├── comun/                 Base, almacén, imágenes y telemetría compartidos
│   ├── cliente/               Cliente TypeScript generado desde el contrato
│   └── georef/                Provincias y localidades
├── infra/                     Contenedores, entrada, respaldos y alertas
├── pruebas/                   Fallas, recuperación y transición
└── Definitiva/anexos/         Contrato OpenAPI y permisos
```

| Rasgo | Evidencia en el código |
|---|---|
| **Monolito, no microservicios** | Una sola aplicación FastAPI y una sola base. Los módulos se llaman entre sí con funciones de Python, no por red |
| **Modular por negocio** | Cada carpeta (`ofertas`, `revision`, `ubicacion`…) tiene sus `rutas.py`, `modelos.py` y `consultas.py`. [registro.py](../../apps/api/inmorural_api/registro.py) las suma solas |
| **Contrato primero** | [openapi.json](../../Definitiva/anexos/openapi.json) define las operaciones y de ahí se genera el cliente de la web |
| **Cliente-servidor** | La web nunca toca la base: todo pasa por la API |
| **Cola en la base** | El trabajador lee la tabla `trabajo`. La tarea se guarda en la misma transacción que el cambio que la origina |

**No es una arquitectura hexagonal estricta.** Las rutas ejecutan SQL directamente y no hay una capa de puertos general. Sí hay interfaces puntuales para reemplazar piezas externas: `Almacen`, `Cuentas` y el motor de la regla RN08.

El contrato y el código coinciden: las 58 operaciones de `openapi.json` existen en la API con el mismo identificador, método y ruta, y no hay ninguna de más.

## 2.2 Stack tecnológico

### Frontend

| Tecnología | Versión | Uso |
|---|---|---|
| Next.js | 16.5.3 | Sitio público y panel |
| React / React DOM | 19.3.1 | Interfaz |
| TypeScript | 6.0.3 | Lenguaje, en modo estricto |
| @clerk/nextjs | 7.15.3 | Ingreso y sesión |
| MapLibre GL | 6.23.1 | Mapas y recorrido 3D |
| uqr | 0.1.3 | Código QR |
| pino | 10.4.0 | Registros |
| Node.js / pnpm | 26 / 12.31.0 | Ejecución y paquetes |

### Backend y trabajador

| Tecnología | Versión | Uso |
|---|---|---|
| Python | 3.14 | Lenguaje |
| FastAPI / Starlette | 0.168.5 / 1.11.2 | API |
| Uvicorn | 0.58.0 | Servidor de la API |
| Pydantic | 2.14.4 | Validación de datos |
| SQLAlchemy | 2.1.10 | Acceso a la base |
| Alembic | 1.20.1 | Migraciones |
| psycopg | 3.3.11 | Controlador de PostgreSQL |
| PyJWT / cryptography | 2.15.1 / 51.0.1 | Verificación de sesiones |
| boto3 | 1.45.9 | Almacén de fotos |
| Pillow | 13.0.0 | Copia de fotos sin metadatos |
| structlog | 26.1.0 | Registros |
| uv | 0.14.0 | Paquetes de Python |

### Datos, caché y colas

| Función | Tecnología | Versión |
|---|---|---|
| Base de datos | PostgreSQL con PostGIS | 18 / 3.6 |
| Archivos | Garage, compatible con S3 | v2.6.0 |
| Cola de tareas | Tabla `trabajo` de PostgreSQL | — |
| Caché de aplicación | **No hay.** Las respuestas de los módulos de negocio llevan `Cache-Control: no-store` | — |

### Servicios externos

| Servicio | Para qué | Si falta |
|---|---|---|
| Clerk | Cuentas, ingreso y contraseñas | No se puede ingresar. La API sigue verificando sesiones vigentes con la clave pública local |
| IGN, Argenmap | Mapa de fondo | El mapa queda sin fondo `[PENDIENTE DE DEFINICIÓN / INFERIDO DEL CÓDIGO]` |
| IGN, vuelos, y EOX, Sentinel-2 | Imagen del recorrido 3D | Son la opción sin clave de Esri |
| Esri ArcGIS | Imagen del recorrido 3D, opcional | Se usan IGN y Sentinel-2 |
| AWS Terrain Tiles | Relieve del recorrido 3D | `[PENDIENTE DE DEFINICIÓN / INFERIDO DEL CÓDIGO]` |
| Almacenamiento S3 externo | Respaldos cifrados | `[PENDIENTE DE DEFINICIÓN / INFERIDO DEL CÓDIGO]` Falta el destino real |

### DevOps, observación y calidad

| Función | Tecnología | Versión |
|---|---|---|
| Contenedores | Docker Compose | — |
| Entrada | NGINX sin privilegios | `stable`, fijado por huella |
| Integración continua | GitHub Actions sobre `ubuntu-24.04` | — |
| Recolección | OpenTelemetry Collector | 0.167.0 |
| Trazas | Jaeger | 2.23.0 |
| Registros | Loki | 3.7.11 |
| Métricas | Prometheus | v3.17.0 |
| Alertas | Alertmanager | v0.35.1 |
| Tableros | Grafana | 13.4.1 |
| Respaldos | pgBackRest / rclone | 2.60 / 1.76.1 |
| Pruebas | pytest / Vitest | 9.2.0 / 5.1.2 |
| Tipos y estilo | mypy / Ruff / ESLint | 2.5.0 / 0.17.8 / 10.17.0 |
| Búsqueda de secretos | Gitleaks | v8.30.1 |

El despliegue continuo no existe: GitHub Actions solo controla. La entrega de una versión se corre a mano con [entregar.sh](../../infra/entregar.sh).

## 2.3 Diagramas C4

### Nivel 1: contexto

```mermaid
flowchart TB
    visitante(["👤 Visitante<br/>sin cuenta"])
    equipo(["👤 Equipo de la inmobiliaria<br/>encargado, vendedor, colaborador"])
    admin(["👤 Administrador<br/>de la plataforma"])

    sistema["<b>InmoRural</b><br/>Carga, aprueba, publica<br/>y responde ofertas"]

    clerk["Clerk<br/><i>cuentas y sesiones</i>"]
    mapas["IGN, EOX, Esri y AWS<br/><i>mapas, imágenes y relieve</i>"]
    respaldo["Almacenamiento S3 externo<br/><i>respaldos cifrados</i>"]
    canales["Sitios externos de avisos<br/><i>sin conexión con el sistema</i>"]

    visitante -->|"Busca y abre fichas"| sistema
    equipo -->|"Carga, aprueba, responde y reserva"| sistema
    admin -->|"Aprueba y suspende inmobiliarias"| sistema

    sistema -->|"Crea cuentas y cambia contraseñas"| clerk
    equipo -->|"Ingresa"| clerk
    admin -->|"Ingresa"| clerk
    visitante -->|"El navegador pide los mapas"| mapas
    equipo -->|"El navegador pide los mapas"| mapas
    sistema -.->|"Copia base y fotos: destino pendiente"| respaldo
    equipo -->|"Publica y baja avisos a mano"| canales

    classDef persona fill:#08427b,stroke:#052e56,color:#ffffff
    classDef propio fill:#1168bd,stroke:#0b4884,color:#ffffff
    classDef externo fill:#6b6b6b,stroke:#4a4a4a,color:#ffffff
    class visitante,equipo,admin persona
    class sistema propio
    class clerk,mapas,respaldo,canales externo
```

*Figura 5. Contexto del sistema (C4, nivel 1).*

### Nivel 2: contenedores

```mermaid
flowchart TB
    navegador(["👤 Navegador"])

    subgraph sistema["InmoRural"]
        direction TB
        entrada["<b>Entrada</b><br/>NGINX<br/>TLS, límites y cabeceras"]
        web["<b>Web</b><br/>Next.js 16<br/>sitio público y panel"]
        api["<b>API</b><br/>FastAPI, Python 3.14<br/>permisos y reglas"]
        worker["<b>Trabajador</b><br/>Python 3.14<br/>copia de fotos"]
        base[("<b>Base</b><br/>PostgreSQL 18 y PostGIS<br/>datos y cola")]
        almacen[("<b>Almacén</b><br/>Garage S3<br/>fotos privadas")]
        observacion["<b>Observación</b><br/>Collector, Jaeger, Loki,<br/>Prometheus y Alertmanager"]
        respaldo["<b>Respaldo</b><br/>pgBackRest y rclone"]
    end

    clerk["Clerk"]
    externo["S3 externo"]

    navegador -->|"HTTPS"| entrada
    navegador -->|"Ingreso"| clerk
    entrada -->|"/api/"| api
    entrada -->|"El resto"| web
    web -->|"HTTP interno, con la sesión"| api
    web -->|"Sesión"| clerk
    api -->|"SQL"| base
    api -->|"Guarda originales y lee copias"| almacen
    api -->|"Altas y contraseñas"| clerk
    worker -->|"Toma tareas"| base
    worker -->|"Lee el original y guarda la copia"| almacen
    respaldo -->|"Copia base y cambios"| base
    respaldo -->|"Copia fotos"| almacen
    respaldo -.->|"Cifrado"| externo
    api -.->|"OTLP"| observacion
    web -.->|"OTLP"| observacion
    worker -.->|"OTLP"| observacion

    classDef propio fill:#1168bd,stroke:#0b4884,color:#ffffff
    classDef datos fill:#2e7d32,stroke:#1b5e20,color:#ffffff
    classDef externo fill:#6b6b6b,stroke:#4a4a4a,color:#ffffff
    class entrada,web,api,worker,observacion,respaldo propio
    class base,almacen datos
    class clerk,externo externo
```

*Figura 6. Contenedores (C4, nivel 2).*

## 2.4 Infraestructura y despliegue

Todo corre en **un solo servidor** con Docker Compose. No hay balanceador ni réplicas: NGINX es la única entrada.

```mermaid
flowchart TB
    cliente(["Navegador en el mismo equipo"])

    subgraph servidor["Servidor único con Docker Compose, proyecto inmorural"]
        direction TB

        subgraph red_entrada["Red entrada"]
            nginx["entrada<br/>NGINX<br/>publica 127.0.0.1:8080 y 8443"]
            web["web :3000"]
            api["api :8000<br/>máx. 1 GB"]
        end

        subgraph red_datos["Red datos, interna"]
            base[("base :5432<br/>PostgreSQL y PostGIS")]
            almacen[("almacen :3900<br/>Garage, máx. 256 MB")]
            worker["worker<br/>máx. 1 GB"]
            respaldo["respaldo<br/>máx. 512 MB"]
        end

        subgraph red_almacenes["Red almacenes, interna"]
            collector["collector :4318"]
            jaeger["jaeger"]
            loki["loki :3100"]
            prometheus["prometheus"]
            alertmanager["alertmanager"]
            avisos["avisos<br/>receptor local"]
        end

        subgraph opcional["Perfil visor, opcional"]
            visor["visor<br/>publica 127.0.0.1:16686 y 13000"]
            grafana["grafana"]
        end

        v_datos[["volumen datos"]]
        v_archivos[["volumen archivos"]]
        v_obs[["volúmenes trazas,<br/>registros, métricas y avisos"]]
    end

    s3["S3 externo<br/>pendiente de definir"]

    cliente -->|"8080 redirige a 8443"| nginx
    nginx --> web
    nginx --> api
    web --> api
    api --> base
    api --> almacen
    worker --> base
    worker --> almacen
    respaldo --> base
    respaldo --> almacen
    respaldo -.->|"Red respaldo"| s3
    api -.->|"Red telemetria"| collector
    web -.-> collector
    worker -.-> collector
    respaldo -.-> collector
    collector --> jaeger
    collector --> loki
    prometheus --> collector
    prometheus --> alertmanager
    alertmanager --> avisos
    visor --> jaeger
    visor --> grafana
    grafana --> loki
    grafana --> prometheus
    base --- v_datos
    almacen --- v_archivos
    jaeger --- v_obs
    loki --- v_obs
    prometheus --- v_obs
    alertmanager --- v_obs
```

*Figura 7. Despliegue en contenedores.*

Cada servicio se dibuja en una sola red para que se lea mejor. Algunos usan más de una: la tabla de redes las detalla.

### Puertos

| Puerto | Servicio | Alcance | Variable |
|---|---|---|---|
| 8080 | NGINX, redirige a HTTPS | Solo el propio equipo | `INMORURAL_PUERTO_HTTP` |
| 8443 | NGINX, HTTPS | Solo el propio equipo | `INMORURAL_PUERTO_HTTPS` |
| 16686 | Jaeger, perfil `visor` | Solo el propio equipo | `INMORURAL_PUERTO_JAEGER` |
| 13000 | Grafana, perfil `visor` | Solo el propio equipo | `INMORURAL_PUERTO_GRAFANA` |
| 8000, 3000, 5432, 3900 | API, web, base y almacén | Solo entre contenedores | — |

> En el entorno local, los puertos de Compose se vinculan a 127.0.0.1 y el certificado es local. La entrada de EasyPanel utiliza un proxy separado. La guía del servidor está en infra/easypanel.md.

### Redes

| Red | Sin salida a internet | Quién la usa |
|---|:---:|---|
| `entrada` | No | entrada, web, api |
| `datos` | Sí | base, almacen, api, worker, respaldo y tareas de preparación |
| `telemetria` | Sí | api, web, worker, respaldo, collector |
| `almacenes` | Sí | Servicios de observación, incluidos grafana y visor |
| `respaldo` | No | base, respaldo |
| `salida` | No | claves-clerk |
| `visor` | No | visor |

La web no está en la red `datos`: aunque quisiera, no puede llegar a la base.

### Volúmenes principales

| Volumen | Contenido |
|---|---|
| `datos` | Base de datos |
| `archivos` | Fotos originales y copias |
| `trazas`, `registros`, `metricas`, `avisos` | Observación |
| `claves_*` | Contraseñas y certificados; cada servicio monta solo los suyos |
| `conciliacion` | Marca que cierra lo público después de restaurar |

### Tareas que corren una vez

`preparacion`, `usuarios`, `migraciones`, `administrador` y `almacen-preparacion` preparan claves, usuarios de base, esquema, cuenta de administración y almacén, y terminan. `datos` (perfil `ensayo`) carga datos inventados. `claves-clerk`, `claves-respaldo` y `recuperacion` (perfil `herramientas`) se usan a mano.

### Protección de los contenedores

Sistema de archivos de solo lectura, sin capacidades del sistema (`cap_drop: ALL`), sin elevar privilegios e imágenes externas fijadas por huella.

## 2.5 Seguridad y autenticación

### Ingreso y sesión

```mermaid
sequenceDiagram
    autonumber
    actor P as Persona
    participant W as Web
    participant C as Clerk
    participant A as API
    participant B as Base

    P->>C: Correo y contraseña
    C-->>P: Sesión firmada (JWT RS256)
    P->>W: Abre el panel
    W->>A: Pedido con la sesión
    A->>A: Verifica firma, vencimiento, emisor y origen
    alt Sesión inválida
        A-->>W: 401 sin_identidad
    else Sesión válida
        A->>B: Busca persona, vínculo y contraseña pendiente
        alt Sin vínculo activo
            A-->>W: 404
        else Contraseña pendiente, agencia suspendida o perfil sin permiso
            A-->>W: 403 sin_permiso
        else Permitido
            A->>B: Abre la transacción de esa agencia
            A-->>W: Resultado
        end
    end
```

*Figura 8. Ingreso y sesión.*

| Control | Implementación |
|---|---|
| Tipo de sesión | JWT emitido por Clerk. **No hay OAuth**: el ingreso con Google y otros va apagado por configuración |
| Firma | Solo RS256, con la clave pública guardada en el servidor; no se consulta a Clerk en cada pedido |
| Datos obligatorios | `exp`, `nbf`, `iat`, `iss`, `sub` y `azp`, con 5 segundos de tolerancia |
| Origen | `azp` tiene que estar entre los orígenes permitidos |
| Contraseña definitiva | De 15 a 72 caracteres |
| Contraseña temporal | Unos 115 bits al azar, vale 7 días y se muestra una sola vez. Se guarda su huella SHA-256 |
| Segundo factor | Para encargados y administradores. **Apagado** (`INMORURAL_EXIGIR_SEGUNDO_FACTOR=no`) |

Las reglas del primer ingreso están en [3.2](03-modulos.md#32-sesión-y-primer-ingreso).

### Permisos por perfil (RBAC)

Cada operación declara su identificador y pasa por el mismo control, en este orden:

| Paso | Si no se cumple |
|---|---|
| 1. Sesión válida | 401 |
| 2. La cuenta tiene una persona registrada | 403 |
| 3. Vínculo activo con la inmobiliaria | 404, para no revelar cuáles existen |
| 4. Sin contraseña temporal pendiente | 403 |
| 5. Inmobiliaria activa y perfil admitido | 403 |
| 6. Segundo factor, si se exige | 403 |

La matriz está en [matriz.py](../../apps/api/inmorural_api/auth/matriz.py). Lo que no figura ahí no lo puede pedir ningún perfil.

### Aislamiento en la base

- Seguridad por fila **forzada**: rige también para el dueño de las tablas.
- Cada transacción fija la agencia y la persona antes de consultar.
- Hay un usuario de base por función: migraciones, API, trabajador y plataforma. Ninguno puede saltear la seguridad por fila.
- Lo público y otras consultas entre agencias pasan por funciones acotadas, no por las tablas.

### Cifrado

| Dato | Protección |
|---|---|
| Navegador a servidor | TLS 1.2 y 1.3, con HSTS por un año |
| Contraseñas de personas | Las guarda Clerk; no están en la base |
| Contraseñas de la base | SCRAM |
| Respaldos | Cifrados antes de salir del servidor |
| Tráfico entre contenedores | HTTP sin cifrar, dentro de redes de Docker |
| Datos en disco | `[PENDIENTE DE DEFINICIÓN / INFERIDO DEL CÓDIGO]` No hay cifrado de volúmenes configurado |

```mermaid
flowchart TB
    N["Navegador"] ==>|"TLS 1.2 y 1.3"| X["NGINX"]
    X -.->|"HTTP, red de Docker"| W["Web y API"]
    W -.->|"red de Docker"| B[("Base y almacén")]
    B ==>|"cifrado antes de salir"| R[("Respaldo externo")]
```

*Figura 9. Qué tramos viajan cifrados.*

### CORS y cabeceras

| Control | Valor |
|---|---|
| CORS | Solo los orígenes de `INMORURAL_ORIGENES`, vacío por defecto. Métodos `GET`, `POST` y `PUT` |
| Política de contenido | Con código único por pedido (`nonce`) y `strict-dynamic` |
| Cabeceras | `nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy` y `Permissions-Policy` |
| Nombre de sitio desconocido | 421 |
| Documentación automática de la API | Desactivada |

### Límites de uso

| Dónde | Límite |
|---|---|
| NGINX, por dirección de origen | 100 conexiones; 20 en catálogos y 40 en fotos |
| NGINX, solicitudes de alta | Cinco seguidas y después una por minuto |
| NGINX, tamaño del pedido | 1 MB; 11 MB para fotos |
| API, por tipo de pedido | Turnos con espera: ver [3.1](03-modulos.md#31-reglas-comunes-a-todos-los-módulos) |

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
    x-axis ["Total", "Fotos", "Catálogos"]
    y-axis "Conexiones" 0 --> 100
    bar [100, 40, 20]
```

*Figura 10. Conexiones simultáneas que admite NGINX por dirección de origen.*

### Datos personales en los registros

El recolector acepta solo una lista cerrada de campos técnicos. Nombres, correos, textos y mensajes de error se descartan.

### Riesgos abiertos

| Riesgo | Estado |
|---|---|
| Segundo factor apagado | Se activa antes de cargar datos de personas reales, según [09 Decisiones](../../knowledge-base/09_decisiones_y_supuestos.md) |
| La cuenta de administración nace con un correo de prueba y un código fijo, documentados en [infra/README.md](../../infra/README.md#cuenta-de-administración) | Definir `INMORURAL_ADMIN_CORREO` con un correo real antes de publicar |
| Sin control automático de dependencias vulnerables | `[PENDIENTE DE DEFINICIÓN / INFERIDO DEL CÓDIGO]` |

[Índice](README.md) · Anterior: [1. Visión general](01-vision-general.md) · Siguiente: [3. Módulos](03-modulos.md)
