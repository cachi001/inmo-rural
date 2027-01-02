# 6. Requerimientos e Historias de Usuario (HU)

[Índice](README.md) · Anterior: [5. Modelo de datos](05-modelo-de-datos.md) · Siguiente: [7. Plan de pruebas](07-plan-de-pruebas.md)

Las 46 historias describen lo que el sistema **ya hace**. Se redactaron a partir del código y del contrato, así que ninguna es un pedido futuro.

**Cómo leerlas**

- Se agrupan por los módulos de la [sección 3](03-modulos.md). Cada una indica sus operaciones y sus reglas `RN-xx`.
- Los criterios están en Gherkin en español (`# language: es`). Cada historia tiene al menos un caso feliz y uno de error.
- **`HU-001` y `HU01` no son lo mismo.** Con guion es la numeración de este manual. Sin guion, la del [documento funcional original](../../Definitiva/01-Funcional.md), que incluye historias postergadas.
- Los casos de prueba de cada historia están en la [sección 7](07-plan-de-pruebas.md).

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
    x-axis ["6.1 Reglas comunes", "6.2 Sesión y primer ingreso", "6.3 Alta de inmobiliarias", "6.4 Inmobiliaria y equipo", "6.5 Propiedades y ofertas", "6.6 Revisión y aprobación", "6.7 Visibilidad", "6.8 Reservas, ventas y alquileres", "6.9 Ubicación y contorno", "6.10 Fotos", "6.11 Catálogo, ficha y 3D", "6.12 Respuesta a consultas", "6.13 Canales externos", "6.14 Tareas en segundo plano", "6.15 Reapertura"]
    y-axis "Historias" 0 --> 6
    bar [2, 2, 5, 4, 4, 6, 3, 5, 3, 3, 3, 2, 2, 1, 1]
```

*Figura 38. Historias de usuario por módulo.*

```mermaid
flowchart LR
    M["Módulo<br/>sección 3"] --> R["Reglas RN"]
    M --> O["Operaciones E0x_xx"]
    R --> H["Historias HU<br/>sección 6"]
    O --> H
    H --> E["Escenarios Gherkin"]
    H --> C["Casos CP<br/>sección 7"]
    C --> P["Prueba del repositorio"]
```

*Figura 39. Cómo se conectan las secciones del manual.*

## Criterios de aceptación adicionales

Para el vendedor, continuar sin editar debe conservar el pedido y la versión del borrador. Ante una subida incierta se comprueba la recepción antes de repetirla. El encargado debe distinguir entre quitar una foto de una ficha y revocarla en todas las que la usan.

Al responder, la selección queda fija durante la copia y se revalida la disponibilidad en cada intento. El precio por hectárea se conserva si el total no llega al centavo. En ese caso, la candidata omite el total sin reclamar datos que ya existen. Estos criterios se agregan a las historias originales y se comprueban en el PR 69.

En el catálogo del PR 71, la persona puede volver a la lista sin perder sus filtros. Si la propiedad dejó de estar disponible, la consulta debe detenerse antes de compartir datos desactualizados. [Consultar versiones](../actualizacion/versiones.md).

[Comparar versiones y fuentes](../actualizacion/versiones.md) · [Guía de carga](../actualizacion/carga.md)

## Requerimientos no funcionales

Los que el código hace cumplir o el equipo aprobó.

| Tema | Requerimiento | Origen |
|---|---|---|
| Separación | Ninguna inmobiliaria accede a datos de otra, ni puede saber si existen | RN-06 y [5.3](05-modelo-de-datos.md#53-seguridad-por-fila) |
| Lecturas | Percentil 95 hasta 800 ms (provisorio) | [13 Infraestructura](../../knowledge-base/13_infraestructura_y_operacion.md) |
| Escrituras | Percentil 95 hasta 1,5 s (provisorio) | [13 Infraestructura](../../knowledge-base/13_infraestructura_y_operacion.md) |
| Ficha pública | Visible en un teléfono con 4G en hasta 3 s (provisorio) | [13 Infraestructura](../../knowledge-base/13_infraestructura_y_operacion.md) |
| Carga | 2 inmobiliarias y 20 usuarios simultáneos, con menos del 1 % de errores (provisorio) | [13 Infraestructura](../../knowledge-base/13_infraestructura_y_operacion.md) |
| Reparto | Una inmobiliaria con mucho uso no frena a otra | RN-07 |
| Recuperación | Hasta 15 minutos de pérdida y 4 horas de recuperación | [D08](../../knowledge-base/09_decisiones_y_supuestos.md#d08-pérdida-y-caída-aceptables) |
| Privacidad | Sin datos personales en registros, métricas ni trazas | [AGENTS.md](../../AGENTS.md) |

---

## 6.1 Reglas comunes a todos los módulos

Módulo [3.1](03-modulos.md#31-reglas-comunes-a-todos-los-módulos).

### HU-001 · Repetir un pedido sin duplicarlo

*Como* **persona del equipo** *quiero* reintentar un guardado cuando se corta la conexión *para* no cargar dos veces lo mismo ni quedarme con la duda.

**Operaciones:** ET_01 · **Reglas:** RN-01, RN-02, RN-03

```gherkin
# language: es
Escenario: Repetir después de un corte
  Dado que envié un guardado y no llegó la respuesta
  Cuando lo repito con la misma clave y el mismo contenido
  Entonces recibo el resultado original
  Y el cambio existe una sola vez

Escenario: Reusar la clave para otra cosa
  Dado que una clave ya se usó para un guardado
  Cuando envío otro contenido con esa clave
  Entonces recibo 409 y no se guarda nada

Escenario: Consultar el resultado de otra persona
  Dado una clave que usó otra persona de mi inmobiliaria
  Cuando consulto qué pasó con ella
  Entonces recibo 404
```

### HU-002 · No pisar el trabajo de otro

*Como* **persona del equipo** *quiero* enterarme si alguien cambió el dato mientras yo lo editaba *para* no borrar su trabajo sin querer.

**Operaciones:** — · **Reglas:** RN-04

```gherkin
# language: es
Escenario: Guardar sobre la versión vigente
  Dado que abrí la versión 3 y nadie la cambió
  Cuando guardo indicando la versión 3
  Entonces el cambio se guarda como versión 4

Escenario: Guardar sobre una versión vieja
  Dado que abrí la versión 3 y otra persona guardó la 4
  Cuando guardo indicando la versión 3
  Entonces recibo 409
  Y el cambio de la otra persona se conserva
```

## 6.2 Sesión y primer ingreso

Módulo [3.2](03-modulos.md#32-sesión-y-primer-ingreso).

### HU-003 · Ingresar y ver mis inmobiliarias

*Como* **persona con cuenta** *quiero* ingresar y ver en qué inmobiliarias trabajo y con qué perfil *para* entrar directo a la que necesito.

**Operaciones:** E01_01 · **Reglas:** RN-09, RN-10

```gherkin
# language: es
Escenario: Trabajar en dos inmobiliarias
  Dado que tengo un vínculo activo en dos inmobiliarias activas
  Cuando ingreso
  Entonces veo las dos, cada una con mi perfil

Escenario: Cuenta sin persona registrada
  Dado que tengo una cuenta de Clerk que nadie registró
  Cuando ingreso
  Entonces recibo 403
  Y el sistema no crea ningún registro
```

### HU-004 · Elegir mi contraseña definitiva

*Como* **persona recién sumada** *quiero* reemplazar la contraseña temporal por una propia *para* que nadie más conozca mi acceso.

**Operaciones:** E01_20 · **Reglas:** RN-11, RN-12, RN-13, RN-14, RN-15, RN-16, RN-17

```gherkin
# language: es
Escenario: Elegir una contraseña válida
  Dado que ingresé con la temporal y confirmé mi correo
  Cuando elijo otra contraseña de 15 a 72 caracteres
  Entonces el cambio se confirma con 204
  Y la temporal deja de servir

Escenario: Correo sin confirmar
  Dado que ingresé con la temporal y no confirmé mi correo
  Cuando intento elegir la definitiva
  Entonces recibo 403 y la temporal sigue pendiente

Escenario: Repetir la temporal
  Dado que mi contraseña temporal está vigente
  Cuando elijo la misma como definitiva
  Entonces recibo 422
```

## 6.3 Alta y administración de inmobiliarias

Módulo [3.3](03-modulos.md#33-alta-y-administración-de-inmobiliarias).

### HU-005 · Pedir el alta de mi inmobiliaria

*Como* **dueño de una inmobiliaria sin cuenta** *quiero* pedir que la sumen *para* empezar a publicar.

**Operaciones:** E01_14 · **Reglas:** RN-18, RN-19, RN-20, RN-21

```gherkin
# language: es
Escenario: Solicitud completa
  Dado que completé los datos obligatorios
  Cuando envío la solicitud
  Entonces veo que fue recibida
  Y queda pendiente para la administración

Escenario: Correo que ya tiene una solicitud
  Dado que mi correo ya tiene una solicitud pendiente
  Cuando envío otra
  Entonces veo el mismo mensaje de recibida
  Y no se crea una segunda solicitud

Escenario: Localidad de otra provincia
  Dado que elegí una localidad que no es de la provincia indicada
  Cuando envío la solicitud
  Entonces recibo 400 con el campo localidad_id
```

### HU-006 · Resolver una solicitud de alta

*Como* **administrador de la plataforma** *quiero* aprobar o rechazar cada solicitud *para* sumar solo inmobiliarias que corresponden.

**Operaciones:** E01_15, E01_16 · **Reglas:** RN-21, RN-22, RN-23, RN-24, RN-25, RN-26

```gherkin
# language: es
Escenario: Aprobar
  Dado una solicitud pendiente y una dirección web libre
  Cuando la apruebo con esa dirección
  Entonces se crean la inmobiliaria activa y su encargado
  Y veo la contraseña temporal una sola vez

Escenario: Dirección web ocupada
  Dado una solicitud pendiente y una dirección que usa otra inmobiliaria
  Cuando la apruebo con esa dirección
  Entonces recibo 409 con el campo slug
  Y no se crea ninguna cuenta

Escenario: Rechazar sin motivo
  Dado una solicitud pendiente
  Cuando la rechazo sin escribir el motivo
  Entonces recibo 400 y sigue pendiente
```

### HU-007 · Registrar una inmobiliaria a mano

*Como* **administrador de la plataforma** *quiero* dar de alta una inmobiliaria sin solicitud previa *para* sumar a quien ya acordó por otro medio.

**Operaciones:** E01_02 · **Reglas:** RN-20, RN-21, RN-25, RN-26, RN-38, RN-39

```gherkin
# language: es
Escenario: Encargado sin cuenta
  Dado un correo que no tiene cuenta
  Cuando registro la inmobiliaria con ese encargado
  Entonces se crea todo junto y veo su contraseña temporal

Escenario: Encargado con cuenta confirmada
  Dado un correo con una cuenta confirmada
  Cuando registro la inmobiliaria con ese encargado
  Entonces queda vinculado sin contraseña nueva

Escenario: Clerk no responde
  Dado que Clerk no está disponible
  Cuando registro la inmobiliaria
  Entonces recibo 503 y no queda nada a medias
```

### HU-008 · Suspender y reactivar una inmobiliaria

*Como* **administrador de la plataforma** *quiero* cortar o devolver el acceso de una inmobiliaria *para* actuar rápido ante un problema.

**Operaciones:** E01_03, E01_17 · **Reglas:** RN-27, RN-28

```gherkin
# language: es
Escenario: Suspender con motivo
  Dado una inmobiliaria activa
  Cuando la suspendo con un motivo
  Entonces su equipo no puede operar y su catálogo deja de verse
  Y las demás siguen igual

Escenario: Reactivar sin encargado
  Dado una inmobiliaria suspendida sin encargado activo
  Cuando la reactivo
  Entonces recibo 422 y sigue suspendida
```

### HU-009 · Reemplazar la contraseña del encargado inicial

*Como* **administrador de la plataforma** *quiero* emitir otra contraseña temporal *para* ayudar al encargado que la perdió.

**Operaciones:** E01_21 · **Reglas:** RN-37, RN-40

```gherkin
# language: es
Escenario: Todavía no la usó
  Dado un encargado inicial que no confirmó su correo ni eligió la suya
  Cuando pido otra contraseña
  Entonces la veo una sola vez y vale 7 días
  Y la anterior deja de servir

Escenario: Ya eligió la suya
  Dado un encargado que ya eligió su contraseña
  Cuando pido otra
  Entonces recibo 409 y su acceso no cambia
```

## 6.4 Inmobiliaria y equipo

Módulo [3.4](03-modulos.md#34-inmobiliaria-y-equipo).

### HU-010 · Mantener los datos de la inmobiliaria

*Como* **encargado** *quiero* editar el nombre, el contacto y los demás datos *para* que las fichas muestren cómo contactarnos.

**Operaciones:** E01_04, E01_05 · **Reglas:** RN-29, RN-30, RN-31

```gherkin
# language: es
Escenario: Cambiar el contacto
  Dado que soy encargado
  Cuando guardo otro WhatsApp
  Entonces las fichas publicadas muestran el nuevo

Escenario: Lo intenta un vendedor
  Dado que soy vendedor
  Cuando intento editar los datos
  Entonces recibo 403

Escenario: Zona horaria inexistente
  Dado que soy encargado
  Cuando guardo una zona horaria que no existe
  Entonces recibo 400 con el campo zona_horaria
```

### HU-011 · Sumar una persona al equipo

*Como* **encargado** *quiero* dar acceso a alguien con un perfil *para* que pueda trabajar con lo que le corresponde.

**Operaciones:** E01_18 · **Reglas:** RN-36, RN-37, RN-38, RN-39, RN-41

```gherkin
# language: es
Escenario: Persona sin cuenta
  Dado un correo sin cuenta
  Cuando la sumo como vendedor
  Entonces queda en el equipo y veo su contraseña temporal una sola vez

Escenario: Persona que ya está
  Dado una persona con un vínculo vigente en mi inmobiliaria
  Cuando la sumo de nuevo
  Entonces recibo 409

Escenario: Cuenta sin confirmar
  Dado un correo con una cuenta sin confirmar que creó otra persona
  Cuando la sumo
  Entonces recibo 422 y no queda vinculada
```

### HU-012 · Cambiar el perfil o el acceso de una persona

*Como* **encargado** *quiero* ver el equipo y cambiar perfiles o accesos *para* que cada uno tenga solo lo que necesita.

**Operaciones:** E01_11, E01_12, E01_13 · **Reglas:** RN-32, RN-33, RN-34, RN-35

```gherkin
# language: es
Escenario: Suspender a un vendedor
  Dado un vendedor activo
  Cuando lo suspendo con un motivo
  Entonces su pedido siguiente se rechaza

Escenario: Quitar al último encargado
  Dado que soy el único encargado activo
  Cuando me cambio a vendedor
  Entonces recibo 422 y sigo siendo encargado

Escenario: Dos encargados se quitan a la vez
  Dado dos encargados activos
  Cuando cada uno revoca al otro en el mismo momento
  Entonces se acepta uno solo de los dos cambios
```

### HU-013 · Reemplazar la contraseña de un integrante

*Como* **encargado** *quiero* emitir otra contraseña temporal *para* ayudar a quien la perdió antes de entrar.

**Operaciones:** E01_19 · **Reglas:** RN-37, RN-40, RN-41

```gherkin
# language: es
Escenario: No terminó su ingreso
  Dado una persona de mi equipo que no usó su contraseña temporal
  Cuando pido otra
  Entonces la veo una sola vez y la anterior deja de servir

Escenario: Confirmó su correo
  Dado una persona que ya confirmó su correo
  Cuando pido otra contraseña
  Entonces recibo 409, porque puede recuperarla sola
```

## 6.5 Propiedades y ofertas

Módulo [3.5](03-modulos.md#35-propiedades-y-ofertas).

### HU-014 · Registrar una propiedad

*Como* **persona del equipo** *quiero* cargar un campo, un lote o una casa con su código *para* tenerla lista para ofrecer.

**Operaciones:** E02_01, E02_02, E02_03 · **Reglas:** RN-42, RN-43

```gherkin
# language: es
Escenario: Cargar un campo
  Dado un código que no usé
  Cuando cargo el campo
  Entonces aparece en la lista de propiedades
Escenario: Código repetido
  Dado una propiedad con el código C-10
  Cuando cargo otra con el mismo código
  Entonces recibo 409 y no se crea

Escenario: Lote sin número
  Dado un loteo cargado
  Cuando cargo un lote en ese loteo sin indicar su número
  Entonces recibo 400
```

### HU-015 · Abrir una oferta

*Como* **persona del equipo** *quiero* abrir una venta o un alquiler sobre una propiedad *para* empezar a preparar su ficha.

**Operaciones:** E02_04 · **Reglas:** RN-44, RN-45, RN-46

```gherkin
# language: es
Escenario: Primera oferta
  Dado una propiedad sin oferta abierta
  Cuando abro una venta con una referencia libre
  Entonces queda en borrador y disponible

Escenario: Ya tiene una abierta
  Dado una propiedad con una oferta abierta
  Cuando abro otra
  Entonces recibo 409

Escenario: Ofrecer un loteo entero
  Dado una propiedad de tipo loteo
  Cuando le abro una oferta
  Entonces recibo 422
```

### HU-016 · Completar el borrador

*Como* **persona del equipo** *quiero* cargar precio, superficies y textos de a poco *para* avanzar aunque falten datos.

**Operaciones:** E02_08, E02_09 · **Reglas:** RN-47, RN-48, RN-50, RN-51

```gherkin
# language: es
Escenario: Guardar con datos pendientes
  Dado un borrador sin precio
  Cuando guardo el título y dejo el precio pendiente
  Entonces se guarda y nada se publica

Escenario: Editar algo publicado
  Dado una oferta publicada
  Cuando guardo otro precio
  Entonces se crea un borrador nuevo
  Y el público sigue viendo el precio anterior

Escenario: Editar mientras está en revisión
  Dado una revisión enviada y sin resolver
  Cuando intento guardar cambios
  Entonces recibo 409
```

### HU-017 · Encontrar una oferta en la cartera

*Como* **persona del equipo** *quiero* filtrar las ofertas por referencia, estado o disponibilidad *para* llegar rápido a la que necesito.

**Operaciones:** E02_05, E02_06 · **Reglas:** RN-06

```gherkin
# language: es
Escenario: Filtrar por estado
  Dado ofertas publicadas y ocultas
  Cuando filtro las ocultas
  Entonces veo solo esas

Escenario: Abrir una de otra inmobiliaria
  Dado el identificador de una oferta ajena
  Cuando la abro desde mi inmobiliaria
  Entonces recibo 404, igual que si no existiera
```

## 6.6 Revisión y aprobación

Módulo [3.6](03-modulos.md#36-revisión-y-aprobación).

### HU-018 · Registrar el permiso del propietario

*Como* **encargado** *quiero* dejar constancia de que el propietario autorizó la difusión *para* no publicar nada sin respaldo.

**Operaciones:** E02_10 · **Reglas:** RN-57, RN-58

```gherkin
# language: es
Escenario: Autorizada
  Dado un borrador completo
  Cuando registro el permiso con constancia y fecha
  Entonces el borrador queda en condiciones de aprobarse

Escenario: Cambia el contenido después
  Dado un borrador con el permiso registrado
  Cuando alguien cambia el precio
  Entonces el permiso deja de valer

Escenario: Fecha futura
  Dado un borrador
  Cuando registro el permiso con fecha de mañana
  Entonces se rechaza y no queda registrado
```

### HU-019 · Ver la ficha antes de publicar

*Como* **persona del equipo** *quiero* ver cómo quedaría la ficha o qué le falta *para* corregir antes de enviarla.

**Operaciones:** E02_11 · **Reglas:** RN-54, RN-55, RN-64

```gherkin
# language: es
Escenario: Ficha completa
  Dado un borrador sin faltantes
  Cuando abro la vista previa
  Entonces veo la ficha igual a como se publicaría

Escenario: Campo sin superficie
  Dado un campo sin superficie ofrecida
  Cuando abro la vista previa
  Entonces veo que falta ofrecida_m2 y no se arma la ficha
```

### HU-020 · Enviar a revisión

*Como* **vendedor** *quiero* enviar un borrador terminado *para* que el encargado lo publique.

**Operaciones:** E02_12 · **Reglas:** RN-52, RN-53, RN-54, RN-63

```gherkin
# language: es
Escenario: Borrador completo
  Dado un borrador sin faltantes
  Cuando lo envío
  Entonces queda en revisión y nadie lo puede editar

Escenario: Con faltantes
  Dado un borrador con el precio pendiente
  Cuando lo envío
  Entonces recibo 422 con precio_pendiente
  Y sigue en borrador

Escenario: Lo envía un colaborador
  Dado que soy colaborador
  Cuando intento enviar
  Entonces recibo 403
```

### HU-021 · Aprobar o rechazar una revisión

*Como* **encargado** *quiero* decidir sobre cada revisión enviada *para* que solo salga lo que controlé.

**Operaciones:** E02_12 · **Reglas:** RN-53, RN-54, RN-56, RN-59, RN-60, RN-61, RN-62

```gherkin
# language: es
Escenario: Aprobar una actualización
  Dado una oferta publicada con una revisión nueva enviada y su permiso registrado
  Cuando la apruebo
  Entonces el público ve el contenido nuevo
  Y la revisión anterior queda sustituida

Escenario: Sin permiso de difusión
  Dado una revisión enviada sin permiso del propietario
  Cuando la apruebo
  Entonces recibo 422 con permiso_difusion

Escenario: Rechazar
  Dado una revisión enviada
  Cuando la rechazo con un motivo
  Entonces vuelve al equipo con el motivo a la vista
  Y lo publicado no cambia
```

### HU-022 · Reemplazar un borrador bloqueado

*Como* **encargado** *quiero* empezar otro borrador cuando el propietario negó el permiso *para* corregirlo sin perder lo cargado.

**Operaciones:** E02_12 · **Reglas:** RN-58, RN-62

```gherkin
# language: es
Escenario: Reemplazar
  Dado un borrador con el permiso bloqueado
  Cuando lo reemplazo con un motivo
  Entonces tengo otro borrador con el mismo contenido y fotos
  Y sin permiso de difusión

Escenario: Cambiar el permiso bloqueado
  Dado un borrador con el permiso bloqueado
  Cuando intento registrarlo como autorizado
  Entonces recibo 422 con difusion_bloqueada
```

### HU-023 · Ver la historia de una oferta

*Como* **persona del equipo** *quiero* ver qué se decidió, quién y cuándo *para* entender cómo llegó a su estado actual.

**Operaciones:** E02_14 · **Reglas:** RN-06

```gherkin
# language: es
Escenario: Consultar la historia
  Dado una oferta enviada, rechazada y después aprobada
  Cuando abro su historia
  Entonces veo las tres decisiones en orden, con sus motivos

Escenario: Oferta ajena
  Dado una oferta de otra inmobiliaria
  Cuando pido su historia
  Entonces recibo 404
```

## 6.7 Visibilidad

Módulo [3.7](03-modulos.md#37-visibilidad).

### HU-024 · Ocultar y volver a mostrar

*Como* **encargado** *quiero* sacar una propiedad de la vista por un tiempo *para* frenar la difusión sin perder lo hecho.

**Operaciones:** E02_13 · **Reglas:** RN-65, RN-66, RN-68, RN-73, RN-74

```gherkin
# language: es
Escenario: Ocultar
  Dado una oferta publicada
  Cuando la oculto con un motivo
  Entonces la ficha, el catálogo y las fotos dejan de mostrarla
  Y las respuestas preparadas caducan

Escenario: Volver a mostrar con datos vencidos
  Dado una oferta oculta cuyo permiso de ubicación venció
  Cuando la muestro
  Entonces recibo 422 y sigue oculta

Escenario: Lo intenta un vendedor
  Dado que soy vendedor
  Cuando intento ocultar
  Entonces recibo 403
```

### HU-025 · Proteger una ubicación

*Como* **encargado** *quiero* cortar de inmediato la difusión de una ubicación exacta *para* cuidar al propietario.

**Operaciones:** E02_13 · **Reglas:** RN-67, RN-69, RN-70

```gherkin
# language: es
Escenario: Proteger una publicada
  Dado una oferta publicada con ubicación exacta
  Cuando protejo su ubicación con un motivo
  Entonces queda oculta

Escenario: Mostrarla sin cambiarla
  Dado una oferta protegida con la misma revisión
  Cuando la muestro
  Entonces recibo 422 con ubicacion_protegida
```

### HU-026 · Retirar una oferta

*Como* **encargado** *quiero* dar de baja una oferta en forma definitiva *para* que no se vuelva a difundir.

**Operaciones:** E02_13 · **Reglas:** RN-71, RN-72

```gherkin
# language: es
Escenario: Retirar
  Dado una oferta sin reserva activa
  Cuando la retiro con un motivo
  Entonces su enlace responde 410 y avisa que ya no está publicada

Escenario: Con una reserva activa
  Dado una oferta reservada
  Cuando la retiro
  Entonces recibo 422 con reserva_activa
```

## 6.8 Reservas, ventas y alquileres

Módulo [3.8](03-modulos.md#38-reservas-ventas-y-alquileres).

### HU-027 · Reservar una propiedad

*Como* **vendedor** *quiero* marcarla como reservada *para* que nadie más la ofrezca.

**Operaciones:** E05_01, E05_02 · **Reglas:** RN-75, RN-76, RN-84

```gherkin
# language: es
Escenario: Reservar una disponible
  Dado una oferta publicada y disponible
  Cuando la reservo y confirmo
  Entonces queda reservada y sale del catálogo

Escenario: Dos personas a la vez
  Dado una oferta disponible
  Cuando dos vendedores la reservan en el mismo momento
  Entonces se guarda una sola reserva

Escenario: Sin confirmar
  Dado una oferta disponible
  Cuando envío la reserva sin la confirmación
  Entonces se rechaza y sigue disponible
```

### HU-028 · Liberar una reserva

*Como* **encargado** *quiero* liberar una reserva que se cayó *para* volver a ofrecer la propiedad.

**Operaciones:** E05_03 · **Reglas:** RN-77, RN-84

```gherkin
# language: es
Escenario: Liberar
  Dado una reserva activa
  Cuando la libero con un motivo
  Entonces la oferta vuelve a estar disponible

Escenario: Estaba oculta
  Dado una oferta oculta y reservada
  Cuando libero la reserva
  Entonces queda disponible y sigue oculta

Escenario: Ya estaba terminada
  Dado una reserva liberada
  Cuando la libero de nuevo
  Entonces recibo 422 con reserva_terminada
```

### HU-029 · Registrar una venta o un alquiler

*Como* **encargado** *quiero* registrar el cierre del negocio *para* que la propiedad deje de ofrecerse.

**Operaciones:** E05_04, E05_05 · **Reglas:** RN-78, RN-79, RN-80, RN-81

```gherkin
# language: es
Escenario: Venta con reserva
  Dado una oferta de venta reservada
  Cuando registro la venta con su fecha
  Entonces queda vendida y la reserva, consumida

Escenario: Tipo equivocado
  Dado una oferta de venta
  Cuando la cierro como alquiler
  Entonces recibo 422 con el campo tipo

Escenario: Fecha futura
  Dado una oferta de venta disponible
  Cuando la cierro con fecha de mañana
  Entonces recibo 422 con el campo fecha
```

### HU-030 · Guardar el importe de una venta

*Como* **encargado** *quiero* anotar por cuánto se vendió y corregirlo *para* tener el dato sin que lo vea el resto.

**Operaciones:** E05_06, E05_07 · **Reglas:** RN-82, RN-83

```gherkin
# language: es
Escenario: Corregir
  Dado una venta con importe cargado
  Cuando guardo otro con un motivo
  Entonces rige el nuevo y el anterior se conserva

Escenario: Lo pide un vendedor
  Dado que soy vendedor
  Cuando pido el importe
  Entonces recibo 403

Escenario: En un alquiler
  Dado una propiedad alquilada
  Cuando cargo un importe
  Entonces recibo 422 con solo_ventas
```

### HU-031 · Volver a ofrecer una propiedad

*Como* **encargado** *quiero* abrir otra oferta sobre algo ya vendido, alquilado o retirado *para* aprovechar lo cargado.

**Operaciones:** E05_08 · **Reglas:** RN-85, RN-86

```gherkin
# language: es
Escenario: Reofertar
  Dado una propiedad alquilada
  Cuando la vuelvo a ofrecer con otra referencia
  Entonces tengo un borrador con su contenido y el precio pendiente
  Y sin permiso de difusión

Escenario: Con la oferta abierta
  Dado una oferta disponible
  Cuando intento volver a ofrecerla
  Entonces recibo 422 con oferta_abierta
```

## 6.9 Ubicación y contorno

Módulo [3.9](03-modulos.md#39-ubicación-y-contorno).

### HU-032 · Mostrar una zona aproximada

*Como* **persona del equipo** *quiero* cargar el punto real y elegir otro para mostrar *para* orientar sin revelar dónde está.

**Operaciones:** E03_01, E03_02 · **Reglas:** RN-87, RN-90, RN-92

```gherkin
# language: es
Escenario: Zona a más de un kilómetro
  Dado un borrador
  Cuando guardo una zona a 1.500 metros del punto real
  Entonces se guarda y el público verá solo la zona

Escenario: Zona demasiado cerca
  Dado un borrador con su punto real
  Cuando guardo una zona a 300 metros
  Entonces recibo 422 con zona_cercana
```

### HU-033 · Mostrar la ubicación exacta con permiso

*Como* **encargado** *quiero* publicar el punto exacto si el propietario lo permite *para* que el interesado pueda llegar.

**Operaciones:** E03_02 · **Reglas:** RN-88, RN-89, RN-91, RN-98, RN-99

```gherkin
# language: es
Escenario: Permiso vigente
  Dado un borrador con la entrada confirmada
  Y el operador del servidor registró el permiso del propietario
  Cuando guardo la ubicación como exacta y se aprueba
  Entonces la ficha muestra el punto

Escenario: Vence el permiso
  Dado una ficha publicada con ubicación exacta
  Cuando vence el permiso del propietario
  Entonces la ficha deja de verse sin que nadie intervenga

Escenario: Sin permiso
  Dado un borrador con ubicación exacta y sin permiso
  Cuando lo envío
  Entonces recibo 422 con permiso_precision
```

### HU-034 · Dibujar el contorno de la parcela

*Como* **persona del equipo** *quiero* dibujar el contorno e indicar de dónde salió *para* mostrar qué se ofrece.

**Operaciones:** E03_03 · **Reglas:** RN-90, RN-93, RN-94, RN-95, RN-96, RN-97

```gherkin
# language: es
Escenario: Guardar un contorno
  Dado un borrador con su lugar cargado
  Cuando dibujo un contorno válido e indico la fuente
  Entonces veo la superficie calculada como referencia
  Y la superficie ofrecida no cambia

Escenario: Contorno que se cruza
  Dado un borrador con su lugar cargado
  Cuando dibujo un contorno cuyos lados se cruzan
  Entonces recibo 422 con contorno_invalido

Escenario: Confirmar la fracción de un lote
  Dado un lote con contorno y el perfil vendedor
  Cuando intento confirmar la fracción
  Entonces recibo 403, porque lo hace el encargado
```

## 6.10 Fotos

Módulo [3.10](03-modulos.md#310-fotos).

### HU-035 · Subir fotos

*Como* **persona del equipo** *quiero* subir fotos desde el teléfono o la computadora *para* ilustrar la ficha.

**Operaciones:** E07_01, E07_02, E07_03, E07_04 · **Reglas:** RN-100, RN-101, RN-102, RN-103, RN-104

```gherkin
# language: es
Escenario: Foto válida
  Dado un borrador
  Cuando subo un JPEG de 4 MiB
  Entonces queda pendiente y, al rato, lista
  Y la copia no conserva los datos del teléfono

Escenario: Archivo disfrazado
  Dado un documento renombrado como foto.jpg
  Cuando lo subo
  Entonces recibo 415

Escenario: Demasiado grande
  Dado una foto de más de 10 MiB
  Cuando la subo
  Entonces recibo 413
```

### HU-036 · Autorizar o revocar una foto

*Como* **encargado** *quiero* decidir qué fotos se pueden usar *para* difundir solo las que tienen permiso.

**Operaciones:** E07_05 · **Reglas:** RN-105, RN-106, RN-107

```gherkin
# language: es
Escenario: Autorizar
  Dado una foto lista
  Cuando la autorizo con constancia
  Entonces se puede sumar a una ficha

Escenario: Revocar una publicada
  Dado una foto que se ve en una ficha publicada
  Cuando la revoco con constancia
  Entonces deja de verse desde el pedido siguiente, también por su enlace directo

Escenario: Lo intenta un colaborador
  Dado que soy colaborador
  Cuando intento autorizar
  Entonces recibo 403
```

### HU-037 · Elegir y ordenar las fotos de la ficha

*Como* **persona del equipo** *quiero* elegir la portada y el orden *para* mostrar primero la mejor.

**Operaciones:** E02_08 · **Reglas:** RN-49, RN-59

```gherkin
# language: es
Escenario: Cambiar la portada
  Dado un borrador con tres fotos autorizadas
  Cuando pongo la tercera en primer lugar
  Entonces pasa a ser la portada

Escenario: Foto sin autorizar
  Dado una foto que nadie autorizó
  Cuando la sumo al borrador
  Entonces recibo 422 con el campo fotos
```

## 6.11 Catálogo, ficha pública y recorrido 3D

Módulo [3.11](03-modulos.md#311-catálogo-ficha-pública-y-recorrido-3d).

### HU-038 · Buscar propiedades

*Como* **visitante** *quiero* filtrar por tipo, zona, superficie y precio, en lista o en mapa *para* encontrar lo que me sirve.

**Operaciones:** E04_01, E04_07 · **Reglas:** RN-108, RN-109, RN-110, RN-111, RN-112, RN-113, RN-114, RN-115, RN-116, RN-117, RN-118

```gherkin
# language: es
Escenario: Campos de más de 50 hectáreas
  Dado campos publicados de 50 y de 80 hectáreas
  Cuando busco los de más de 50
  Entonces veo solo el de 80

Escenario: Precio sin moneda
  Dado el buscador abierto
  Cuando filtro por precio máximo sin elegir la moneda
  Entonces recibo 400 con el campo moneda

Escenario: Inmobiliaria suspendida
  Dado una inmobiliaria suspendida
  Cuando abro su catálogo
  Entonces recibo 404
```

### HU-039 · Abrir la ficha de una propiedad

*Como* **visitante** *quiero* abrir el enlace o el código QR *para* ver los datos vigentes y consultar.

**Operaciones:** E04_02, E04_03 · **Reglas:** RN-74, RN-106, RN-119, RN-120

```gherkin
# language: es
Escenario: Publicada
  Dado una oferta publicada y disponible
  Cuando abro su enlace
  Entonces veo precio, superficie, fotos y contacto

Escenario: Retirada
  Dado un cartel con el QR de una oferta retirada
  Cuando lo escaneo
  Entonces veo que ya no está publicada, sin ningún dato de la oferta

Escenario: El sistema no responde
  Dado que la API no está disponible
  Cuando abro el enlace
  Entonces recibo un aviso con 503, y nunca «no encontrada»
```

### HU-040 · Recorrer el terreno en 3D

*Como* **visitante** *quiero* ver el terreno en relieve *para* hacerme una idea antes de visitarlo.

**Operaciones:** E04_08 · **Reglas:** RN-96, RN-121, RN-122

```gherkin
# language: es
Escenario: Lote con ubicación exacta
  Dado un lote disponible con ubicación exacta y permiso vigente
  Cuando abro su recorrido
  Entonces veo el contorno y los lotes vecinos del loteo

Escenario: Ubicación aproximada
  Dado una oferta con zona aproximada
  Cuando abro su recorrido
  Entonces veo la zona, sin contorno ni vecinos

Escenario: Sin punto público
  Dado una oferta sin punto público
  Cuando abro su recorrido
  Entonces recibo 404
```

## 6.12 Respuesta a consultas

Módulo [3.12](03-modulos.md#312-respuesta-a-consultas).

### HU-041 · Preparar una respuesta

*Como* **vendedor** *quiero* tener un texto y un enlace correctos desde el teléfono *para* contestar rápido y sin errores.

**Operaciones:** E04_04, E04_05 · **Reglas:** RN-123, RN-124, RN-125, RN-129, RN-130, RN-131

```gherkin
# language: es
Escenario: Oferta vigente
  Dado una oferta publicada y disponible
  Cuando preparo la respuesta
  Entonces veo el texto, el enlace y hasta cuándo vale

Escenario: Oferta reservada
  Dado una oferta que otro reservó recién
  Cuando preparo la respuesta
  Entonces recibo 422 con oferta_no_elegible

Escenario: Preparación ajena
  Dado una respuesta que preparó otra persona del equipo
  Cuando intento abrirla
  Entonces recibo 404
```

### HU-042 · Copiar o cancelar la respuesta

*Como* **vendedor** *quiero* que el sistema compruebe todo justo antes de copiar *para* no mandar un precio viejo.

**Operaciones:** E04_06 · **Reglas:** RN-126, RN-127, RN-128

```gherkin
# language: es
Escenario: Sigue vigente
  Dado una respuesta preparada hace 10 minutos
  Cuando la copio
  Entonces tengo el texto y el enlace listos para pegar

Escenario: Cambió el precio
  Dado una respuesta preparada y un precio aprobado después
  Cuando la copio
  Entonces recibo 409, no se copia nada y me ofrece preparar otra

Escenario: Cancelar
  Dado una respuesta preparada
  Cuando la cancelo
  Entonces no recibo el texto y ya no se puede usar
```

## 6.13 Canales externos

Módulo [3.13](03-modulos.md#313-canales-externos).

### HU-043 · Configurar un canal

*Como* **encargado** *quiero* registrar los sitios donde anunciamos y quién se ocupa *para* que ningún aviso quede sin responsable.

**Operaciones:** E09_04 · **Reglas:** RN-132, RN-133, RN-134, RN-135

```gherkin
# language: es
Escenario: Crear un canal
  Dado que no tengo canales
  Cuando cargo un nombre, un titular, un suplente y el plazo
  Entonces el canal queda activo

Escenario: Titular y suplente iguales
  Dado un canal nuevo
  Cuando elijo a la misma persona en los dos lugares
  Entonces recibo 422 con suplente_id

Escenario: Renombrar con bajas pendientes
  Dado un canal con una baja sin confirmar
  Cuando le cambio el nombre
  Entonces recibo 422 con el campo nombre
```

### HU-044 · Confirmar la baja de un aviso

*Como* **titular o suplente de un canal** *quiero* ver qué avisos hay que bajar y dejar constancia *para* que no quede nada viejo dando vueltas.

**Operaciones:** E09_02, E09_05, E09_06 · **Reglas:** RN-136, RN-137, RN-138, RN-139, RN-140

```gherkin
# language: es
Escenario: Confirmar
  Dado una propiedad vendida con un aviso en mi canal
  Cuando confirmo la baja y escribo qué comprobé
  Entonces deja de estar pendiente en ese canal
  Y sigue pendiente en el otro

Escenario: No soy responsable
  Dado que soy encargado y no estoy a cargo del canal
  Cuando confirmo una baja
  Entonces recibo 403

Escenario: Volvió a ofrecerse
  Dado una reserva que se liberó
  Cuando confirmo la baja que había abierto
  Entonces recibo 409
```

## 6.14 Tareas en segundo plano

Módulo [3.14](03-modulos.md#314-tareas-en-segundo-plano).

### HU-045 · Resolver una tarea que quedó a medias

*Como* **operador del servidor** *quiero* ver las tareas que agotaron sus intentos y reintentarlas *para* que ninguna foto quede sin preparar.

**Operaciones:** — · **Reglas:** RN-141, RN-142, RN-143, RN-144, RN-145

```gherkin
# language: es
Escenario: Reintentar
  Dado una tarea en revision cuya causa ya se corrigió
  Cuando la reintento desde la línea de comandos
  Entonces vuelve a la cola con cinco intentos más

Escenario: Se detiene el trabajador
  Dado una tarea en curso
  Cuando el trabajador se corta
  Entonces otro la retoma al vencer los 120 segundos
  Y queda una sola copia de la foto
```

## 6.15 Reapertura después de una restauración

Módulo [3.15](03-modulos.md#315-reapertura-después-de-una-restauración).

### HU-046 · Reabrir sin publicar bajas viejas

*Como* **operador del servidor** *quiero* que lo público siga cerrado hasta confirmar cada baja *para* no volver a mostrar algo dado de baja.

**Operaciones:** — · **Reglas:** RN-146, RN-147, RN-148, RN-149, RN-150

```gherkin
# language: es
Escenario: Todo conciliado
  Dado las listas completas y las bajas cargadas
  Cuando pido reabrir
  Entonces lo público se abre y queda un acta

Escenario: Falta decidir
  Dado una oferta sin decisión en la lista
  Cuando pido reabrir
  Entonces el sistema la nombra y lo público sigue cerrado
```

---

## Trazabilidad

| Historia | Título | Módulo | Operaciones |
|---|---|---|---|
| HU-001 | Repetir un pedido sin duplicarlo | 3.1 | ET_01 |
| HU-002 | No pisar el trabajo de otro | 3.1 | — |
| HU-003 | Ingresar y ver mis inmobiliarias | 3.2 | E01_01 |
| HU-004 | Elegir mi contraseña definitiva | 3.2 | E01_20 |
| HU-005 | Pedir el alta de mi inmobiliaria | 3.3 | E01_14 |
| HU-006 | Resolver una solicitud de alta | 3.3 | E01_15, E01_16 |
| HU-007 | Registrar una inmobiliaria a mano | 3.3 | E01_02 |
| HU-008 | Suspender y reactivar una inmobiliaria | 3.3 | E01_03, E01_17 |
| HU-009 | Reemplazar la contraseña del encargado inicial | 3.3 | E01_21 |
| HU-010 | Mantener los datos de la inmobiliaria | 3.4 | E01_04, E01_05 |
| HU-011 | Sumar una persona al equipo | 3.4 | E01_18 |
| HU-012 | Cambiar el perfil o el acceso de una persona | 3.4 | E01_11, E01_12, E01_13 |
| HU-013 | Reemplazar la contraseña de un integrante | 3.4 | E01_19 |
| HU-014 | Registrar una propiedad | 3.5 | E02_01, E02_02, E02_03 |
| HU-015 | Abrir una oferta | 3.5 | E02_04 |
| HU-016 | Completar el borrador | 3.5 | E02_08, E02_09 |
| HU-017 | Encontrar una oferta en la cartera | 3.5 | E02_05, E02_06 |
| HU-018 | Registrar el permiso del propietario | 3.6 | E02_10 |
| HU-019 | Ver la ficha antes de publicar | 3.6 | E02_11 |
| HU-020 | Enviar a revisión | 3.6 | E02_12 |
| HU-021 | Aprobar o rechazar una revisión | 3.6 | E02_12 |
| HU-022 | Reemplazar un borrador bloqueado | 3.6 | E02_12 |
| HU-023 | Ver la historia de una oferta | 3.6 | E02_14 |
| HU-024 | Ocultar y volver a mostrar | 3.7 | E02_13 |
| HU-025 | Proteger una ubicación | 3.7 | E02_13 |
| HU-026 | Retirar una oferta | 3.7 | E02_13 |
| HU-027 | Reservar una propiedad | 3.8 | E05_01, E05_02 |
| HU-028 | Liberar una reserva | 3.8 | E05_03 |
| HU-029 | Registrar una venta o un alquiler | 3.8 | E05_04, E05_05 |
| HU-030 | Guardar el importe de una venta | 3.8 | E05_06, E05_07 |
| HU-031 | Volver a ofrecer una propiedad | 3.8 | E05_08 |
| HU-032 | Mostrar una zona aproximada | 3.9 | E03_01, E03_02 |
| HU-033 | Mostrar la ubicación exacta con permiso | 3.9 | E03_02 |
| HU-034 | Dibujar el contorno de la parcela | 3.9 | E03_03 |
| HU-035 | Subir fotos | 3.10 | E07_01, E07_02, E07_03, E07_04 |
| HU-036 | Autorizar o revocar una foto | 3.10 | E07_05 |
| HU-037 | Elegir y ordenar las fotos de la ficha | 3.10 | E02_08 |
| HU-038 | Buscar propiedades | 3.11 | E04_01, E04_07 |
| HU-039 | Abrir la ficha de una propiedad | 3.11 | E04_02, E04_03 |
| HU-040 | Recorrer el terreno en 3D | 3.11 | E04_08 |
| HU-041 | Preparar una respuesta | 3.12 | E04_04, E04_05 |
| HU-042 | Copiar o cancelar la respuesta | 3.12 | E04_06 |
| HU-043 | Configurar un canal | 3.13 | E09_04 |
| HU-044 | Confirmar la baja de un aviso | 3.13 | E09_02, E09_05, E09_06 |
| HU-045 | Resolver una tarea que quedó a medias | 3.14 | — |
| HU-046 | Reabrir sin publicar bajas viejas | 3.15 | — |

Las 58 operaciones del contrato están cubiertas.

[Índice](README.md) · Anterior: [5. Modelo de datos](05-modelo-de-datos.md) · Siguiente: [7. Plan de pruebas](07-plan-de-pruebas.md)
