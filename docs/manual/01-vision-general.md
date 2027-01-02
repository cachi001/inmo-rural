# 1. Visión General y Objetivos del Sistema

[Índice](README.md) · Siguiente: [2. Arquitectura](02-arquitectura.md)

Fuentes: [01 Visión](../../knowledge-base/01_vision_y_objetivos.md), [03 Actores](../../knowledge-base/03_actores_y_roles.md), [11 Cambios](../../knowledge-base/11_cambios_sobre_r14s6.md) y [matriz.py](../../apps/api/inmorural_api/auth/matriz.py).

## Qué versión está usando la inmobiliaria

El código integrado en main y develop es 947162c. Incluye la cartera, el circuito de revisión, el catálogo, las fotos y las respuestas. Para saber si una instalación ya incorpora la carga guiada, hay que identificar su versión. Una captura de la portada no alcanza.

El PR 70 propone el contrato. El PR 69 implementa la carga guiada y el PR 71 actualiza el catálogo. Los tres siguen en revisión. La candidata de carga es 4121e4c y la del catálogo es 5468e25. El piloto con datos reales continúa pendiente.

[Comparar versiones y fuentes](../actualizacion/versiones.md) · [Guía de carga](../actualizacion/carga.md)

## 1.1 Descripción ejecutiva

InmoRural permite que una inmobiliaria responda una consulta sobre un campo, un lote o una casa **sin volver a juntar fotos y datos**. Desde el teléfono, quien atiende busca una oferta vigente y comparte un texto ya revisado con un enlace a la ficha.

El sistema evita tres errores concretos:

| Riesgo | Cómo lo evita |
|---|---|
| Pasar un precio viejo | La respuesta vence a los 30 minutos o en cuanto cambia lo publicado |
| Ofrecer algo que ya no está | La ficha pública deja de mostrar los datos comerciales apenas se reserva, se cierra, se oculta o se retira |
| Revelar una ubicación privada | El punto exacto no sale sin un permiso vigente del propietario |

```mermaid
flowchart LR
    A["Pasar un precio viejo"] --> A1["La respuesta vence a los 30 minutos<br/>o cuando cambia lo publicado"]
    B["Ofrecer algo que ya no está"] --> B1["La ficha oculta los datos comerciales<br/>apenas la oferta deja de estar disponible"]
    C["Revelar una ubicación privada"] --> C1["El punto exacto no sale sin<br/>un permiso vigente del propietario"]
```

*Figura 1. Qué error evita cada control.*

Varias inmobiliarias usan la misma instalación. Cada una ve solamente lo suyo, y la separación se aplica dos veces: en la API y en la base de datos.

## 1.2 Objetivos

### Objetivo general

Responder una consulta con datos vigentes y autorizados en menos tiempo que con la planilla actual, sin aumentar los errores.

### Objetivos específicos de negocio

| Actor | Objetivo |
|---|---|
| Responsable de la inmobiliaria | Controlar qué se publica y con qué permisos |
| Quien atiende | Cargar y responder rápido con datos vigentes |
| Visitante | Ver solo ofertas publicadas y autorizadas |
| Plataforma | Dar de alta y suspender inmobiliarias sin acceder a su cartera |

### Objetivos específicos técnicos

| Objetivo | Cómo se cumple en el código |
|---|---|
| Aislar los datos de cada inmobiliaria | Filtro por agencia en cada consulta y seguridad por fila forzada en PostgreSQL |
| Decidir los permisos en un solo lugar | La API comprueba cada acción con [matriz.py](../../apps/api/inmorural_api/auth/matriz.py); la web no decide |
| No repetir efectos por un reintento | Clave de operación (`Idempotency-Key`) guardada junto con el cambio |
| No pisar el trabajo de otra persona | Número de versión esperado en cada cambio |
| Que una inmobiliaria no frene a las demás | Turnos por tipo de pedido; ninguna ocupa más de la mitad |
| No registrar datos personales | El recolector de telemetría deja pasar solo una lista cerrada de campos |

### Medida de éxito

Doce pares de consultas en diez días hábiles, con al menos 30 % menos de tiempo que con la planilla y sin más fallos.

> `[PENDIENTE DE DEFINICIÓN / INFERIDO DEL CÓDIGO]` La meta es una propuesta y depende de la decisión D10, que sigue abierta. No hay mediciones cargadas en el repositorio.

## 1.3 Alcance

### Qué cubre

| Área | Detalle |
|---|---|
| Inmobiliarias | Solicitud de alta pública, aprobación, suspensión y reactivación |
| Equipo | Altas con contraseña temporal, perfiles, suspensión y revocación |
| Propiedades | Registro de campo, lote, loteo, casa, departamento y local |
| Publicación | Borrador, revisión, aprobación, ocultamiento y retiro. Se publican **campo, lote y casa** |
| Ubicación | Zona aproximada o punto exacto con permiso, entrada y contorno de la parcela |
| Fotos | Carga privada, copia sin metadatos, autorización y revocación |
| Difusión | Catálogo por inmobiliaria y general, mapa, filtros, ficha, código QR y recorrido 3D |
| Respuesta | Texto y enlace listos para compartir desde el teléfono |
| Operaciones | Reserva, venta, alquiler, importe privado de venta y nueva oferta |
| Canales externos | Control manual de los avisos que hay que bajar en otros sitios |
| Continuidad | Respaldos, restauración y reapertura controlada |

```mermaid
flowchart LR
    a["Inmobiliarias"] & b["Equipo"] & c["Propiedades"] & d["Publicación"] & e["Ubicación"] & f["Fotos"] --- S(["InmoRural"])
    S --- h["Difusión"] & i["Respuesta"] & j["Operaciones"] & k["Canales externos"] & l["Continuidad"]
```

*Figura 2. Áreas que cubre el sistema.*

### Qué queda fuera

| Fuera de alcance | Aclaración |
|---|---|
| Publicar departamentos, locales y loteos completos | Se registran, pero no se difunden. Un loteo agrupa lotes y no se ofrece entero |
| Interesados y coincidencias | No se guardan clientes ni consultas |
| Avisos automáticos | El sistema no manda mensajes ni correos propios |
| Importación de datos y conexión con portales | Los canales externos se controlan a mano |
| Video y tablero comercial | — |
| Cobros y conversión de monedas | Un filtro en dólares no encuentra precios en pesos |

El entorno previsto para el piloto es aislado, con dos inmobiliarias de ensayo y datos inventados.

## 1.4 Actores y roles

### Perfiles

| Rol | Quién es | Nivel de acceso |
|---|---|---|
| **Encargado** | Quien administra la inmobiliaria. Puede tener varias | Total, dentro de sus inmobiliarias |
| **Vendedor** | Quien atiende y vende | Medio: carga, responde y reserva |
| **Colaborador** | Asistente de la inmobiliaria | Limitado: consulta y carga borradores |
| **Visitante** | Cualquier persona, sin cuenta | Público: solo lo publicado |
| **Administrador** | InmoRural, la plataforma | Administra inmobiliarias; no accede a su cartera |
| **Operador del servidor** | Quien mantiene la instalación | Fuera de la aplicación: comandos en el servidor |

```mermaid
flowchart LR
    V(["Visitante"]) --> PU["Lo publicado"]
    C(["Colaborador"]) --> CO["Consulta y carga borradores"]
    N(["Vendedor"]) --> VE["Carga, responde y reserva"]
    E(["Encargado"]) --> TO["Todo, dentro de<br/>sus inmobiliarias"]
    A(["Administrador"]) --> AD["Inmobiliarias,<br/>sin su cartera"]
    O(["Operador del servidor"]) --> SE["Comandos en el servidor"]
```

*Figura 3. A qué accede cada actor.*

El operador del servidor no es un perfil del sistema. Se incluye porque algunas tareas no tienen pantalla, como registrar el permiso de una ubicación exacta o reabrir después de una restauración.

### Permisos por acción

✅ permitido · ⚠️ con límite · — no permitido

| Acción | Encargado | Vendedor | Colaborador | Operaciones |
|---|:---:|:---:|:---:|---|
| Ver la inmobiliaria | ✅ | ✅ | ✅ | E01_04 |
| Editar los datos de la inmobiliaria | ✅ | — | — | E01_05 |
| Ver el equipo | ✅ | ✅ | — | E01_11 |
| Sumar, cambiar o revocar personas | ✅ | — | — | E01_12, E01_13, E01_18, E01_19 |
| Ver propiedades, ofertas y precios | ✅ | ✅ | ✅ | E02_01, E02_03, E02_05, E02_06, E02_09, E02_11, E02_14 |
| Cargar propiedades y borradores | ✅ | ✅ | ✅ | E02_02, E02_04, E02_08 |
| Confirmar el permiso de difusión | ✅ | — | — | E02_10 |
| Enviar a revisión | ✅ | ⚠️ solo enviar | — | E02_12 |
| Aprobar, rechazar o reemplazar un borrador | ✅ | — | — | E02_12 |
| Ocultar, mostrar, proteger o retirar | ✅ | — | — | E02_13 |
| Cargar ubicación y contorno | ✅ | ⚠️ sin confirmar | ⚠️ sin confirmar | E03_02, E03_03 |
| Subir y ver fotos | ✅ | ✅ | ✅ | E07_01 a E07_04 |
| Autorizar o revocar fotos | ✅ | — | — | E07_05 |
| Preparar y copiar una respuesta | ✅ | ✅ | — | E04_04 a E04_06 |
| Ver reservas y cierres | ✅ | ✅ | — | E05_01, E05_05 |
| Reservar | ✅ | ✅ | — | E05_02 |
| Liberar, cerrar y volver a ofrecer | ✅ | — | — | E05_03, E05_04, E05_08 |
| Ver y cargar importes de venta | ✅ | — | — | E05_06, E05_07 |
| Ver canales y sus bajas | ✅ | ✅ | — | E09_02, E09_06 |
| Configurar un canal | ✅ | — | — | E09_04 |
| Confirmar una baja en un canal | ⚠️ titular o suplente | ⚠️ titular o suplente | — | E09_05 |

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
    x-axis ["Encargado", "Vendedor", "Colaborador"]
    y-axis "Acciones" 0 --> 21
    bar [21, 12, 5]
```

*Figura 4. Acciones de la tabla que puede hacer cada perfil, con o sin límite, sobre 21.*

### Permisos de la plataforma y del público

| Actor | Puede | Operaciones |
|---|---|---|
| Administrador | Ver y resolver solicitudes, registrar inmobiliarias, listarlas, suspenderlas, reactivarlas y reemplazar la contraseña inicial | E01_02, E01_03, E01_15, E01_16, E01_17, E01_21 |
| Administrador | De una inmobiliaria, ver solo su identificador, estado y versión con E01_04 | E01_04 |
| Persona con sesión | Ver su perfil y elegir su contraseña definitiva | E01_01, E01_20 |
| Visitante | Pedir el alta, buscar, abrir fichas y fotos, y usar el recorrido 3D | E01_14, E04_01, E04_02, E04_03, E04_07, E04_08 |

### Condiciones que valen para todos los perfiles

- Una persona puede tener un perfil distinto en cada inmobiliaria.
- El permiso es del perfil: no se asigna propiedad por propiedad.
- Cada pedido vuelve a comprobar que la inmobiliaria y el vínculo sigan activos. Una baja rige desde el pedido siguiente.
- La inmobiliaria nunca puede quedar sin encargado.
- Con una contraseña temporal sin cambiar, la persona solo puede consultar su sesión y elegir la definitiva.

[Índice](README.md) · Siguiente: [2. Arquitectura](02-arquitectura.md)
