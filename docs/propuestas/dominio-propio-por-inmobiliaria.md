# Propuesta: dominio propio para cada inmobiliaria

El [sitio de maquetas](https://cortezalberto.github.io/inmorural-maquetas/) permite revisar el diseño. No aloja catálogos reales por inmobiliaria ni prueba la gestión de dominios propios.

| | |
|---|---|
| Estado | **Borrador, para que decida el equipo.** Sin implementar en la base ni en los PR 69, 70 y 71 |
| Revisión documental | 02/01/2027 |
| Código revisado | `develop`, commit `947162c` |
| Se pide | Aprobar o no la idea y responder las [cinco decisiones](#decisiones-que-faltan) |

«Romero» y `romero.example` son un ejemplo.

El antecedente técnico es del 31 de diciembre de 2026. Sigue pendiente la prueba en una réplica con dominios, certificados y aislamiento por inmobiliaria. La revisión del 2 de enero no consultó el servidor. [Propuesta de referencia en Word](Propuesta-dominio-propio-por-inmobiliaria.docx).

## La idea

Romero carga sus propiedades una sola vez, en InmoRural. Quien entra a `romero.example` ve **solo las de Romero**, con su marca. Por detrás es nuestra misma web, con la misma base y los mismos controles.

```mermaid
flowchart LR
    P["Panel de InmoRural<br/>Romero carga una sola vez"] --> B[("Base y fotos")]
    B --> W["La web de InmoRural"]
    W --> S1["Sitio de InmoRural<br/>todas las inmobiliarias"]
    W --> S2["romero.example<br/>solo Romero, con su marca"]
    W --> S3["Dominio de otra inmobiliaria<br/>solo la suya"]
```

**Por qué conviene**

- La inmobiliaria tiene su propio sitio sin volver a cargar datos.
- Se mantiene una sola web: una mejora llega a todas.
- No hay copias. Si se reserva o vende un lote, deja de ofrecerse en los dos sitios a la vez.

## Qué ya existe

| Ya está | Dónde |
|---|---|
| Catálogo de una sola inmobiliaria, con filtros y mapa | `/romero` |
| Ficha, QR y recorrido 3D de cada propiedad | `/romero/<referencia>` |
| API pública que entrega solo lo publicado de esa inmobiliaria | [publico/rutas.py](../../apps/api/inmorural_api/publico/rutas.py), [catalogo/rutas.py](../../apps/api/inmorural_api/catalogo/rutas.py) |
| Servidor en Hostinger, administrado con EasyPanel, y la entrada preparada para funcionar ahí | [infra/easypanel.md](https://github.com/cachi001/inmo-rural/blob/947162c/infra/easypanel.md) |

## Qué hay que cambiar

| Parte | Cómo es hoy | Qué haría falta |
|---|---|---|
| Entrada (NGINX) | Acepta un solo nombre. A cualquier otro le responde 421 | Aceptar también los dominios activos |
| Base | No guarda dominios | Una tabla con el dominio, su inmobiliaria y su estado. Un dominio, una sola inmobiliaria |
| Web | Sabe qué inmobiliaria mostrar por la dirección (`/romero`) | Saberlo también por el dominio |
| Enlaces | Salen de una única dirección, `INMORURAL_SITIO` | Usar el dominio de la inmobiliaria cuando corresponda |
| Fotos | Llevan la dirección completa de nuestro sitio, y la web solo permite fotos del propio dominio: **en `romero.example` el navegador las bloquearía** | Pedirlas al mismo dominio que se está visitando |
| Encabezado y pie | Muestran InmoRural y enlaces a todas las propiedades | Una versión con la marca de la inmobiliaria |
| Marca | No se guardan logo ni colores | Sumarlos a los datos de la inmobiliaria (etapa 2) |
| Contrato | No contempla dominios ni marca | Un PR propio y primero, como pide [CHANGES.md](../../CHANGES.md) |

El ingreso, el panel y la administración **siguen solo en el sitio de InmoRural**. Así no se toca el acceso con Clerk.

## Cómo se conecta un dominio

Todas las inmobiliarias usan el mismo servidor de Hostinger. No hay que contratar otro hosting para cada una.

1. La inmobiliaria compra su dominio donde quiera. No hace falta que sea en Hostinger.
2. En la configuración del dominio (DNS), lo apunta a la dirección IP de nuestro servidor.
3. La administración lo agrega en EasyPanel, en el servicio `entrada`, el único que recibe visitas.
4. InmoRural reconoce el dominio y muestra solo las propiedades de esa inmobiliaria. **Esta es la parte que hay que programar.**

### Qué permite el servidor

Consultado el 2026-12-31 en la documentación de cada proveedor. **Todavía no se probó en nuestro servidor.**

| Pregunta | Respuesta | Fuente |
|---|---|---|
| ¿Un servicio admite varios dominios? | Sí. Uno queda como principal | [EasyPanel: dominios](https://easypanel.io/docs/guides/custom-service-domain) |
| ¿Hay un máximo de dominios? | No se encontró ninguno publicado. El plan gratis limita a 3 proyectos, no los servicios | [EasyPanel: planes](https://easypanel.io/pricing) |
| ¿El certificado se crea solo? | Sí, con Let's Encrypt | [EasyPanel](https://easypanel.io/docs) |
| ¿Se renueva solo? | Sí, 30 días antes de vencer. Lo hace Traefik, el proxy que usa EasyPanel | [Traefik](https://doc.traefik.io/traefik/https/acme/) |

El dominio tiene que apuntar a la IP del servidor, y los puertos 80 y 443 tienen que estar abiertos.

### Prueba previa

Se hace antes de estimar las horas, y no hace falta programar nada:

1. Agregar un segundo dominio de prueba al servicio `entrada`.
2. Comprobar que abre con un certificado válido. Va a responder 421: es lo esperado, porque InmoRural todavía no lo reconoce.
3. Volver a desplegar `entrada` y revisar los dos dominios. Si el segundo responde 502, está la falla descrita en [Riesgos](#riesgos).

## Reglas propuestas

1. En el dominio de una inmobiliaria nunca aparecen propiedades de otra, aunque se escriba la dirección a mano.
2. Un dominio que no está activo no muestra nada.
3. El dominio lo activa la administración de la plataforma, después de comprobar que es de esa inmobiliaria.
4. Si se suspende la inmobiliaria, su dominio deja de mostrar propiedades, igual que hoy su catálogo.
5. Las direcciones actuales (`/romero/...`) siguen funcionando: hay enlaces enviados y QR impresos.
6. Lo privado sigue privado. El dominio cambia dónde se ve, no qué se ve.

## Cómo hacerlo, por etapas

```mermaid
flowchart LR
    E0["0. Condiciones previas"] --> E1["1. Dominio propio<br/>sin marca"]
    E1 --> E2["2. Logo y colores"]
    E1 --> E3["3. Autogestión<br/>solo si hay demanda"]
```

| Etapa | Qué deja | Cómo se comprueba |
|---|---|---|
| **0. Condiciones previas** | Ingreso, fotos y un segundo dominio probados en EasyPanel, y respaldos funcionando | Los pendientes de la guía de EasyPanel, cerrados, y la prueba previa, superada |
| **1. Dominio propio** | `romero.example` muestra solo Romero, con su nombre en texto. La administración carga el dominio a mano | Con dos inmobiliarias de ensayo y dos dominios: ninguna ve lo de la otra, las fotos cargan y un dominio desconocido se rechaza |
| **2. Marca** | Logo y colores | Maquetas aprobadas antes de programar, y textos legibles con cualquier color elegido |
| **3. Autogestión** | El encargado pide su dominio desde el panel | Se define si hay demanda |

La etapa 1 alcanza para mostrárselo a una inmobiliaria y saber si le sirve. **Las horas están sin estimar:** conviene hacerlo después de responder las decisiones.

## Riesgos

| Riesgo | Cómo se reduce |
|---|---|
| Mostrar propiedades de otra inmobiliaria | Regla 1, con pruebas automáticas de cruce antes de unir |
| Alguien registra un dominio ajeno | Regla 3 |
| La inmobiliaria no renueva su dominio y sus QR impresos dejan de abrir | Que el QR use siempre la dirección de InmoRural (decisión 3) |
| Cada dominio suma tareas a mano: DNS, certificado y alta | Empezar con pocos y medir cuánto lleva |
| Al actualizar la aplicación, los dominios que no son el primero dan error 502. [Un usuario lo reportó](https://my.easypanel.io/feedback/post/dom-nio-customizado-retorna-502-bad-gateway-mas-o-mesmo-servi-o-funciona-normal-na-url-autom-tica-do) en agosto de 2026. Figura cerrado, y un comentario indica que se probó en la 2.38.0 | Usamos la 2.42.0, que es posterior. Igual hay que hacer la prueba previa |
| Se cae el servidor y se caen todos los sitios juntos | Ya pasa hoy con los catálogos. Con dominios propios se nota más: por eso los respaldos y las alertas van antes |

## Decisiones que faltan

| N.º | Pregunta | Recomendación |
|---|---|---|
| 1 | ¿Entra en el alcance? El piloto aprobado no lo incluye | Sí, después de la etapa 0 |
| 2 | ¿Quién compra y renueva el dominio? | La inmobiliaria, a su nombre |
| 3 | ¿Qué dirección llevan los enlaces y los QR? | El enlace de WhatsApp, el dominio propio. El QR, la de InmoRural: lo impreso no se puede corregir |
| 4 | ¿El sitio propio menciona a InmoRural? | Sí, una línea chica en el pie |
| 5 | ¿Es para todas o es un servicio aparte? | Sin recomendación: es una decisión comercial |

## Qué queda afuera

- Una web hecha aparte que consulte la API. Es posible más adelante y usa los mismos datos, pero cada una se mantiene por separado y puede mostrar algo ya vendido si guarda copias.
- Correo con el dominio de la inmobiliaria.
- Aparecer en buscadores: hoy las páginas públicas piden no ser indexadas. Cambiarlo es otra decisión.
- Diseños distintos para cada inmobiliaria, más allá de logo y colores.

## Sin confirmar

- Que los varios dominios y la renovación funcionen en nuestro servidor como dice la documentación. Lo primero se ve con la prueba previa; la renovación, recién cuando venza el primer plazo.
- Cuánta memoria y disco tiene el plan de Hostinger. Más sitios traen más visitas, y las fotos ocupan ese mismo disco.
- Si el plan de Hostinger incluye copias del servidor. Ayudarían, pero no reemplazan los respaldos de la base y las fotos guardados en otro lugar.

## Si se aprueba

1. Registrar las decisiones en [09 Decisiones y supuestos](../../knowledge-base/09_decisiones_y_supuestos.md) y sumar la ficha a `CHANGES.md`, con responsable.
2. Abrir el change de la etapa 1 con OpenSpec. Toca la base, la entrada y la separación entre inmobiliarias: **requiere aprobación antes de programar**.
3. Hacer las maquetas del encabezado y el pie, que el [sistema de diseño](../../design-system/README.md) pide para todo cambio visual.
