# 5. Modelo de Datos y Persistencia

[Índice](README.md) · Anterior: [4. Procesos de negocio](04-procesos.md) · Siguiente: [6. Historias de usuario](06-historias-de-usuario.md)

Base PostgreSQL 18 con PostGIS 3.6. Todo lo de esta sección se leyó de una base real, creada desde cero con las 23 migraciones del repositorio. No se copió de un documento de diseño.

| Dato | Valor |
|---|---|
| Migración vigente | `0023` |
| Tablas | 25, todas con seguridad por fila activada y forzada |
| Columnas | 266 |
| Claves foráneas | 72, todas `ON DELETE RESTRICT` y `ON UPDATE RESTRICT` |
| Índices | 76, incluidos los de claves y unicidad |

**Tres decisiones que explican el resto**

1. **La inmobiliaria va en la clave.** Casi todas las tablas usan la clave primaria compuesta `(agencia_id, id)`, y las claves foráneas la incluyen. Así la base impide enlazar datos de dos inmobiliarias, aunque el código se equivoque.
2. **No se borra en cadena.** Un registro con historia no se puede eliminar.
3. **Lo que se decidió no se reescribe.** Decisiones, importes, constancias y actividad solo se agregan.

La única tabla técnica fuera de este listado es `alembic_version`, que guarda el número de migración.

---

## Qué esquema revisar

La referencia integrada y el PR 70 llegan a la migración 0023. Solo la implementación del PR 69 incorpora 0024 y 0025. El diccionario siguiente describe la base integrada. Las ampliaciones de la candidata se identifican por separado.

0024 agrega a revision la versión y la fecha del pedido de difusión. Se registran juntas y no acreditan consentimiento. 0025 agrega a archivo el nombre original y la membresía que subió la imagen. Las fotos anteriores pueden carecer de ambos datos. El nombre es privado y no se deduce del último cambio de permiso.

La revisión del catálogo conserva las 23 migraciones de la base. Antes de operar con la versión combinada, cotejá el esquema con el commit de la aplicación. [Consultar versiones](../actualizacion/versiones.md).

[Comparar versiones y fuentes](../actualizacion/versiones.md) · [Guía de carga](../actualizacion/carga.md)

## 5.1 Diagrama entidad-relación

**Cómo leerlo.** `||` es exactamente uno, `|o` es cero o uno y `o{` es cero o muchos. El texto de cada línea es la columna que hace el enlace. Donde el vínculo es con `membresia`, la columna indica quién hizo la acción.

### Vista completa: las 25 tablas y sus 72 relaciones

Solo se muestran las columnas que forman claves.

```mermaid
erDiagram
    agencia ||--o{ acceso_temporal : "agencia_id"
    persona ||--o{ acceso_temporal : "emitida_por"
    persona ||--o| acceso_temporal : "persona_id"
    membresia |o--o{ actividad : "actor_id"
    comando ||--o{ actividad : "comando_id"
    agencia ||--o{ actividad : "agencia_id"
    persona ||--o| administrador : "persona_id"
    membresia ||--o{ archivo : "actor_id"
    agencia ||--o{ archivo : "agencia_id"
    revision ||--o{ archivo : "revision_origen_id"
    agencia ||--o{ autorizacion : "agencia_id"
    membresia ||--o{ autorizacion : "responsable_id"
    revision ||--o| autorizacion : "revision_id"
    membresia ||--o{ baja_canal : "actor_id"
    canal ||--o{ baja_canal : "canal_id"
    agencia ||--o{ baja_canal : "agencia_id"
    oferta ||--o{ baja_canal : "oferta_id"
    agencia ||--o{ canal : "agencia_id"
    membresia ||--o{ canal : "suplente_id"
    membresia ||--o{ canal : "titular_id"
    membresia ||--o{ cierre : "actor_id"
    agencia ||--o{ cierre : "agencia_id"
    oferta ||--o| cierre : "oferta_id"
    reserva |o--o| cierre : "oferta_id, reserva_id"
    agencia ||--o{ comando : "agencia_id"
    persona ||--o{ comando : "persona_id"
    archivo ||--o{ foto_revision : "archivo_id"
    agencia ||--o{ foto_revision : "agencia_id"
    revision ||--o{ foto_revision : "revision_id"
    membresia ||--o{ importe_cierre : "actor_id"
    cierre ||--o{ importe_cierre : "cierre_id"
    agencia ||--o{ importe_cierre : "agencia_id"
    inmueble |o--o{ inmueble : "conjunto_id"
    agencia ||--o{ inmueble : "agencia_id"
    persona |o--o{ invitacion : "aceptada_por"
    agencia ||--o{ invitacion : "agencia_id"
    persona ||--o{ invitacion : "emitida_por"
    agencia ||--o{ membresia : "agencia_id"
    invitacion |o--o| membresia : "invitacion_id"
    persona ||--o{ membresia : "cambio_por"
    persona ||--o{ membresia : "persona_id"
    agencia ||--o{ oferta : "agencia_id"
    revision |o--o| oferta : "revision_publica_id"
    inmueble ||--o{ oferta : "inmueble_id"
    oferta |o--o{ oferta : "origen_id"
    agencia ||--o{ permiso_precision : "agencia_id"
    membresia ||--o{ permiso_precision : "responsable_id"
    revision ||--o| permiso_precision : "revision_id"
    membresia |o--o{ permiso_precision : "revocada_por"
    membresia ||--o{ preparacion : "actor_id"
    agencia ||--o{ preparacion : "agencia_id"
    oferta ||--o{ preparacion : "oferta_id"
    revision ||--o{ preparacion : "oferta_id, revision_id"
    membresia ||--o{ publicacion : "actor_id"
    agencia ||--o{ publicacion : "agencia_id"
    revision ||--o{ publicacion : "oferta_id, revision_id"
    membresia |o--o{ reserva : "final_por"
    agencia ||--o{ reserva : "agencia_id"
    oferta ||--o{ reserva : "oferta_id"
    membresia ||--o{ reserva : "responsable_id"
    membresia ||--o{ revision : "autor_id"
    agencia ||--o{ revision : "agencia_id"
    oferta ||--o{ revision : "oferta_id"
    agencia |o--o| solicitud_alta : "agencia_id"
    persona |o--o{ solicitud_alta : "encargado_id"
    persona |o--o{ solicitud_alta : "resuelta_por"
    comando ||--o{ trabajo : "comando_id"
    agencia ||--o{ trabajo : "agencia_id"
    membresia |o--o{ ubicacion : "entrada_confirmada_por"
    agencia ||--o{ ubicacion : "agencia_id"
    revision ||--o| ubicacion : "revision_id"
    membresia |o--o{ ubicacion : "validado_por"
    acceso_temporal {
        uuid persona_id PK, FK
        uuid agencia_id FK
        uuid emitida_por FK
    }
    actividad {
        uuid agencia_id PK, FK
        uuid id PK
        uuid comando_id FK
        uuid actor_id FK
    }
    administrador {
        uuid persona_id PK, FK
    }
    agencia {
        uuid id PK
    }
    archivo {
        uuid agencia_id PK, FK
        uuid id PK
        uuid revision_origen_id FK
        uuid actor_id FK
    }
    autorizacion {
        uuid agencia_id PK, FK
        uuid id PK
        uuid revision_id FK
        uuid responsable_id FK
    }
    baja_canal {
        uuid agencia_id PK, FK
        uuid id PK
        uuid oferta_id FK
        uuid canal_id FK
        uuid actor_id FK
    }
    canal {
        uuid agencia_id PK, FK
        uuid id PK
        uuid titular_id FK
        uuid suplente_id FK
    }
    cierre {
        uuid agencia_id PK, FK
        uuid id PK
        uuid oferta_id FK
        uuid reserva_id FK
        uuid actor_id FK
    }
    comando {
        uuid agencia_id PK, FK
        uuid id PK
        uuid persona_id FK
    }
    foto_revision {
        uuid agencia_id PK, FK
        uuid id PK
        uuid revision_id FK
        uuid archivo_id FK
    }
    importe_cierre {
        uuid agencia_id PK, FK
        uuid id PK
        uuid cierre_id FK
        uuid actor_id FK
    }
    inmueble {
        uuid agencia_id PK, FK
        uuid id PK
        uuid conjunto_id FK
    }
    invitacion {
        uuid agencia_id PK, FK
        uuid id PK
        uuid aceptada_por FK
        uuid emitida_por FK
    }
    membresia {
        uuid agencia_id PK, FK
        uuid id PK
        uuid persona_id FK
        uuid invitacion_id FK
        uuid cambio_por FK
    }
    oferta {
        uuid agencia_id PK, FK
        uuid id PK, FK
        uuid inmueble_id FK
        uuid revision_publica_id FK
        uuid origen_id FK
    }
    permiso_precision {
        uuid agencia_id PK, FK
        uuid revision_id PK, FK
        uuid responsable_id FK
        uuid revocada_por FK
    }
    persona {
        uuid id PK
    }
    preparacion {
        uuid agencia_id PK, FK
        uuid id PK
        uuid oferta_id FK
        uuid revision_id FK
        uuid actor_id FK
    }
    publicacion {
        uuid agencia_id PK, FK
        uuid id PK
        uuid oferta_id FK
        uuid revision_id FK
        uuid actor_id FK
    }
    reserva {
        uuid agencia_id PK, FK
        uuid id PK
        uuid oferta_id FK
        uuid responsable_id FK
        uuid final_por FK
    }
    revision {
        uuid agencia_id PK, FK
        uuid id PK
        uuid oferta_id FK
        uuid autor_id FK
    }
    solicitud_alta {
        uuid id PK
        uuid resuelta_por FK
        uuid agencia_id FK, UK
        uuid encargado_id FK
    }
    trabajo {
        uuid agencia_id PK, FK
        uuid id PK
        uuid comando_id FK
    }
    ubicacion {
        uuid agencia_id PK, FK
        uuid id PK
        uuid revision_id FK
        uuid entrada_confirmada_por FK
        uuid validado_por FK
    }
```

*Figura 28. Las 25 tablas y sus 72 relaciones.*

### Vistas por tema, con todas las columnas

Cada vista muestra solo las relaciones entre sus propias tablas. `oferta` aparece en dos.

#### Personas, inmobiliarias y accesos

```mermaid
erDiagram
    persona ||--o| administrador : "persona_id"
    agencia ||--o{ membresia : "agencia_id"
    invitacion |o--o| membresia : "invitacion_id"
    persona ||--o{ membresia : "cambio_por"
    persona ||--o{ membresia : "persona_id"
    agencia ||--o{ acceso_temporal : "agencia_id"
    persona ||--o{ acceso_temporal : "emitida_por"
    persona ||--o| acceso_temporal : "persona_id"
    agencia |o--o| solicitud_alta : "agencia_id"
    persona |o--o{ solicitud_alta : "encargado_id"
    persona |o--o{ solicitud_alta : "resuelta_por"
    persona |o--o{ invitacion : "aceptada_por"
    agencia ||--o{ invitacion : "agencia_id"
    persona ||--o{ invitacion : "emitida_por"
    agencia {
        uuid id PK
        bigint version
        text slug UK
        text nombre
        text contacto
        text estado
        text motivo_estado
        text zona_horaria
        timestamptz creado_en
        text provincia_id
        text localidad_id
        text whatsapp
        text correo
        text matricula
        text direccion
    }
    persona {
        uuid id PK
        text emisor
        text sujeto
        text nombre
        uuid legado_id UK
        timestamptz creado_en
    }
    administrador {
        uuid persona_id PK, FK
        timestamptz creado_en
    }
    membresia {
        uuid agencia_id PK, FK
        uuid id PK
        bigint version
        uuid persona_id FK
        text perfil
        text estado
        uuid invitacion_id FK
        timestamptz cambio_en
        uuid cambio_por FK
        text motivo
        timestamptz creado_en
    }
    acceso_temporal {
        uuid persona_id PK, FK
        uuid agencia_id FK
        uuid emitida_por FK
        timestamptz vence_en
        text huella
        timestamptz creado_en
    }
    solicitud_alta {
        uuid id PK
        bigint version
        text estado
        text nombre
        text slug
        text provincia_id
        text localidad_id
        text whatsapp
        text correo
        text matricula
        text encargado_nombre
        text encargado_correo
        timestamptz creado_en
        timestamptz resuelta_en
        uuid resuelta_por FK
        text motivo
        uuid agencia_id FK, UK
        uuid encargado_id FK
    }
    invitacion {
        uuid agencia_id PK, FK
        uuid id PK
        bigint version
        text destino
        text referencia_prueba
        text perfil
        timestamptz vence_en
        text estado
        text motivo_cancelacion
        uuid aceptada_por FK
        uuid emitida_por FK
        timestamptz creado_en
    }
```

*Figura 29. Personas, inmobiliarias y accesos.*

#### Oferta, contenido y publicación

```mermaid
erDiagram
    inmueble |o--o{ inmueble : "conjunto_id"
    revision |o--o| oferta : "revision_publica_id"
    inmueble ||--o{ oferta : "inmueble_id"
    oferta |o--o{ oferta : "origen_id"
    oferta ||--o{ revision : "oferta_id"
    revision ||--o| autorizacion : "revision_id"
    revision ||--o{ publicacion : "oferta_id, revision_id"
    revision ||--o| ubicacion : "revision_id"
    revision ||--o| permiso_precision : "revision_id"
    revision ||--o{ archivo : "revision_origen_id"
    archivo ||--o{ foto_revision : "archivo_id"
    revision ||--o{ foto_revision : "revision_id"
    inmueble {
        uuid agencia_id PK, FK
        uuid id PK
        text tipo
        text codigo
        uuid conjunto_id FK
        text numero_lote
        text fuente
        timestamptz creado_en
    }
    oferta {
        uuid agencia_id PK, FK
        uuid id PK, FK
        bigint version
        uuid inmueble_id FK
        text referencia
        text operacion
        text visibilidad
        text disponibilidad
        uuid revision_publica_id FK
        bigint version_comercial
        uuid origen_id FK
        timestamptz creado_en
        timestamptz no_se_ofrece_desde
    }
    revision {
        uuid agencia_id PK, FK
        uuid id PK
        uuid oferta_id FK
        integer numero
        text estado
        uuid autor_id FK
        text titulo
        text zona
        text descripcion
        text precio_tipo
        numeric importe
        text moneda
        text base
        numeric ofrecida_m2
        numeric terreno_m2
        numeric cubierta_m2
        text financiacion
        jsonb destacados
        jsonb pendientes
        text motivo
        timestamptz creado_en
        text uso_actual
        text acceso
        text agua
        text mejoras
    }
    autorizacion {
        uuid agencia_id PK, FK
        uuid id PK
        uuid revision_id FK
        text decision
        text evidencia
        timestamptz confirmada_en
        uuid responsable_id FK
        timestamptz creado_en
    }
    publicacion {
        uuid agencia_id PK, FK
        uuid id PK
        uuid oferta_id FK
        uuid revision_id FK
        text accion
        uuid actor_id FK
        text motivo
        bigint version_resultado
        timestamptz creado_en
    }
    ubicacion {
        uuid agencia_id PK, FK
        uuid id PK
        uuid revision_id FK
        text precision
        geometry punto_privado
        geometry punto_publico
        geometry entrada
        uuid entrada_confirmada_por FK
        timestamptz entrada_confirmada_en
        boolean permitir_llegada
        geometry contorno
        text fuente
        uuid validado_por FK
        numeric area_calculada_m2
        boolean fraccion_confirmada
        timestamptz creado_en
    }
    permiso_precision {
        uuid agencia_id PK, FK
        uuid revision_id PK, FK
        geometry entrada
        text evidencia
        uuid responsable_id FK
        timestamptz registrada_en
        timestamptz desde
        timestamptz hasta
        timestamptz revocada_en
        uuid revocada_por FK
        text motivo_revocacion
    }
    archivo {
        uuid agencia_id PK, FK
        uuid id PK
        uuid revision_origen_id FK
        bigint version
        text clave
        text tipo
        bigint bytes
        text estado
        text copia
        text derecho
        uuid actor_id FK
        timestamptz creado_en
    }
    foto_revision {
        uuid agencia_id PK, FK
        uuid id PK
        uuid revision_id FK
        uuid archivo_id FK
        integer posicion
        timestamptz creado_en
    }
```

*Figura 30. Oferta, contenido y publicación.*

#### Operaciones comerciales, respuestas y canales

```mermaid
erDiagram
    oferta |o--o{ oferta : "origen_id"
    oferta ||--o{ reserva : "oferta_id"
    oferta ||--o| cierre : "oferta_id"
    reserva |o--o| cierre : "oferta_id, reserva_id"
    cierre ||--o{ importe_cierre : "cierre_id"
    oferta ||--o{ preparacion : "oferta_id"
    canal ||--o{ baja_canal : "canal_id"
    oferta ||--o{ baja_canal : "oferta_id"
    oferta {
        uuid agencia_id PK, FK
        uuid id PK, FK
        bigint version
        uuid inmueble_id FK
        text referencia
        text operacion
        text visibilidad
        text disponibilidad
        uuid revision_publica_id FK
        bigint version_comercial
        uuid origen_id FK
        timestamptz creado_en
        timestamptz no_se_ofrece_desde
    }
    reserva {
        uuid agencia_id PK, FK
        uuid id PK
        uuid oferta_id FK
        uuid responsable_id FK
        text estado
        timestamptz final_en
        uuid final_por FK
        text motivo
        timestamptz creado_en
    }
    cierre {
        uuid agencia_id PK, FK
        uuid id PK
        bigint version
        uuid oferta_id FK
        uuid reserva_id FK
        text tipo
        timestamptz fecha
        uuid actor_id FK
        timestamptz creado_en
    }
    importe_cierre {
        uuid agencia_id PK, FK
        uuid id PK
        uuid cierre_id FK
        integer numero
        numeric importe
        text moneda
        uuid actor_id FK
        text motivo
        timestamptz creado_en
    }
    preparacion {
        uuid agencia_id PK, FK
        uuid id PK
        bigint version
        uuid oferta_id FK
        uuid revision_id FK
        bigint version_oferta
        uuid actor_id FK
        timestamptz vence_en
        text estado
        timestamptz creado_en
    }
    canal {
        uuid agencia_id PK, FK
        uuid id PK
        bigint version
        integer numero
        text nombre
        uuid titular_id FK
        uuid suplente_id FK
        integer plazo_horas
        timestamptz creado_en
    }
    baja_canal {
        uuid agencia_id PK, FK
        uuid id PK
        uuid oferta_id FK
        uuid canal_id FK
        text canal
        timestamptz desde
        text resultado
        text constancia
        uuid actor_id FK
        timestamptz creado_en
    }
```

*Figura 31. Operaciones comerciales, respuestas y canales.*

#### Control de operaciones y tareas

```mermaid
erDiagram
    comando ||--o{ actividad : "comando_id"
    comando ||--o{ trabajo : "comando_id"
    comando {
        uuid agencia_id PK, FK
        uuid id PK
        jsonb politicas
        uuid persona_id FK
        uuid clave
        text operacion
        text firma
        text estado
        uuid recurso_id
        integer codigo
        bigint version_resultado
        timestamptz creado_en
    }
    actividad {
        uuid agencia_id PK, FK
        uuid id PK
        uuid comando_id FK
        integer secuencia
        text tipo
        text recurso
        uuid recurso_id
        uuid actor_id FK
        timestamptz ocurrido_en
        timestamptz creado_en
    }
    trabajo {
        uuid agencia_id PK, FK
        uuid id PK
        uuid comando_id FK
        text tipo
        uuid recurso_id
        text estado
        integer intentos
        timestamptz disponible_en
        timestamptz creado_en
        integer tope
    }
```

*Figura 32. Control de operaciones y tareas.*

---

## 5.2 Diccionario de datos

```mermaid
---
config:
  xyChart:
    width: 900
    height: 820
    showDataLabel: true
  themeVariables:
    xyChart:
      plotColorPalette: "#7db1ee"
---
xychart-beta horizontal
    x-axis ["revision", "solicitud_alta", "ubicacion", "agencia", "oferta", "invitacion", "archivo", "comando", "membresia", "permiso_precision", "preparacion", "baja_canal", "actividad", "trabajo", "publicacion", "reserva", "cierre", "importe_cierre", "canal", "inmueble", "autorizacion", "persona", "acceso_temporal", "foto_revision", "administrador"]
    y-axis "Columnas" 0 --> 25
    bar [25, 18, 16, 15, 13, 12, 12, 12, 11, 11, 10, 10, 10, 10, 9, 9, 9, 9, 9, 8, 8, 6, 6, 6, 2]
```

*Figura 33. Cantidad de columnas por tabla.*

- **Nulo:** si admite quedar vacío. Un campo de una revisión puede estar vacío en borrador y ser obligatorio para publicar ([RN-54](03-modulos.md#36-revisión-y-aprobación)).
- **Límites:** lo que controla la propia base.
- **PK** es clave primaria, **FK** es clave foránea y **U** es valor único por sí solo.
- Las fechas se guardan con zona horaria y los puntos, en coordenadas WGS 84 (EPSG:4326).

### Personas, inmobiliarias y accesos

#### `agencia`

La inmobiliaria: identidad, contacto y estado. Suspenderla corta su panel y lo público.

Clave primaria: `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `id` | uuid | No | PK | — | Identificador. |
| `version` | bigint | No | — | Desde 1 | Contador para detectar cambios simultáneos. Empieza en 1. Valor inicial: `1`. |
| `slug` | text | No | U | Hasta 40 caracteres | Dirección web. Única. |
| `nombre` | text | No | — | 1 a 80 caracteres | Nombre visible. |
| `contacto` | text | No | — | 1 a 150 caracteres | Reemplazado por `whatsapp` y `correo`. Se conserva para poder volver a la versión anterior. |
| `estado` | text | No | — | `activa`, `suspendida` | activa o suspendida. |
| `motivo_estado` | text | Sí | — | — | Justificación interna del último cambio. |
| `zona_horaria` | text | No | — | 1 a 80 caracteres | Zona horaria IANA. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |
| `provincia_id` | text | Sí | — | 2 dígitos | Provincia según Georef. Vacío en inmobiliarias anteriores a la migración 0007. |
| `localidad_id` | text | Sí | — | 8 a 11 dígitos | Localidad de Georef, de la misma provincia. |
| `whatsapp` | text | Sí | — | 6 a 30 caracteres | WhatsApp para consultas. |
| `correo` | text | Sí | — | Hasta 254 caracteres | Correo para consultas. |
| `matricula` | text | Sí | — | 1 a 40 caracteres | Matrícula del corredor. Opcional. |
| `direccion` | text | Sí | — | 1 a 150 caracteres | Dirección de la oficina. Opcional. |

#### `persona`

Una identidad de Clerk. No pertenece a ninguna inmobiliaria.

Clave primaria: `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `id` | uuid | No | PK | — | Identificador. |
| `emisor` | text | No | — | — | Emisor verificado de Clerk. |
| `sujeto` | text | No | — | — | Identificador textual de Clerk. |
| `nombre` | text | No | — | — | Nombre visible en el equipo. |
| `legado_id` | uuid | Sí | U | — | Prevista para migrar datos de otro sistema. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

#### `administrador`

Personas que administran la plataforma.

Clave primaria: `persona_id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `persona_id` | uuid | No | PK, FK → `persona` | — | Persona que administra. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

#### `membresia`

El vínculo de una persona con una inmobiliaria: perfil y estado. Es la base de todos los permisos.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `version` | bigint | No | — | Desde 1 | Contador para detectar cambios simultáneos. Empieza en 1. Valor inicial: `1`. |
| `persona_id` | uuid | No | FK → `persona` | — | La persona. |
| `perfil` | text | No | — | `encargado`, `vendedor`, `colaborador` | Rol en esa inmobiliaria. |
| `estado` | text | No | — | `pendiente`, `activa`, `suspendida`, `revocada` | Vigencia del vínculo. |
| `invitacion_id` | uuid | Sí | FK → `invitacion` | — | Sin uso, por la misma razón que `invitacion`. |
| `cambio_en` | timestamptz | No | — | — | Cuándo fue el último cambio. Valor inicial: `now()`. |
| `cambio_por` | uuid | No | FK → `persona` | — | Quién hizo el último cambio. |
| `motivo` | text | Sí | — | — | Por qué se cambió. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

- Un solo vínculo vigente (distinto de `revocada`) por persona e inmobiliaria.

#### `acceso_temporal`

Contraseña temporal pendiente de cambio. Guarda una huella, nunca la contraseña. Se borra al cambiarla.

Clave primaria: `persona_id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `persona_id` | uuid | No | PK, FK → `persona` | — | Quien todavía no cambió su contraseña. |
| `agencia_id` | uuid | No | FK → `agencia` | — | Inmobiliaria que la emitió. |
| `emitida_por` | uuid | No | FK → `persona` | — | Quien dio el alta o el reemplazo. |
| `vence_en` | timestamptz | No | — | — | Siete días después de emitida. |
| `huella` | text | No | — | — | SHA-256 de la temporal, para reconocerla sin guardarla. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

- Hay una sola contraseña pendiente por persona, sin importar la inmobiliaria.

#### `solicitud_alta`

Pedido para sumar una inmobiliaria, con su resolución.

Clave primaria: `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `id` | uuid | No | PK | — | Identificador. |
| `version` | bigint | No | — | Desde 1 | Contador para detectar cambios simultáneos. Empieza en 1. Valor inicial: `1`. |
| `estado` | text | No | — | `pendiente`, `aprobada`, `rechazada` | Situación. Valor inicial: `pendiente`. |
| `nombre` | text | No | — | 1 a 80 caracteres | Nombre de la inmobiliaria. |
| `slug` | text | No | — | Hasta 40 caracteres | Dirección web propuesta. No se reserva. |
| `provincia_id` | text | No | — | 2 dígitos | Provincia de Georef. |
| `localidad_id` | text | No | — | 8 a 11 dígitos | Localidad de Georef. |
| `whatsapp` | text | No | — | 6 a 30 caracteres | WhatsApp para consultas. |
| `correo` | text | No | — | Hasta 254 caracteres | Correo para consultas. |
| `matricula` | text | Sí | — | 1 a 40 caracteres | Matrícula del corredor. Opcional. |
| `encargado_nombre` | text | No | — | 1 a 80 caracteres | Dato personal de quien la va a administrar. |
| `encargado_correo` | text | No | — | Hasta 254 caracteres | Dato personal. Correo para ingresar. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |
| `resuelta_en` | timestamptz | Sí | — | — | Última resolución. |
| `resuelta_por` | uuid | Sí | FK → `persona` | — | Quién la resolvió. |
| `motivo` | text | Sí | — | — | Motivo del rechazo. Se conserva si después se aprueba. |
| `agencia_id` | uuid | Sí | FK → `agencia`, U | — | Inmobiliaria creada al aprobar. |
| `encargado_id` | uuid | Sí | FK → `persona` | — | Persona vinculada como encargado inicial. |

- Una sola solicitud pendiente por correo del encargado.
- Los datos de resolución están vacíos mientras está pendiente y completos según el resultado.

#### `invitacion`

**Sin uso.** Quedó del diseño anterior; la contraseña temporal la reemplazó. La API no tiene permisos sobre ella.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `version` | bigint | No | — | Desde 1 | Contador para detectar cambios simultáneos. Empieza en 1. Valor inicial: `1`. |
| `destino` | text | No | — | — | Correo restringido para la invitación. |
| `referencia_prueba` | text | No | — | — | Referencia privada del comprobante de un uso. |
| `perfil` | text | No | — | `encargado`, `vendedor`, `colaborador` | Rol ofrecido. |
| `vence_en` | timestamptz | No | — | — | Fin de la vigencia. |
| `estado` | text | No | — | `pendiente`, `aceptada`, `vencida`, `cancelada` | Situación. |
| `motivo_cancelacion` | text | Sí | — | — | Causa de anulación. |
| `aceptada_por` | uuid | Sí | FK → `persona` | — | Identidad que aceptó. |
| `emitida_por` | uuid | No | FK → `persona` | — | Actor de alta. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

### Oferta, contenido y publicación

#### `inmueble`

El bien físico. Es independiente de sus ofertas: puede tener varias a lo largo del tiempo.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `tipo` | text | No | — | `campo`, `lote`, `loteo`, `casa`, `departamento`, `local` | Clase de bien. |
| `codigo` | text | No | — | 1 a 80 caracteres | Código interno. Único en la inmobiliaria. |
| `conjunto_id` | uuid | Sí | FK → `inmueble` | — | Loteo al que pertenece un lote. |
| `numero_lote` | text | Sí | — | 1 a 80 caracteres | Número dentro del loteo. |
| `fuente` | text | No | — | — | De dónde salieron los datos. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

- `conjunto_id` y `numero_lote` van juntos, solo en un lote, y un lote no es su propio conjunto.

#### `oferta`

El negocio sobre un inmueble: operación, visibilidad, disponibilidad y versión pública.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `version` | bigint | No | — | Desde 1 | Contador para detectar cambios simultáneos. Empieza en 1. Valor inicial: `1`. |
| `inmueble_id` | uuid | No | FK → `inmueble` | — | Bien que se negocia. |
| `referencia` | text | No | — | Hasta 40 caracteres | Código que va en el enlace público. |
| `operacion` | text | No | — | `venta`, `alquiler` | Qué se ofrece. No cambia. |
| `visibilidad` | text | No | — | `borrador`, `publicada`, `oculta`, `retirada` | Si está a la vista. |
| `disponibilidad` | text | No | — | `disponible`, `reservada`, `vendida`, `alquilada` | Si se puede ofrecer. |
| `revision_publica_id` | uuid | Sí | FK → `revision` | — | Última revisión aprobada, aunque la oferta esté oculta. |
| `version_comercial` | bigint | No | — | Desde 1 | Sube cuando cambia algo que el público ve. Las respuestas preparadas la comparan. Valor inicial: `1`. |
| `origen_id` | uuid | Sí | FK → `oferta` | — | Oferta anterior en una reoferta. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |
| `no_se_ofrece_desde` | timestamptz | Sí | — | — | Desde cuándo dejó de ofrecerse. La escribe un disparador. |

- Una sola oferta abierta por inmueble.
- Una venta no termina `alquilada` ni un alquiler `vendida`.

#### `revision`

Cada versión del contenido de una oferta. La aprobada es la que ve el público.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `oferta_id` | uuid | No | FK → `oferta` | — | Oferta a la que pertenece. |
| `numero` | integer | No | — | Desde 1 | Orden dentro de la oferta. |
| `estado` | text | No | — | `borrador`, `en_revision`, `aprobada`, `rechazada`, `sustituida`, `reemplazada` | Situación editorial. |
| `autor_id` | uuid | No | FK → `membresia` | — | Quien preparó la versión. |
| `titulo` | text | Sí | — | 1 a 80 caracteres | Título de la ficha. |
| `zona` | text | Sí | — | 1 a 80 caracteres | Zona, en palabras. |
| `descripcion` | text | Sí | — | 1 a 2000 caracteres | Texto público. |
| `precio_tipo` | text | No | — | `pendiente`, `consultar`, `informado` | Modo del precio. |
| `importe` | numeric(18,2) | Sí | — | Más de 0 | Importe de la base elegida. |
| `moneda` | text | Sí | — | `USD`, `ARS` | Moneda del importe. |
| `base` | text | Sí | — | `total`, `ha` | A qué se refiere el importe. |
| `ofrecida_m2` | numeric(18,4) | Sí | — | Más de 0 | Superficie que se ofrece. Obligatoria para difundir campos y lotes. |
| `terreno_m2` | numeric(18,4) | Sí | — | Más de 0 | Superficie del terreno. Opcional. |
| `cubierta_m2` | numeric(18,4) | Sí | — | Más de 0 | Superficie cubierta. Obligatoria para difundir casas. |
| `financiacion` | text | Sí | — | 1 a 200 caracteres | Condiciones de pago. |
| `destacados` | jsonb | Sí | — | Hasta 12 textos | Lista ordenada de textos breves. |
| `pendientes` | jsonb | No | — | — | Datos sin confirmar. Tiene que quedar vacía para enviar. Valor inicial: `[]`. |
| `motivo` | text | Sí | — | — | Por qué se reemplazó. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |
| `uso_actual` | text | Sí | — | 1 a 200 caracteres | A qué se dedica el campo. |
| `acceso` | text | Sí | — | 1 a 200 caracteres | Cómo se llega. |
| `agua` | text | Sí | — | 1 a 200 caracteres | Disponibilidad de agua. |
| `mejoras` | text | Sí | — | 1 a 200 caracteres | Construcciones e instalaciones. |

- Una sola revisión en trabajo (`borrador` o `en_revision`) y una sola `aprobada` por oferta.
- Con precio informado van los tres datos: importe, moneda y base. Si no, ninguno.
- Un relevo (`reemplazada`) exige motivo.

#### `autorizacion`

Constancia de que el propietario autorizó, o no, difundir esa revisión.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `revision_id` | uuid | No | FK → `revision` | — | Revisión autorizada. Una por revisión. |
| `decision` | text | No | — | `autorizada`, `bloqueada` | Qué decidió el propietario. |
| `evidencia` | text | No | — | 1 a 500 caracteres | Constancia privada. |
| `confirmada_en` | timestamptz | No | — | — | Fecha de la confirmación. |
| `responsable_id` | uuid | No | FK → `membresia` | — | Encargado que la registró. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

#### `publicacion`

Historia de decisiones sobre una oferta. Solo se agrega.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `oferta_id` | uuid | No | FK → `revision` | — | Oferta afectada. |
| `revision_id` | uuid | No | FK → `revision` | — | Revisión sobre la que se decidió. |
| `accion` | text | No | — | `enviar`, `rechazar`, `publicar`, `ocultar`, `proteger_ubicacion`, `mostrar`, `retirar` | Decisión tomada. |
| `actor_id` | uuid | No | FK → `membresia` | — | Vínculo de quien hizo la acción. |
| `motivo` | text | Sí | — | 1 a 500 caracteres | Obligatorio al rechazar. |
| `version_resultado` | bigint | No | — | Desde 1 | Versión de la oferta después de la acción. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

- Rechazar exige motivo.

#### `ubicacion`

Puntos, entrada y contorno de una revisión.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `revision_id` | uuid | No | FK → `revision` | — | Revisión a la que pertenece. Una por revisión. |
| `precision` | text | No | — | `exacta`, `cercania`, `paraje`, `zona`, `partido` | Qué tan exacto es lo que ve el público. |
| `punto_privado` | geometry(Point,4326) | Sí | — | — | Dónde está de verdad. Nunca es público. |
| `punto_publico` | geometry(Point,4326) | Sí | — | — | Lo que se muestra en el mapa. |
| `entrada` | geometry(Point,4326) | Sí | — | — | Por dónde se entra. |
| `entrada_confirmada_por` | uuid | Sí | FK → `membresia` | — | Encargado que confirmó la entrada. |
| `entrada_confirmada_en` | timestamptz | Sí | — | — | Cuándo la confirmó. |
| `permitir_llegada` | boolean | No | — | — | Si se ofrece la guía para llegar. Valor inicial: `false`. |
| `contorno` | geometry(MultiPolygon,4326) | Sí | — | — | Dibujo de la parcela. |
| `fuente` | text | Sí | — | `manual`, `arba` | De dónde salió el contorno. |
| `validado_por` | uuid | Sí | FK → `membresia` | — | Encargado que confirmó la fracción. |
| `area_calculada_m2` | numeric(18,4) | Sí | — | Más de 0 | Superficie del dibujo. Es solo una referencia. |
| `fraccion_confirmada` | boolean | No | — | — | Si el contorno es exactamente lo que se ofrece. Valor inicial: `false`. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

- Una exacta exige la entrada confirmada, y solo una exacta permite la guía de llegada.
- Contorno y fuente van juntos. La fracción confirmada exige quién la validó.

#### `permiso_precision`

Permiso del propietario para mostrar la ubicación exacta. Lo registra quien opera el servidor.

Clave primaria: `agencia_id`, `revision_id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `revision_id` | uuid | No | PK, FK → `revision` | — | Una única constancia por revisión. Sin herencia al copiar. |
| `entrada` | geometry(Point,4326) | No | — | — | Punto autorizado exacto y privado. Comparar coordenadas sin redondeo. |
| `evidencia` | text | No | — | 1 a 500 caracteres | Folio de la fuente externa comprobada por R. Nunca difundir. |
| `responsable_id` | uuid | No | FK → `membresia` | — | Responsable activo de la agencia que verificó la constancia. |
| `registrada_en` | timestamptz | No | — | — | Instante de alta por el servidor en OP-P. Valor inicial: `now()`. |
| `desde` | timestamptz | No | — | — | Inicio inclusivo de vigencia. |
| `hasta` | timestamptz | No | — | — | Fin exclusivo, posterior a desde. Nunca prorrogar automáticamente. |
| `revocada_en` | timestamptz | Sí | — | — | Instante de baja terminal. Nulo mientras no se revoque. |
| `revocada_por` | uuid | Sí | FK → `membresia` | — | R local que revoca. Obligatorio al registrar la baja. |
| `motivo_revocacion` | text | Sí | — | 1 a 500 caracteres | Motivo privado obligatorio y significativo al revocar. |

- La fecha de inicio es anterior a la de fin.
- Los tres datos de la baja van juntos.

#### `archivo`

Una foto: su original, su copia sin metadatos y su autorización.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `revision_origen_id` | uuid | No | FK → `revision` | — | Borrador donde se subió. No cambia. |
| `version` | bigint | No | — | Desde 1 | Contador para detectar cambios simultáneos. Empieza en 1. Valor inicial: `1`. |
| `clave` | text | No | — | 1 a 1024 caracteres | Ubicación del original en el almacén. |
| `tipo` | text | No | — | `image/jpeg`, `image/png` | Formato reconocido por el contenido. |
| `bytes` | bigint | No | — | Más de 0 | Tamaño del original. |
| `estado` | text | No | — | `pendiente`, `listo`, `autorizado`, `revocado`, `fallido` | Situación de la foto. Valor inicial: `pendiente`. |
| `copia` | text | Sí | — | 1 a 1024 caracteres | Ubicación de la copia sin metadatos. |
| `derecho` | text | Sí | — | 1 a 500 caracteres | Constancia de la autorización. |
| `actor_id` | uuid | No | FK → `membresia` | — | Vínculo de quien hizo la acción. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

- Una foto `autorizado` tiene constancia. Una `listo` o `autorizado` tiene copia.

#### `foto_revision`

Qué fotos lleva cada revisión y en qué orden.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `revision_id` | uuid | No | FK → `revision` | — | Revisión que la muestra. |
| `archivo_id` | uuid | No | FK → `archivo` | — | Imagen autorizada. |
| `posicion` | integer | No | — | 1 a 30 | Lugar en la galería. La primera es la portada. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

- No se repite la foto ni el lugar dentro de una revisión. El orden se controla al confirmar la transacción.

### Operaciones comerciales, respuestas y canales

#### `reserva`

Bloqueo comercial de una oferta. No registra señas ni pagos.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `oferta_id` | uuid | No | FK → `oferta` | — | Oferta reservada. |
| `responsable_id` | uuid | No | FK → `membresia` | — | Quien reservó. |
| `estado` | text | No | — | `activa`, `liberada`, `consumida` | Situación. |
| `final_en` | timestamptz | Sí | — | — | Cuándo terminó. |
| `final_por` | uuid | Sí | FK → `membresia` | — | Quién la terminó. |
| `motivo` | text | Sí | — | 1 a 500 caracteres | Obligatorio al liberar. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

- Una sola reserva activa por oferta.
- Al terminar se completan fecha y persona. Liberar exige motivo.

#### `cierre`

La venta o el alquiler de una oferta.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `version` | bigint | No | — | Desde 1 | Contador para detectar cambios simultáneos. Empieza en 1. Valor inicial: `1`. |
| `oferta_id` | uuid | No | FK → `oferta`, FK → `reserva` | — | Oferta cerrada. Una sola vez. |
| `reserva_id` | uuid | Sí | FK → `reserva` | — | Reserva que se consumió. Vacío en un cierre directo. |
| `tipo` | text | No | — | `venta`, `alquiler` | Clase de negocio. |
| `fecha` | timestamptz | No | — | — | Fecha del negocio. |
| `actor_id` | uuid | No | FK → `membresia` | — | Vínculo de quien hizo la acción. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

- Un solo cierre por oferta y por reserva.

#### `importe_cierre`

Importe privado de una venta, con sus correcciones. Solo se agrega.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `cierre_id` | uuid | No | FK → `cierre` | — | Venta asociada. |
| `numero` | integer | No | — | Desde 1 | Orden de la carga: la última es la vigente. |
| `importe` | numeric(18,2) | No | — | Más de 0 y menos de 1.000.000.000 | Importe de la venta. |
| `moneda` | text | No | — | `USD` | Siempre dólares. Valor inicial: `USD`. |
| `actor_id` | uuid | No | FK → `membresia` | — | Vínculo de quien hizo la acción. |
| `motivo` | text | No | — | 1 a 500 caracteres | Por qué se cargó o se corrigió. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

#### `preparacion`

Respuesta preparada para copiar. No guarda el texto ni a quién se envía.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `version` | bigint | No | — | Desde 1 | Contador para detectar cambios simultáneos. Empieza en 1. Valor inicial: `1`. |
| `oferta_id` | uuid | No | FK → `oferta`, FK → `revision` | — | Oferta elegida. |
| `revision_id` | uuid | No | FK → `revision` | — | Contenido que se mostró. |
| `version_oferta` | bigint | No | — | Desde 1 | Versión comercial al preparar. |
| `actor_id` | uuid | No | FK → `membresia` | — | Vínculo de quien hizo la acción. |
| `vence_en` | timestamptz | No | — | — | 30 minutos después de preparar. |
| `estado` | text | No | — | `preparada`, `habilitada`, `caducada`, `cancelada` | Situación guardada. El vencimiento se calcula al leer. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

#### `canal`

Un sitio externo donde también se anuncia, con sus responsables.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `version` | bigint | No | — | Desde 1 | Contador para detectar cambios simultáneos. Empieza en 1. Valor inicial: `1`. |
| `numero` | integer | No | — | `1`, `2` | Lugar que ocupa. |
| `nombre` | text | No | — | 1 a 80 caracteres | Nombre del sitio. |
| `titular_id` | uuid | No | FK → `membresia` | — | Quien baja los avisos. |
| `suplente_id` | uuid | No | FK → `membresia` | — | Distinto del titular. |
| `plazo_horas` | integer | No | — | 1 a 168 | Horas corridas para bajar un aviso. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

- Titular y suplente son personas distintas.

#### `baja_canal`

Constancia de que un aviso ya no está en un canal. Solo se agrega.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `oferta_id` | uuid | No | FK → `oferta` | — | La que dejó de ofrecerse. |
| `canal_id` | uuid | No | FK → `canal` | — | Dónde se bajó el aviso. |
| `canal` | text | No | — | 1 a 80 caracteres | Nombre del canal al confirmar. No cambia si después se renombra. |
| `desde` | timestamptz | No | — | — | Desde cuándo no se ofrecía, según `oferta.no_se_ofrece_desde`. Distingue una baja de la siguiente. |
| `resultado` | text | No | — | `retirada`, `no_publicada` | retirada o no_publicada. |
| `constancia` | text | No | — | 1 a 500 caracteres | Qué se comprobó. No se corrige ni se borra. |
| `actor_id` | uuid | No | FK → `membresia` | — | Vínculo de quien hizo la acción. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

- Una sola constancia por oferta, canal y baja.

### Control de operaciones y tareas

#### `comando`

Cada operación con `Idempotency-Key`: evita que se repita su efecto y permite consultar qué pasó.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `politicas` | jsonb | Sí | — | — | Decisión de la regla RN08, con su versión, cuando corresponde. |
| `persona_id` | uuid | No | FK → `persona` | — | Quien hizo el pedido. |
| `clave` | uuid | No | — | — | La `Idempotency-Key` recibida. |
| `operacion` | text | No | — | — | Identificador de la operación, como `E02_12`. |
| `firma` | text | No | — | — | Huella del pedido, para notar si se reusa la clave con otro. |
| `estado` | text | No | — | `pendiente`, `confirmado`, `rechazado` | pendiente, confirmado o rechazado. |
| `recurso_id` | uuid | Sí | — | — | Qué se creó o cambió. |
| `codigo` | integer | Sí | — | — | Código HTTP del resultado. |
| `version_resultado` | bigint | Sí | — | Desde 1 | Versión que quedó. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

- La clave no se repite para la misma persona e inmobiliaria.
- Un comando confirmado de envío, visibilidad, reserva o preparación guarda siempre recurso, código y versión.

#### `actividad`

Hechos que produjo cada comando. Es la auditoría. Solo se agrega.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `comando_id` | uuid | No | FK → `comando` | — | Comando que lo produjo. |
| `secuencia` | integer | No | — | Desde 0 | Orden dentro del comando. |
| `tipo` | text | No | — | — | Qué pasó. |
| `recurso` | text | No | — | — | Clase del objeto afectado. |
| `recurso_id` | uuid | No | — | — | Identificador dentro de la agencia. |
| `actor_id` | uuid | Sí | FK → `membresia` | — | Vínculo de quien hizo la acción. |
| `ocurrido_en` | timestamptz | No | — | — | Momento del hecho. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |

#### `trabajo`

Cola de tareas en segundo plano.

Clave primaria: `agencia_id`, `id`.

| Columna | Tipo | Nulo | Clave | Límites | Descripción |
|---|---|:---:|:---:|---|---|
| `agencia_id` | uuid | No | PK, FK → `agencia` | — | Inmobiliaria dueña del registro. |
| `id` | uuid | No | PK | — | Identificador. |
| `comando_id` | uuid | No | FK → `comando` | — | Operación que generó la tarea. |
| `tipo` | text | No | — | `preparar_copia` | Clase de tarea. Hoy hay una sola. |
| `recurso_id` | uuid | No | — | — | Foto que hay que preparar. |
| `estado` | text | No | — | `pendiente`, `procesando`, `completo`, `revision` | Situación. Valor inicial: `pendiente`. |
| `intentos` | integer | No | — | Desde 0 | Cuántas veces se tomó. Nunca vuelve atrás. Valor inicial: `0`. |
| `disponible_en` | timestamptz | No | — | — | Cuándo se puede tomar. Mientras se procesa, cuándo vence el plazo. Valor inicial: `now()`. |
| `creado_en` | timestamptz | No | — | — | Momento de alta, puesto por el servidor. Valor inicial: `now()`. |
| `tope` | integer | No | — | Desde 1 | Intentos permitidos. Reintentar a mano lo amplía. Valor inicial: `5`. |

- Una sola tarea por comando, tipo y recurso.

### Disparadores

Son controles que la base hace sola, para que valgan aunque el pedido no pase por la API.

| Tabla | Disparador | Qué hace |
|---|---|---|
| `archivo` | `archivo_revocado` | Una foto revocada no vuelve atrás ni cambia |
| `foto_revision` | `foto_revision_asociable` | Solo se suman fotos autorizadas, de la misma oferta y a un borrador |
| `foto_revision` | `foto_revision_congelada` | No se quitan fotos de una revisión enviada, salvo que estén revocadas |
| `foto_revision` | `foto_revision_sin_reordenar` | No se reordenan las fotos de una revisión enviada, salvo para cubrir el lugar de una revocada |
| `importe_cierre` | `importe_de_venta` | Solo una venta lleva importe |
| `oferta` | `oferta_deja_de_ofrecerse` | Anota desde cuándo no se ofrece y lo borra si vuelve a ofrecerse |
| `permiso_precision` | `permiso_precision_revocado` | Un permiso dado de baja no se reactiva |
| `revision` | `revision_cambia_contenido` | Si cambia el contenido del borrador, el permiso de difusión deja de valer |
| `revision` | `revision_cambia_superficie` | Si cambia la superficie ofrecida, la fracción deja de estar confirmada |
| `ubicacion` | `ubicacion_cambia` | Si cambia la ubicación, el permiso de difusión deja de valer |
| `ubicacion` | `ubicacion_nueva` | Lo mismo, al cargarla por primera vez |
| `ubicacion` | `ubicacion_solo_en_borrador` | La ubicación solo se edita sobre un borrador |

---

## 5.3 Seguridad por fila

Todas las tablas tienen `ROW LEVEL SECURITY` activada y **forzada**: rige también para su dueño.

**Cómo funciona.** Cada transacción de la API fija dos valores, `inmorural.agencia` e `inmorural.persona`. Las políticas los leen con `agencia_actual()` y `persona_actual()`. Si no se fijó ninguna inmobiliaria, una consulta no devuelve filas y **no da error**: hay que tenerlo en cuenta al escribir una migración que cambie datos.

```mermaid
flowchart TB
    P["Pedido con sesión"] --> A{"API: ¿perfil activo<br/>y permitido?"}
    A -->|No| N(["403 o 404"])
    A -->|Sí| T["Abre la transacción y fija<br/>inmobiliaria y persona"]
    T --> F{"Base: ¿la fila es de<br/>esa inmobiliaria?"}
    F -->|No| V(["Como si no existiera"])
    F -->|Sí| G{"Base: ¿el usuario tiene permiso<br/>sobre esa columna?"}
    G -->|No| R(["Rechazo de la base"])
    G -->|Sí| O(["Lee o escribe"])
```

*Figura 34. Cómo se controla cada lectura y escritura.*

### Usuarios de la base

| Usuario | Quién lo usa | Conexiones | Alcance |
|---|---|:---:|---|
| `inmorural_api` | API, dentro de una inmobiliaria | 22 | Solo la inmobiliaria fijada |
| `inmorural_plataforma` | API, para la administración | 2 | Altas, estado y solicitudes; no ve la cartera |
| `inmorural_trabajador` | Trabajador | 2 | Sus tareas y las fotos |
| `inmorural_migraciones` | Paso de migraciones | 3 | Dueño de las tablas |
| `inmorural_funciones` | Nadie: no puede ingresar | — | Dueño de las funciones de lectura pública |
| `inmorural` | Preparación y respaldos | — | Superusuario |

La base admite 40 conexiones en total.

### Políticas

La política general es la misma en casi todas las tablas: `agencia_id = agencia_actual()`, para leer y para escribir. Estas son las que se suman o la reemplazan.

| Tabla | Usuario | Acción | Condición |
|---|---|---|---|
| `acceso_temporal` | `inmorural_api` | Leer | Los de la inmobiliaria fijada |
| `acceso_temporal` | `inmorural_funciones` | Leer | Sin restricción de filas; la limitan sus permisos de columna |
| `acceso_temporal` | `inmorural_api` | Agregar | De la inmobiliaria fijada y para alguien de su equipo |
| `acceso_temporal` | `inmorural_plataforma` | Agregar | De la inmobiliaria fijada |
| `acceso_temporal` | `inmorural_funciones` | Borrar | Sin restricción de filas; la limitan sus permisos de columna |
| `acceso_temporal` | `inmorural_api` | Leer | El propio |
| `acceso_temporal` | `inmorural_api` | Borrar | El propio, al elegir la definitiva |
| `acceso_temporal` | `inmorural_api` | Cambiar | Los de la inmobiliaria fijada |
| `acceso_temporal` | `inmorural_plataforma` | Cambiar | Los de la inmobiliaria fijada |
| `acceso_temporal` | `inmorural_plataforma` | Leer | Sin restricción de filas; la limitan sus permisos de columna |
| `administrador` | `inmorural_funciones` | Leer | Sin restricción de filas; la limitan sus permisos de columna |
| `administrador` | `inmorural_migraciones` | Todas | Sin restricción de filas; la limitan sus permisos de columna |
| `agencia` | `inmorural_funciones` | Leer | Sin restricción de filas; la limitan sus permisos de columna |
| `agencia` | `inmorural_api` | Leer | Las activas donde la persona tiene un vínculo activo, sin inmobiliaria fijada |
| `agencia` | `inmorural_plataforma` | Leer | Sin restricción de filas; la limitan sus permisos de columna |
| `agencia` | `inmorural_migraciones` | Leer | Sin restricción de filas; la limitan sus permisos de columna |
| `agencia` | Todos | Todas | La fijada |
| `archivo` | `inmorural_funciones` | Leer | Sin restricción de filas; la limitan sus permisos de columna |
| `comando` | `inmorural_plataforma` | Todas | Los propios |
| `foto_revision` | `inmorural_funciones` | Leer | Sin restricción de filas; la limitan sus permisos de columna |
| `inmueble` | `inmorural_funciones` | Leer | Sin restricción de filas; la limitan sus permisos de columna |
| `membresia` | `inmorural_funciones` | Leer | Sin restricción de filas; la limitan sus permisos de columna |
| `membresia` | `inmorural_api` | Leer | Los propios activos, sin inmobiliaria fijada |
| `oferta` | `inmorural_funciones` | Leer | Sin restricción de filas; la limitan sus permisos de columna |
| `permiso_precision` | `inmorural_funciones` | Leer | Sin restricción de filas; la limitan sus permisos de columna |
| `persona` | `inmorural_api` | Agregar | Sin restricción de filas; la limitan sus permisos de columna |
| `persona` | `inmorural_plataforma` | Agregar | Sin restricción de filas; la limitan sus permisos de columna |
| `persona` | `inmorural_funciones` | Leer | Sin restricción de filas; la limitan sus permisos de columna |
| `persona` | `inmorural_migraciones` | Todas | Sin restricción de filas; la limitan sus permisos de columna |
| `persona` | `inmorural_api` | Leer | La propia y la de quienes comparten la inmobiliaria fijada |
| `revision` | `inmorural_funciones` | Leer | Sin restricción de filas; la limitan sus permisos de columna |
| `solicitud_alta` | `inmorural_funciones` | Leer | Sin restricción de filas; la limitan sus permisos de columna |
| `solicitud_alta` | `inmorural_plataforma` | Todas | Sin restricción de filas; la limitan sus permisos de columna |
| `solicitud_alta` | `inmorural_api` | Agregar | Solo pendientes |
| `trabajo` | `inmorural_funciones` | Leer | Sin restricción de filas; la limitan sus permisos de columna |
| `ubicacion` | `inmorural_funciones` | Leer | Sin restricción de filas; la limitan sus permisos de columna |

Usan solo la política general: `actividad`, `autorizacion`, `baja_canal`, `canal`, `cierre`, `importe_cierre`, `invitacion`, `preparacion`, `publicacion`, `reserva`.

### Qué puede hacer cada usuario

Los permisos se otorgan por columna. **L** es leer, **A** agregar, **C** cambiar y **B** borrar. En «cambiar» se indican las columnas, salvo que sean todas.

| Tabla | API | Plataforma | Trabajador |
|---|---|---|---|
| `acceso_temporal` | L · A · C (`emitida_por`, `huella`, `vence_en`) · B | L · A · C (`emitida_por`, `huella`, `vence_en`) | — |
| `actividad` | L · A | A | — |
| `administrador` | — | — | — |
| `agencia` | L · C (`contacto`, `correo`, `direccion`, `localidad_id`, `matricula`, `nombre`, `provincia_id`, `version`, `whatsapp`, `zona_horaria`) | L · A · C (`estado`, `motivo_estado`, `version`) | L |
| `archivo` | L · A · C (`actor_id`, `derecho`, `estado`, `version`) | — | L · C (`copia`, `estado`, `version`) |
| `autorizacion` | L · A · C · B | — | — |
| `baja_canal` | L · A | — | — |
| `canal` | L · A · C (`nombre`, `plazo_horas`, `suplente_id`, `titular_id`, `version`) | — | — |
| `cierre` | L · A · C (`version`) | — | — |
| `comando` | L · A · C | L · A · C (`codigo`, `estado`, `recurso_id`, `version_resultado`) | L |
| `foto_revision` | L · A · C (`posicion`) · B | — | — |
| `importe_cierre` | L · A | — | — |
| `inmueble` | L · A · C | — | — |
| `invitacion` | — | — | — |
| `membresia` | L · A · C | A | L |
| `oferta` | L · A · C | — | — |
| `permiso_precision` | L · A · C (`motivo_revocacion`, `revocada_en`, `revocada_por`) | — | — |
| `persona` | L · A | A | — |
| `preparacion` | L · A · C (`estado`, `version`) | — | — |
| `publicacion` | L · A | — | — |
| `reserva` | L · A · C (`estado`, `final_en`, `final_por`, `motivo`) | — | — |
| `revision` | L · A · C | — | — |
| `solicitud_alta` | A | L · A · C (`agencia_id`, `encargado_id`, `estado`, `motivo`, `resuelta_en`, `resuelta_por`, `slug`, `version`) | — |
| `trabajo` | L · A | — | L · C (`disponible_en`, `estado`, `intentos`, `tope`) |
| `ubicacion` | L · A · C | — | — |

### Funciones de lectura acotada

Lo público no tiene inmobiliaria fijada. Por eso se lee con funciones propias, que devuelven solo columnas publicables. Corren con los permisos de `inmorural_funciones`, que no puede ingresar a la base.

| Función | Para qué |
|---|---|
| `agencia_por_slug` | Encontrar una inmobiliaria por su dirección web |
| `persona_por_identidad` | Encontrar a la persona de una sesión |
| `es_administrador` | Saber si administra la plataforma |
| `situacion_publica` | Decidir si una oferta se ve, deja un antecedente o está retirada |
| `ficha_publica_completa` | Ficha pública vigente, con el contacto |
| `ficha_publica` | Ficha de una versión anterior de la API |
| `ficha_publica_ubicada` | Ficha de una versión anterior de la API |
| `catalogo_publico` | Catálogo de una inmobiliaria |
| `catalogo_publico_general` | Catálogo de todas |
| `imagenes_publicas` | Fotos de una ficha |
| `imagen_publica` | Una foto de una ficha |
| `portadas_publicas` | Portada de cada oferta de una lista |
| `recorrido_publico` | Recorrido 3D y lotes del loteo |
| `proximo_trabajo` | Elegir la próxima tarea de la cola. Tiene dos formas: con y sin turnos entre inmobiliarias |
| `situacion_de_acceso` | Saber si una persona tiene una contraseña pendiente |
| `liberar_acceso` | Quitar una contraseña pendiente que quedó libre |
| `sujeto_del_encargado_inicial` | Identificar la cuenta del encargado inicial |
| `tiene_encargado_activo` | Impedir que se reactive una inmobiliaria sin encargado |
| `nombre_de_administrador` | Mostrar quién resolvió una solicitud |

Las dos fichas anteriores se conservan porque, durante una entrega, la versión en marcha todavía las usa.

---

## 5.4 Índices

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
    x-axis ["Claves y unicidad", "De búsqueda", "Únicos parciales"]
    y-axis "Índices" 0 --> 51
    bar [51, 18, 7]
```

*Figura 35. Índices de la base según su función.*

Además de los índices de claves y de unicidad, hay estos.

### Únicos parciales: reglas de negocio que cuida la base

| Índice | Tabla | Regla |
|---|---|---|
| `invitacion_pendiente_unica` | `invitacion` | Una invitación pendiente por correo (sin uso) |
| `membresia_vigente_unica` | `membresia` | Un vínculo vigente por persona e inmobiliaria |
| `oferta_abierta_unica` | `oferta` | Una oferta abierta por propiedad |
| `reserva_activa_unica` | `reserva` | Una reserva activa por oferta |
| `revision_abierta_unica` | `revision` | Una revisión en trabajo por oferta |
| `revision_aprobada_unica` | `revision` | Una revisión aprobada por oferta |
| `solicitud_alta_pendiente_unica` | `solicitud_alta` | Una solicitud pendiente por correo |

### De búsqueda

| Índice | Tabla | Definición | Para qué |
|---|---|---|---|
| `acceso_temporal_por_agencia` | `acceso_temporal` | `btree (agencia_id)` | Contraseñas pendientes de una inmobiliaria |
| `actividad_por_fecha` | `actividad` | `btree (agencia_id, ocurrido_en, id)` | Historia en orden |
| `archivo_por_estado` | `archivo` | `btree (agencia_id, estado)` | Fotos por estado |
| `cierre_por_fecha` | `cierre` | `btree (agencia_id, fecha, tipo)` | Cierres por fecha |
| `comando_por_estado` | `comando` | `btree (agencia_id, estado, creado_en)` | Comandos por estado |
| `invitacion_vigencia` | `invitacion` | `btree (agencia_id, estado, vence_en)` | Sin uso |
| `membresia_por_persona` | `membresia` | `btree (persona_id, estado, agencia_id)` | Inmobiliarias de una persona |
| `oferta_catalogo` | `oferta` | `btree (agencia_id, creado_en DESC, id DESC) WHERE ((visibilidad = 'publicada') AND (disponibilidad = 'disponible'))` | Catálogo de una inmobiliaria, de lo más nuevo a lo más viejo |
| `oferta_catalogo_general` | `oferta` | `btree (creado_en DESC, id DESC) WHERE ((visibilidad = 'publicada') AND (disponibilidad = 'disponible'))` | Lo mismo, para todas |
| `oferta_listado` | `oferta` | `btree (agencia_id, visibilidad, disponibilidad, referencia)` | Lista del panel, con filtros |
| `oferta_sin_ofrecer` | `oferta` | `btree (agencia_id, no_se_ofrece_desde) WHERE (no_se_ofrece_desde IS NOT NULL)` | Bajas pendientes en canales |
| `preparacion_por_actor` | `preparacion` | `btree (agencia_id, actor_id, vence_en)` | Respuestas propias por vencimiento |
| `publicacion_por_fecha` | `publicacion` | `btree (agencia_id, oferta_id, creado_en)` | Historia de una oferta |
| `reserva_por_fecha` | `reserva` | `btree (agencia_id, oferta_id, creado_en)` | Reservas de una oferta |
| `revision_busqueda` | `revision` | `btree (agencia_id, zona, moneda, importe)` | Búsqueda por zona y precio |
| `solicitud_alta_por_estado` | `solicitud_alta` | `btree (estado, creado_en, id)` | Solicitudes por estado |
| `trabajo_disponible` | `trabajo` | `btree (estado, disponible_en, agencia_id, id)` | Próxima tarea de la cola |
| `ubicacion_publica` | `ubicacion` | `gist (punto_publico) WHERE ((precision <> 'exacta') AND (punto_publico IS NOT NULL))` | Búsqueda por zona del mapa. Deja afuera las exactas |

En total: 51 de claves y unicidad, 7 únicos parciales y 18 de búsqueda.

---

## 5.5 Migraciones

Se usa Alembic. Cada archivo es una migración numerada.

| Versión | Archivo | Qué incorpora |
|---|---|---|
| `0001` | [v0001_base.py](../../apps/api/inmorural_api/db/migraciones/versions/v0001_base.py) | Nueve tablas base, separadas por inmobiliaria |
| `0002` | [v0002_accesos.py](../../apps/api/inmorural_api/db/migraciones/versions/v0002_accesos.py) | Lecturas que cruzan inmobiliarias: sesión, plataforma y personas |
| `0003` | [v0003_trabajo.py](../../apps/api/inmorural_api/db/migraciones/versions/v0003_trabajo.py) | Cola de tareas (`trabajo`) |
| `0004` | [v0004_roles.py](../../apps/api/inmorural_api/db/migraciones/versions/v0004_roles.py) | Perfiles y administración de la plataforma (`administrador`) |
| `0005` | [v0005_encargado.py](../../apps/api/inmorural_api/db/migraciones/versions/v0005_encargado.py) | El perfil principal pasa a llamarse `encargado` |
| `0006` | [v0006_datos_de_la_ficha.py](../../apps/api/inmorural_api/db/migraciones/versions/v0006_datos_de_la_ficha.py) | Uso actual, acceso, agua y mejoras |
| `0007` | [v0007_altas.py](../../apps/api/inmorural_api/db/migraciones/versions/v0007_altas.py) | Solicitudes de alta, contraseña temporal y contacto |
| `0008` | [v0008_revision.py](../../apps/api/inmorural_api/db/migraciones/versions/v0008_revision.py) | Permiso de difusión e historia editorial (`autorizacion`, `publicacion`) |
| `0009` | [v0009_disponibilidad.py](../../apps/api/inmorural_api/db/migraciones/versions/v0009_disponibilidad.py) | Reservas, cierres e importes |
| `0010` | [v0010_preparacion.py](../../apps/api/inmorural_api/db/migraciones/versions/v0010_preparacion.py) | Respuestas preparadas y primera ficha pública |
| `0011` | [v0011_ubicacion.py](../../apps/api/inmorural_api/db/migraciones/versions/v0011_ubicacion.py) | Ubicación y permiso de ubicación exacta |
| `0012` | [v0012_archivo.py](../../apps/api/inmorural_api/db/migraciones/versions/v0012_archivo.py) | Fotos privadas (`archivo`) |
| `0013` | [v0013_ficha_completa.py](../../apps/api/inmorural_api/db/migraciones/versions/v0013_ficha_completa.py) | Ficha con contacto y datos del campo |
| `0014` | [v0014_fraccion.py](../../apps/api/inmorural_api/db/migraciones/versions/v0014_fraccion.py) | Contorno y fracción: qué anula cada confirmación |
| `0015` | [v0015_catalogo.py](../../apps/api/inmorural_api/db/migraciones/versions/v0015_catalogo.py) | Catálogo de una inmobiliaria |
| `0016` | [v0016_visibilidad.py](../../apps/api/inmorural_api/db/migraciones/versions/v0016_visibilidad.py) | Una sola regla para decidir qué ve el público |
| `0017` | [v0017_velocidad_del_catalogo.py](../../apps/api/inmorural_api/db/migraciones/versions/v0017_velocidad_del_catalogo.py) | Catálogo más rápido, con dos índices parciales |
| `0018` | [v0018_foto_revision.py](../../apps/api/inmorural_api/db/migraciones/versions/v0018_foto_revision.py) | Fotos de cada revisión, en orden (`foto_revision`) |
| `0019` | [v0019_tope_de_intentos.py](../../apps/api/inmorural_api/db/migraciones/versions/v0019_tope_de_intentos.py) | Límite de intentos por tarea |
| `0020` | [v0020_catalogo_general.py](../../apps/api/inmorural_api/db/migraciones/versions/v0020_catalogo_general.py) | Catálogo de todas las inmobiliarias |
| `0021` | [v0021_recorrido.py](../../apps/api/inmorural_api/db/migraciones/versions/v0021_recorrido.py) | Recorrido 3D y lotes del loteo |
| `0022` | [v0022_canales.py](../../apps/api/inmorural_api/db/migraciones/versions/v0022_canales.py) | Canales y sus bajas (`canal`, `baja_canal`) |
| `0023` | [v0023_turnos.py](../../apps/api/inmorural_api/db/migraciones/versions/v0023_turnos.py) | Turnos entre inmobiliarias en la cola |

### Cómo se aplican

```mermaid
flowchart TB
    A["Arranca el paso<br/>migraciones"] --> B{"¿La base está más<br/>adelantada que el código?"}
    B -->|Sí| C(["No se toca"])
    B -->|No| D["Bloqueo: uno<br/>a la vez"]
    D --> E["Cada migración, en<br/>su transacción"]
    E --> F{"¿Falló?"}
    F -->|Sí| H(["Queda en la anterior<br/>y nombra cuál fue"])
    F -->|No| I(["Arranca la API"])
```

*Figura 36. Cómo se aplica una migración.*

- Las aplica el paso `migraciones` del arranque, antes que la API, con `python -m inmorural_api.db.migrar`.
- Cada migración corre en su propia transacción. Si falla, la base queda en la anterior y el error nombra cuál fue.
- Un bloqueo impide que dos procesos migren a la vez.
- Si la base está más adelantada que el código, no se toca. Así puede volver la versión anterior de la aplicación.
- **El esquema no vuelve atrás en producción.** Las funciones de bajada existen solo para las bases de prueba.

### Cómo agregar una

1. Crear `vNNNN_<tema>.py` con el número siguiente.
2. Toda tabla nueva lleva `agencia_id`, seguridad por fila forzada, política y permisos. Si falta algo, una prueba la nombra y falla.
3. Agregar primero y quitar en una entrega posterior: la versión anterior tiene que seguir funcionando.
4. Para cambiar datos, recorrer las inmobiliarias y fijar cada una.

El detalle está en [infra/README](../../infra/README.md#agregar-una-migración).

---

## 5.6 Respaldos

| Qué | Cómo | Cada cuánto | Cuánto se guarda |
|---|---|---|---|
| Cambios de la base | Archivo continuo con pgBackRest | Al llenarse un tramo o a los 5 minutos | Lo necesario para las copias completas |
| Base completa | pgBackRest | Una por semana | 4 |
| Diferencias | pgBackRest | Una por día | Las de esas copias |
| Fotos | rclone, cifradas | Cada 5 minutos | No se borra ninguna |

```mermaid
flowchart LR
    B[("Base")] -->|"cambios: tramo lleno<br/>o 5 minutos"| P["pgBackRest"]
    B -->|"diferencias: una por día"| P
    B -->|"completa: una por semana"| P
    F[("Fotos")] -->|"cada 5 minutos"| R["rclone"]
    P -->|"cifrado"| D[("Destino externo<br/>pendiente de contratar")]
    R -->|"cifrado"| D
```

*Figura 37. Qué se respalda y con qué.*

- Todo se cifra **antes** de salir del servidor. Sin las claves exportadas, las copias no se pueden leer.
- **Sin un destino cargado no hay respaldos.** El servicio solo deja una advertencia por hora en los registros, y ninguna alerta lo avisa.
- `[PENDIENTE DE DEFINICIÓN / INFERIDO DEL CÓDIGO]` El destino real no está contratado. Cloudflare R2 figura como propuesta, sin aprobar.

| Límite aprobado | Valor |
|---|---|
| Pérdida de datos | 15 minutos |
| Paso al procedimiento manual | 30 minutos |
| Recuperación completa | 4 horas, en horario de atención |

Falta medirlos en el servidor definitivo. La puesta en marcha está en [8.3](08-instalacion-y-operacion.md#83-entrega-de-una-versión-y-vuelta-atrás), los comandos en [infra/respaldos](../../infra/respaldos/README.md) y la vuelta al público en [4.7](04-procesos.md#47-restauración-y-reapertura).

[Índice](README.md) · Anterior: [4. Procesos de negocio](04-procesos.md) · Siguiente: [6. Historias de usuario](06-historias-de-usuario.md)
