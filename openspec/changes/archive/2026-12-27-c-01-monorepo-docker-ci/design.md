# Design

## Context

No hay código previo: M5 decidió construir de nuevo. El stack y las versiones están aprobados en `AGENTS.md`, pero nunca se probaron juntos. El contrato vigente (`Definitiva/anexos/openapi.json`, OpenAPI 3.1, 49 operaciones) no declara sondas de estado. Los motivos están en [proposal.md](proposal.md).

## Goals / Non-Goals

**Goals:**

- Que una ficha nueva agregue carpetas y no edite archivos comunes.
- Que lo que se prueba en la integración sea lo mismo que se levanta en cada equipo.

**Non-Goals:**

- Definir el despliegue en un VPS: falta elegir proveedor.
- Crear tablas o implementar operaciones del contrato.

## Recorrido

```mermaid
flowchart LR
  B["Navegador"] -->|"HTTPS"| N["NGINX"]
  subgraph entrada["red entrada"]
    N --> W["web"]
    N -->|"/api/v1"| A["api"]
    W --> A
  end
  subgraph datos["red datos, interna"]
    A --> D[("PostgreSQL + PostGIS")]
    T["worker"] --> D
  end
```

La API está en las dos redes. La web solo en `entrada`, así que no llega a la base.

## Decisions

### 1. Estructura de carpetas

```text
apps/web/<modulo>/              pantallas y menú de cada módulo
apps/web/app/                   rutas de Next.js
apps/api/inmorural_api/<modulo>/    un paquete por módulo
apps/worker/inmorural_worker/       trabajador
packages/cliente/               cliente generado
packages/comun/                 secretos y conexión a la base, para API y trabajador
infra/                          compose, NGINX, imágenes y scripts
```

Las fichas nombran su zona como `apps/api/ofertas/`; en disco es `apps/api/inmorural_api/ofertas/`. El nivel extra evita paquetes Python con nombres genéricos como `db` o `auth`, que chocan con otras bibliotecas. La zona de cada ficha se lee con esa equivalencia.

### 2. Dependencias: uv para Python y pnpm para la web

Los dos manejan varios paquetes con un único archivo de bloqueo. Se consideraron pip-tools y npm: el primero no resuelve el monorepo y el segundo es más laxo con dependencias no declaradas. Se ejecutan dentro de Docker, así que no hace falta instalar uv, Python 3.14 ni Node 26 en cada equipo.

### 3. Sondas fuera del contrato

`/salud/vivo` y `/salud/listo` quedan fuera de `/api/v1`. Son operativas, no de negocio, y así el contrato aprobado no cambia. La página inicial lee `/salud/listo` desde el servidor de Next.js. El error conocido de B11 se prueba con una ruta inexistente de `/api/v1`.

### 4. El contrato manda

La API no genera el contrato: se compara con él. Una prueba recorre las operaciones publicadas y exige misma ruta, método e identificador. La fuente única sigue siendo `Definitiva/anexos/openapi.json`, sin copias.

B11 pide probar Z01–Z09. En C-01 se valida su forma dentro de los 176 casos; el resultado de la regla RN08 se prueba en C-07.

### 5. Cliente con openapi-typescript y openapi-fetch

Genera tipos y agrega muy poco código. `openapi-typescript` 7.13 declara compatibilidad con TypeScript 5 y el proyecto usa 6.0.3: el generador se aísla en `packages/cliente` con su propio TypeScript 5, y los tipos generados se verifican con 6.0.3. Si no pasan, se evalúa otro generador.

### 6. Descubrimiento de módulos

- **API:** al arrancar recorre `inmorural_api/*/rutas.py` en orden alfabético e incorpora su `router`. Ante un error de carga o una operación repetida, no arranca.
- **Web:** las rutas ya son por carpeta en Next.js. Para el menú, un script previo a la compilación reúne los `menu.ts` de cada módulo en un índice que no se versiona.

### 7. Nombre local y puertos

La dirección es `https://inmorural.localhost:8443`, con 8080 para HTTP. Los puertos se pueden cambiar. No se usa `localhost` a secas porque HSTS rige para el nombre completo, sin distinguir puertos: obligaría a usar HTTPS en los demás proyectos locales de cada persona. El proyecto de Compose se llama `inmorural`, no `infra`, para no mezclarse con otros.

### 8. Certificado, cabeceras y orígenes

La preparación genera un certificado local autofirmado. El navegador, y algunos antivirus, lo advierten la primera vez; instalar una autoridad en cada equipo queda a criterio de cada persona. NGINX agrega HSTS y las cabeceras fijas. Next.js emite la CSP con un valor único por pedido, porque sus scripts en línea lo necesitan. La API no habilita ningún origen por defecto: web y API comparten dirección. No usa cookies, así que CSRF se revisa en C-04.

### 9. Secretos como archivos en volúmenes

Un servicio de preparación crea la clave de la base y el certificado en volúmenes de Docker, que se montan solo en los servicios que los usan. La propuesta los ponía en `infra/secretos/`, ignorada por Git; se cambió porque así alcanza un solo comando para arrancar, las claves nunca pasan por la carpeta del proyecto y se borran junto con los datos. Se prefirieron archivos a variables de entorno porque estas aparecen al inspeccionar un contenedor. Gitleaks escanea cada cambio.

### 10. Versiones y reversión

Las imágenes se etiquetan con el SHA del commit y las bases se fijan por resumen. Volver atrás es levantar la etiqueta anterior. El ensayo usa un proyecto de Compose temporal que se borra al terminar, sin tocar los datos de desarrollo.

## UI Mockups

- Design system revision: 3
- Decision: yes (2026-12-26)
- Mockups: [mockups/](mockups/README.md)
- Approval: approved (2026-12-26, by user)
- Preview: rendered (2026-12-26, `mockups/previews/`)
- Visual verify: passed (2026-12-26, `mockups/verify/`, 0 píxeles de diferencia en las seis capturas)

Alcance: página inicial en estado disponible, no disponible y reintentando. Las capturas son criterio de aceptación de las tareas 4.3 y 7.3.

## Risks / Trade-offs

- [Python 3.14, Node 26 y las bibliotecas nunca se probaron juntas] → Es la primera tarea. Si algo no es compatible, se frena y se consulta antes de cambiar una versión.
- [PostgreSQL 18 cambió la ubicación de sus datos] → Montar el volumen en `/var/lib/postgresql` y probar la persistencia.
- [La CSP con valor por pedido impide páginas estáticas] → Aceptable ahora; se mide en C-18.
- [El arranque limpio alarga la integración] → Trabajos en paralelo y caché de capas.
- [Un módulo defectuoso impide arrancar la API] → Es intencional: se detecta en la integración y no en uso.
- [D02 sin validar] → Se trabaja con datos sintéticos y la ficha queda abierta.

## Migration Plan

No hay instalación previa. Para revertir la ficha alcanza con revertir su pull request.
