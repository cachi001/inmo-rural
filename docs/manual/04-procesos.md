# 4. Procesos de Negocio (BPMN / Flujo)

[Índice](README.md) · Anterior: [3. Módulos y funcionalidades](03-modulos.md) · Siguiente: [5. Modelo de datos](05-modelo-de-datos.md)

Los siete procesos principales, de punta a punta. Cada uno tiene su relato, su diagrama, qué pasa cuando algo falla y cómo puede terminar.

**Cómo leer los diagramas**

- Los carriles son cuatro: **Usuario**, **Frontend** (la web), **Backend** (API, trabajador y base) y **Servicios externos** (Clerk, el almacén de fotos u otros sitios). Un carril que no participa no se dibuja.
- El almacén de fotos corre en el mismo servidor. Se dibuja aparte porque la aplicación lo usa como un servicio, por red y con sus propias claves.
- Los rombos son decisiones. Los nodos redondeados son inicios y finales.
- Los códigos `RN-xx` remiten a [3. Módulos](03-modulos.md) y los `E0x_xx`, a sus tablas de endpoints.

**Fallas comunes a todos los procesos**

| Qué pasa | Qué responde el sistema | Qué hace la persona |
|---|---|---|
| La sesión venció | 401 | Vuelve a ingresar |
| El perfil no alcanza | 403 | Pide el cambio al encargado |
| Alguien cambió el dato antes | 409 (RN-04) | Recarga y repite sobre la versión actual |
| Falta un dato o una condición | 422, con los campos | Completa lo que falta |
| Hay demasiados pedidos | 429 (RN-08) | Espera y repite |
| La base u otro servicio no responde | 503 | Espera o pasa al [procedimiento manual](../operacion/canales.md#si-el-sistema-no-anda) |
| Se cortó la conexión después de enviar | Resultado incierto | La operación se consulta con su clave (ET_01) o se repite con **la misma**: el efecto no se duplica (RN-02) |

```mermaid
flowchart LR
    A["4.1 Alta de una<br/>inmobiliaria"] --> B["4.2 Carga, revisión<br/>y publicación"]
    F["4.5 Fotos"] --> B
    B --> C["4.3 Respuesta<br/>a una consulta"]
    B --> D["4.4 Reserva, cierre<br/>y nueva oferta"]
    D --> E["4.6 Baja en<br/>canales externos"]
    D -->|"nueva oferta"| B
    R["4.7 Restauración<br/>y reapertura"]
```

*Figura 20. Cómo se encadenan los procesos.*

---

## Recorrido para probar en la candidata

En Datos, indicá referencia, tipo y operación. Si corresponde, identificá el loteo y el lote. Elegí Crear borrador y seguir. Completá Ubicación, verificá la parte pública del mapa y pasá a Fotos. Una subida recibida requiere autorización y selección antes de formar parte de la ficha.

En Revisión, corregí los pendientes y pedí el permiso si falta. El encargado registra la autorización. Enviar a revisión deja la decisión de publicación en manos del encargado. Si cambia la selección de fotos del borrador, hay que verificar nuevamente el permiso. La versión integrada todavía puede admitir un envío sin ese permiso previo.

En el catálogo del PR 71, filtrá por zona, pasá al mapa y volvé desde una ficha. Confirmá que se conservan los filtros y la oferta elegida. Probá también una ficha sin fotos y una consulta que cambie de estado antes de enviarla. [Consultar versiones](../actualizacion/versiones.md).

[Comparar versiones y fuentes](../actualizacion/versiones.md) · [Guía de carga](../actualizacion/carga.md)

## 4.1 Alta de una inmobiliaria y primer ingreso del encargado

**Participan:** interesado, administrador de la plataforma y encargado.
**Módulos:** [3.2](03-modulos.md#32-sesión-y-primer-ingreso) y [3.3](03-modulos.md#33-alta-y-administración-de-inmobiliarias).

1. El interesado completa el formulario de «Sumar mi inmobiliaria». El sistema siempre contesta «recibida», para no revelar si el correo o la dirección web ya existen (RN-18).
2. El administrador revisa la solicitud. Puede rechazarla con motivo o aprobarla con la dirección web definitiva.
3. Al aprobar, la API comprueba que la dirección esté libre y recién entonces prepara la cuenta en Clerk. Mientras espera a Clerk no deja ninguna transacción abierta.
4. La inmobiliaria, el encargado, su vínculo y la contraseña pendiente se guardan juntos (RN-25).
5. La contraseña temporal aparece **una sola vez**. El administrador se la hace llegar al encargado por fuera del sistema.
6. El encargado ingresa, confirma su correo y elige su contraseña definitiva. Hasta entonces no puede hacer nada más.

El administrador también puede registrar una inmobiliaria sin solicitud previa (E01_02). Desde el paso 3 el recorrido es el mismo.

```mermaid
sequenceDiagram
    actor I as Interesado
    actor A as Administrador
    actor E as Encargado
    participant W as Frontend
    participant B as Backend
    participant C as Clerk (externo)

    I->>W: Completa la solicitud
    W->>B: E01_14 Pedir el alta
    alt Datos válidos
        B-->>W: 202 Recibida
    else Localidad o dato inválido
        B-->>W: 400 con el campo
        W-->>I: Señala qué corregir
    end

    A->>W: Abre la solicitud
    alt Rechaza
        W->>B: E01_16 Rechazar con motivo
        B-->>W: 200 Rechazada
        Note over A,B: Fin: rechazada. Se puede aprobar después
    else Aprueba con la dirección definitiva
        W->>B: E01_16 Aprobar
        B->>B: Comprueba que la dirección esté libre
        alt Dirección ocupada o reservada
            B-->>W: 409 slug
        else Libre
            B->>C: Busca o crea la cuenta del encargado
            alt Clerk no responde
                B-->>W: 503
                Note over A,B: No quedó nada guardado. Se repite con la misma clave
            else Cuenta de otro ingreso sin terminar
                B-->>W: 422
            else Cuenta lista
                B->>B: Guarda inmobiliaria, encargado, vínculo y contraseña pendiente
                alt Cuenta nueva
                    B-->>W: 200 con la contraseña temporal
                    W-->>A: La muestra una sola vez
                    A->>E: Se la hace llegar por fuera del sistema
                else La cuenta ya existía y estaba confirmada
                    B-->>W: 200 cuenta existente, sin contraseña
                    Note over E,C: Ingresa con la contraseña que ya usa
                end
            end
        end
    end

    opt Tiene contraseña temporal
        E->>W: Ingresa con la temporal
        W->>C: Verifica la identidad
        W-->>E: Pide confirmar el correo y elegir otra
        E->>C: Confirma el correo con el código
        E->>W: Escribe la definitiva
        W->>B: E01_20 Elegir contraseña
        alt Vencida, repetida o correo sin confirmar
            B-->>W: 401, 403 o 422
            W-->>E: Explica qué hacer
        else Válida
            B->>C: Cambia la contraseña
            B-->>W: 204
            Note over E,B: Fin: inmobiliaria activa y encargado con acceso
        end
    end
```

*Figura 21. Alta de una inmobiliaria y primer ingreso del encargado.*

| Situación | Tratamiento |
|---|---|
| Se cortó la conexión después de aprobar | Repetir no crea otra inmobiliaria ni vuelve a mostrar la contraseña: responde `ya_entregada` (RN-26) |
| Se perdió la contraseña temporal | El administrador emite otra (E01_21), si el encargado no confirmó su correo ni eligió la suya (RN-40) |
| Pasaron los 7 días | Usa «Olvidé mi contraseña» de Clerk; el sistema acepta la que haya elegido ahí (RN-16) |
| Dos administradores resuelven a la vez | Vale una sola resolución; la otra recibe 409 |

**Estados finales:** solicitud `rechazada`; solicitud `aprobada` con inmobiliaria `activa` y encargado con acceso.

---

## 4.2 Carga, revisión y publicación de una propiedad

**Participan:** quien carga (cualquier perfil del equipo), quien envía (encargado o vendedor) y encargado.
**Módulos:** [3.5](03-modulos.md#35-propiedades-y-ofertas), [3.6](03-modulos.md#36-revisión-y-aprobación), [3.9](03-modulos.md#39-ubicación-y-contorno) y [3.10](03-modulos.md#310-fotos).

1. Se carga la propiedad, se abre su oferta y se completa el borrador: precio, superficie, textos, ubicación y fotos. Nada de esto es público.
2. El encargado confirma en el borrador que el propietario autorizó la difusión, con constancia y fecha.
3. Un encargado o un vendedor lo envía a revisión. Con faltantes no se envía, y el sistema dice cuáles son. Una vez enviado, el contenido queda congelado.
4. El encargado ve la ficha tal como saldría y decide. Al aprobar se vuelven a controlar los faltantes, el permiso y las fotos.
5. Si la oferta ya estaba publicada, el público sigue viendo la versión anterior hasta que se aprueba la nueva.

```mermaid
flowchart TB
    subgraph U["Usuario"]
        U1(["Tiene una propiedad para ofrecer"])
        U2["Carga propiedad, oferta y borrador"]
        U3["Carga ubicación y fotos"]
        U4["Encargado: registra el permiso del propietario"]
        U5["Encargado o vendedor: envía"]
        U6{"Encargado: ¿aprueba?"}
        U7["Corrige lo señalado"]
    end
    subgraph F["Frontend"]
        F1["Editor de la propiedad"]
        F2["Muestra lo que falta"]
        F3["Vista previa, igual a la ficha"]
        F4["Muestra el motivo"]
    end
    subgraph B["Backend"]
        B1["Guarda el borrador<br/>E02_02, E02_04, E02_08"]
        B2["Guarda ubicación y permiso<br/>E03_02, E03_03, E02_10"]
        B3{"¿Hay faltantes?<br/>RN-54"}
        B4["Revisión en_revision<br/>E02_12 enviar"]
        B5{"¿Faltantes, permiso<br/>y fotos en orden?"}
        B6["Rechaza la revisión con motivo"]
        B7["La nueva es la pública<br/>la anterior queda sustituida"]
        B8{"¿Estaba oculta?"}
    end
    subgraph X["Servicios externos"]
        X1["Almacén: original y copia de cada foto"]
    end
    Z1(["Fin: publicada"])
    Z2(["Fin: aprobada, sigue oculta"])

    U1 --> U2 --> F1 --> B1 --> U3
    U3 --> B2
    U3 --> X1
    X1 --> U4
    B2 --> U4 --> U5 --> B3
    B3 -->|Sí, 422| F2 --> U7 --> F1
    B3 -->|No| B4 --> F3 --> U6
    U6 -->|No| B6 --> F4 --> U7
    U6 -->|Sí| B5
    B5 -->|No, 422| F2
    B5 -->|Sí| B7 --> B8
    B8 -->|No| Z1
    B8 -->|Sí| Z2
```

*Figura 22. Carga, revisión y publicación de una propiedad.*

| Situación | Tratamiento |
|---|---|
| Dos personas editan el mismo borrador | La segunda recibe 409 y vuelve a abrirlo (RN-04) |
| Se cambia el contenido después de registrar el permiso | El permiso deja de valer y hay que confirmarlo de nuevo. Lo hace la base con un disparador |
| El propietario no autorizó | El permiso queda `bloqueada` y no se cambia. Se reemplaza el borrador por otro (RN-58) |
| Falla la regla RN08 | No se envía ni se aprueba: 503 (RN-63). Ocultar y retirar siguen funcionando (RN-73) |
| Es departamento, local o loteo | Se registra, pero no se publica (`tipo_fuera_piloto`) |
| Al aprobar aparece un faltante | La revisión sigue enviada. El encargado la rechaza para que vuelva a editarse |

**Estados finales:** oferta `publicada`; oferta `oculta` con contenido nuevo aprobado; revisión `rechazada`, con su motivo a la vista.

---

## 4.3 Respuesta a una consulta desde el teléfono

**Participan:** encargado o vendedor. El interesado queda fuera del sistema.
**Módulo:** [3.12](03-modulos.md#312-respuesta-a-consultas).

Es la tarea que dio origen al proyecto: contestar rápido sin mandar un dato viejo.

1. Quien atiende busca la propiedad y toca «Preparar».
2. El sistema arma el texto y el enlace con lo publicado en ese momento. Valen 30 minutos.
3. La persona lo lee, agrega un saludo si quiere y toca «Copiar». El saludo se suma en el navegador: no se envía ni se guarda (RN-130).
4. Antes de habilitar la copia, el sistema vuelve a comprobar todo. Si algo cambió, no entrega nada.
5. La persona pega el texto en WhatsApp o donde quiera, o lo comparte desde el menú del teléfono. **El sistema no envía mensajes.**

```mermaid
sequenceDiagram
    actor V as Encargado o vendedor
    participant W as Frontend
    participant B as Backend
    participant T as WhatsApp u otra aplicación (externo)

    V->>W: Elige la propiedad y toca «Preparar»
    W->>B: E04_04 Preparar, con la versión comercial
    alt No está publicada y disponible
        B-->>W: 422 oferta_no_elegible
        W-->>V: Avisa que no se ofrece
    else Cambió desde que se abrió
        B-->>W: 409
        W-->>V: Pide preparar de nuevo
    else Vigente
        B->>B: Arma texto y enlace, guarda la preparación por 30 minutos
        B-->>W: 201 con texto, enlace y vencimiento
        W-->>V: Muestra lo que se va a copiar
        alt Cancela
            V->>W: Cancelar
            W->>B: E04_06 cancelar
            B-->>W: 200 sin texto
            Note over V,B: Fin: cancelada
        else Copia
            V->>W: Agrega un saludo y toca «Copiar»
            W->>B: E04_06 copiar
            B->>B: Comprueba plazo, precio, contenido, disponibilidad y permiso
            alt Algo cambió o venció
                B-->>W: 409
                W-->>V: No copia nada y ofrece preparar otra
            else Sigue vigente
                B-->>W: 200 con el texto
                W->>W: Suma el saludo y copia
                V->>T: Pega o comparte el mensaje
                Note over V,T: Fin: habilitada. El envío ocurre fuera del sistema
            end
        end
    end
```

*Figura 23. Respuesta a una consulta desde el teléfono.*

| Situación | Tratamiento |
|---|---|
| Se corta la conexión al copiar | La web repite con la misma clave y entrega solo lo que la API vuelva a validar. Con 401, 409 o 429 la API ya contestó: no se repite |
| La propiedad se reserva entre preparar y copiar | La respuesta caduca y no se entrega (RN-126) |
| Otra persona del equipo abre esa preparación | 404: solo la usa quien la preparó (RN-129) |
| Ya se copió y después cambió el precio | Lo pegado no se puede recuperar. El enlace muestra siempre el dato actual |

**Estados finales:** `habilitada`, `cancelada` o `caducada`. La caducidad se calcula al leer: no se escribe en la base.

---

## 4.4 Reserva, cierre y nueva oferta

**Participan:** encargado y vendedor.
**Módulo:** [3.8](03-modulos.md#38-reservas-ventas-y-alquileres).

1. Con una seña o un acuerdo, el encargado o el vendedor reserva. Desde ese momento la propiedad no se ofrece: sale del catálogo y no se pueden preparar respuestas.
2. Si el negocio se cae, el encargado libera la reserva con motivo. Si se concreta, registra la venta o el alquiler. También puede cerrar sin reserva previa.
3. En una venta puede cargar el importe, que es privado. Lo ve solo el encargado, y puede completarlo o corregirlo después.
4. Una propiedad vendida, alquilada o retirada se puede volver a ofrecer con otra referencia. La oferta nueva empieza en borrador, con el precio pendiente y sin permiso de difusión.

El sistema no cobra señas ni pagos: solo deja constancia.

```mermaid
flowchart TB
    subgraph U["Usuario"]
        U1(["Hay un acuerdo con un interesado"])
        U2["Encargado o vendedor: reserva y confirma"]
        U3{"Encargado: ¿se concretó?"}
        U4["Encargado: escribe el motivo"]
        U5["Encargado: tipo y fecha de cierre"]
        U6{"¿Vuelve a ofrecerse?"}
        U7["Encargado: referencia nueva"]
        U8["Encargado: carga el importe, opcional"]
    end
    subgraph F["Frontend"]
        F1["Muestra las acciones que admite el estado"]
        F2["Explica por qué no se pudo"]
    end
    subgraph B["Backend"]
        B1{"¿Publicada, disponible<br/>y sin reserva activa?"}
        B2["Reserva activa y oferta reservada<br/>E05_02"]
        B3["Reserva liberada y oferta disponible<br/>E05_03"]
        B4{"¿Coinciden tipo<br/>y fecha?"}
        B5["Cierre registrado<br/>reserva consumida, E05_04"]
        B6{"¿Es una venta?"}
        B7["Importe privado, con versiones<br/>E05_07"]
        B8["Oferta nueva en borrador<br/>E05_08"]
    end
    Z1(["Fin: disponible otra vez"])
    Z2(["Fin: vendida o alquilada"])
    Z3(["Sigue en el proceso 4.2"])

    U1 --> F1 --> U2 --> B1
    B1 -->|No, 422 o 409| F2
    B1 -->|Sí| B2 --> U3
    U3 -->|No| U4 --> B3 --> Z1
    U3 -->|Sí| U5 --> B4
    F1 -->|Cierre directo| U5
    B4 -->|No, 422| F2
    B4 -->|Sí| B5 --> B6
    B6 -->|Sí| U8 --> B7 --> U6
    B6 -->|No| U6
    U6 -->|No| Z2
    U6 -->|Sí| U7 --> B8 --> Z3
```

*Figura 24. Reserva, cierre y nueva oferta.*

| Situación | Tratamiento |
|---|---|
| Dos personas reservan a la vez | Entra una sola. Además del control de la API, la base lo impide con un índice único (RN-76) |
| Se intenta cerrar una venta como alquiler | 422 `tipo` (RN-79) |
| Se quiere retirar con una reserva activa | 422 `reserva_activa`: primero se libera o se cierra (RN-71) |
| La oferta estaba oculta | Liberar o cerrar no la vuelve a mostrar (RN-84) |
| El importe se cargó mal | Se corrige con motivo; el valor anterior se conserva (RN-83) |
| Había avisos en otros sitios | Reservar y cerrar abren bajas pendientes: sigue en [4.6](#46-baja-y-su-confirmación-en-canales-externos) |

**Estados finales:** `disponible`, `vendida` o `alquilada`; o una oferta nueva en borrador.

---

## 4.5 Carga y autorización de una foto

**Participan:** quien carga (cualquier perfil) y encargado.
**Módulos:** [3.10](03-modulos.md#310-fotos) y [3.14](03-modulos.md#314-tareas-en-segundo-plano).

1. Se elige una foto JPEG o PNG de hasta 10 MiB. La web la pasa a la API con la sesión de la persona.
2. La API reconoce el formato por el contenido, guarda el original en el almacén y después registra la foto junto con la tarea de preparar su copia.
3. El trabajador arma otra imagen a partir de los píxeles, sin metadatos. Así no viaja, por ejemplo, la ubicación que guarda el teléfono.
4. El encargado revisa la copia y la autoriza con constancia. Recién ahí se puede sumar a la ficha y ordenar.
5. La foto se hace pública cuando se aprueba la revisión que la incluye.

```mermaid
sequenceDiagram
    actor P as Quien carga
    actor E as Encargado
    participant W as Frontend
    participant A as Backend: API y base
    participant T as Backend: trabajador
    participant S as Almacén privado (servicio)

    P->>W: Elige la foto
    W->>A: E07_01 Cargar foto
    alt Formato, tamaño o revisión no admitidos
        A-->>W: 415, 413 o 422
        W-->>P: Explica el motivo
    else Admitida
        A->>S: Guarda el original
        alt El almacén no responde
            A-->>W: 503, sin registro
            Note over P,A: Se repite con la misma clave
        else Guardado
            A->>A: Registra foto, comando y tarea juntos
            A-->>W: 201 pendiente
        end
    end

    loop Hasta 5 intentos
        T->>A: Toma la tarea por 120 segundos
        T->>S: Lee el original
        T->>T: Rearma la imagen sin metadatos
        T->>S: Guarda la copia
        T->>A: Confirma
    end
    alt La copia quedó bien
        A->>A: Foto lista
    else La imagen no se puede leer
        A->>A: Foto fallida
        Note over P,A: Fin: fallida. Hay que subir otra
    else Se agotaron los intentos
        A->>A: Tarea en revision
        Note over T,A: La resuelve quien opera el servidor, ver 8.5
    else La revocaron mientras tanto
        T->>S: Borra la copia
        Note over T,A: Fin: revocada
    end

    E->>W: Revisa la copia
    alt Autoriza con constancia
        W->>A: E07_05 autorizar
        A-->>W: 200 autorizada
        E->>W: La suma a la ficha y la ordena
        W->>A: E02_08 Guardar borrador con las fotos
        Note over E,A: Fin: autorizada. Sale al público con el proceso 4.2
    else Revoca con constancia
        W->>A: E07_05 revocar
        A->>A: La saca de todas las revisiones, también de la publicada
        Note over E,A: Fin: revocada. Es definitivo
    end
```

*Figura 25. Carga y autorización de una foto.*

| Situación | Tratamiento |
|---|---|
| La carga se cortó después de guardar el original | Queda un archivo sin registro que nadie puede ver. Aparece en el comando `fotos` de [8.5](08-instalacion-y-operacion.md#85-errores-comunes) |
| El trabajador se detuvo a mitad de camino | Al vencer los 120 segundos otro intento la retoma. El anterior ya no puede confirmar (RN-142) |
| La propiedad se retiró o se cerró | No admite más fotos (`oferta_cerrada`) |
| Se revoca la portada | La foto siguiente pasa a ser la primera (RN-106) |

**Estados finales:** `autorizado`, `fallido` o `revocado`.

---

## 4.6 Baja y su confirmación en canales externos

**Participan:** encargado, y titular o suplente de cada canal.
**Módulos:** [3.7](03-modulos.md#37-visibilidad) y [3.13](03-modulos.md#313-canales-externos).

InmoRural corta lo suyo en el momento, pero no se conecta con los portales ni las redes. Este proceso evita que un aviso viejo siga dando vueltas en otro sitio.

1. La propiedad deja de ofrecerse: se oculta, se protege su ubicación, se retira, se reserva o se cierra.
2. La ficha, el catálogo y las fotos dejan de mostrarla desde el pedido siguiente. Las respuestas preparadas caducan.
3. En «Canales» aparece una baja pendiente por cada canal que ya existía, con su vencimiento: 24 horas, salvo que el canal tenga otro plazo.
4. El titular o el suplente baja el aviso en el sitio, lo comprueba y escribe qué vio.
5. Cada canal se confirma por separado.

```mermaid
flowchart TB
    subgraph U["Usuario"]
        U1(["Hay que dejar de ofrecer la propiedad"])
        U2["Encargado: oculta, protege, retira o cierra<br/>Encargado o vendedor: reserva"]
        U3["Titular o suplente: abre «Canales»"]
        U4{"¿Estaba publicada<br/>en ese sitio?"}
        U5{"¿La pudo bajar?"}
        U6["Escribe la constancia: retirada"]
        U7["Escribe la constancia: no_publicada"]
        U8["Encargado: asigna a otra persona"]
    end
    subgraph F["Frontend"]
        F1["Lista las pendientes, primero las que vencen antes"]
        F2["Marca la baja como vencida"]
    end
    subgraph B["Backend"]
        B1{"¿El estado lo admite?"}
        B2["Corta ficha, catálogo, fotos y respuestas"]
        B3["Calcula las bajas de cada canal<br/>E09_02"]
        B4{"¿Canal con titular<br/>y suplente activos?"}
        B5["Guarda la constancia<br/>E09_05"]
        B6{"¿Quedan canales?"}
    end
    subgraph X["Servicios externos"]
        X1["Portal o red social: se baja el aviso a mano"]
    end
    Z0(["Fin: sin cambios, 422"])
    Z1(["Fin: baja confirmada en todos"])
    Z2(["Sigue pendiente"])

    U1 --> U2 --> B1
    B1 -->|No| Z0
    B1 -->|Sí| B2 --> B3 --> F1 --> U3 --> B4
    B4 -->|No, bloqueado| U8 --> U3
    B4 -->|Sí| U4
    U4 -->|No| U7 --> B5
    U4 -->|Sí| X1 --> U5
    U5 -->|Sí| U6 --> B5
    U5 -->|No| Z2
    Z2 -->|Pasó el plazo| F2 --> U3
    B5 --> B6
    B6 -->|Sí| U3
    B6 -->|No| Z1
```

*Figura 26. Baja y su confirmación en canales externos.*

| Situación | Tratamiento |
|---|---|
| La reserva se cae antes de confirmar | La propiedad vuelve a ofrecerse y la baja deja de estar pendiente. Otra reserva pide una baja nueva |
| Venció el plazo | El sistema no avisa: solo se ve en «Canales» |
| El encargado quiere confirmar por otro | 403, salvo que sea titular o suplente de ese canal (RN-137) |
| El aviso es anterior al alta del canal | El sistema no lo controla: se revisa a mano, según la [guía de canales](../operacion/canales.md#preparar-un-canal) |
| La propiedad se retiró | Es definitivo. Su enlace avisa que ya no está publicada (410) |

**Estados finales:** baja confirmada como `retirada` o `no_publicada` en cada canal, o pendiente. Una baja pendiente no se guarda: se calcula cada vez (RN-136).

---

## 4.7 Restauración y reapertura

**Participan:** operador del servidor, administrador de la plataforma y encargados.
**Módulo:** [3.15](03-modulos.md#315-reapertura-después-de-una-restauración). **Pasos exactos:** [recuperación total](../../infra/recuperacion/README.md).

El riesgo de restaurar es publicar de nuevo algo que ya se había dado de baja después de la última copia. Por eso el sistema vuelve con lo público cerrado y no abre hasta que cada inmobiliaria confirma su lista.

1. El operador restaura la base y las fotos en un proyecto aparte, con lo público cerrado y sin trabajador.
2. El sistema escribe una lista por inmobiliaria: accesos, ofertas, fotos y ubicaciones exactas. Para cada elemento, el encargado decide «sigue» o «baja», y anota quién y cuándo.
3. Al abrir el panel se suspenden primero los accesos marcados como baja. Lo público sigue cerrado.
4. Los encargados cargan en el panel las bajas que la copia no tenía.
5. El operador pide reabrir. Si falta algo, el sistema dice qué y **no se puede forzar**.

```mermaid
flowchart TB
    subgraph U["Usuario"]
        U1(["Se perdió el servidor o la base"])
        U2["Operador: ejecuta recuperar.sh"]
        U3["Encargados: deciden sigue o baja<br/>Administrador: decide las inmobiliarias"]
        U4["Operador: ejecuta panel.sh"]
        U5["Encargados: cargan las bajas"]
        U6["Operador: ejecuta reabrir.sh"]
    end
    subgraph F["Frontend"]
        F1["Lo público responde 503"]
        F2["Panel habilitado"]
        F3["Sitio completo"]
    end
    subgraph B["Backend"]
        B1["Restaura base y fotos, con lo público cerrado"]
        B2["Escribe las listas"]
        B3{"¿Queda algún encargado<br/>en cada inmobiliaria activa?"}
        B4["Suspende los accesos marcados"]
        B5{"¿Todo decidido, cargado<br/>y con sus fotos?"}
        B6["Abre lo público y escribe el acta"]
    end
    subgraph X["Servicios externos"]
        X1["Destino de respaldos: base y fotos cifradas"]
        X2["Destino nuevo y claves de Clerk"]
    end
    Z0(["Fin: no hay copia completa"])
    Z1(["Fin: reabierto, con acta"])

    U1 --> U2 --> X1
    X1 -->|Sin copia completa| Z0
    X1 -->|Con copia| B1 --> F1
    B1 --> B2 --> U3 --> X2 --> U4 --> B3
    B3 -->|No| U3
    B3 -->|Sí| B4 --> F2 --> U5 --> U6 --> B5
    B5 -->|No: dice qué falta| U5
    B5 -->|Sí| B6 --> F3 --> Z1
```

*Figura 27. Restauración y reapertura.*

| Mensaje al reabrir | Qué significa |
|---|---|
| `falta decidir` o `falta quién` | Hay elementos sin completar en la lista |
| `se anotó como baja y todavía no se cargó` | Falta hacer esa baja en el panel |
| `cambió después de confirmarlo` | La decisión ya no vale: se vuelve a pedir la lista y se confirma (RN-148) |
| `no estaba en la lista` | Apareció algo nuevo: se vuelve a pedir la lista y se confirma |
| `falta en el almacén la foto` | La copia no la trajo. Se revoca y se carga de nuevo (RN-150) |

Las listas llevan nombres de personas. Se guardan fuera del repositorio y se borran al terminar.

**Estados finales:** sitio reabierto con su acta, o cerrado hasta resolver lo que falta. Los límites aprobados son 15 minutos de pérdida y 4 horas de recuperación en horario de atención. Falta medirlos en el servidor definitivo.

[Índice](README.md) · Anterior: [3. Módulos y funcionalidades](03-modulos.md) · Siguiente: [5. Modelo de datos](05-modelo-de-datos.md)
