# 7. Plan de Pruebas y QA

[Índice](README.md) · Anterior: [6. Historias de usuario](06-historias-de-usuario.md) · Siguiente: [8. Instalación y operación](08-instalacion-y-operacion.md)

Qué se prueba, con qué y qué falta. Los casos salen de las pruebas que existen en el repositorio y de las historias de la [sección 6](06-historias-de-usuario.md).

---

## Resultados verificados el 2 de enero de 2027

Los ocho controles pasaron en cada rama. El contrato a50c6bd completó 1.618 casos en 11 min 31 s. La aplicación 4121e4c completó 1.731 en 11 min 26 s, con 441 de Python, 342 de web y 948 de PostGIS. Los dos recuentos incluyen casos comunes.

La versión de catálogo 5468e25 superó los ocho controles en 11 min 17 s. Verificar los filtros, el regreso al mapa, la pantalla sin fotos, la consulta con teclado y el retorno del visor 3D con la versión que se decida integrar. [Consultar versiones](../actualizacion/versiones.md).

En el ensayo del PR 69 respondieron 168 consultas durante el cambio y la vuelta. La recuperación se completó en 29 segundos. Queda medir en una réplica equivalente, con personas y dispositivos reales. La matriz de 128 casos y los resultados de diciembre se conservan como referencia histórica.

[Comparar versiones y fuentes](../actualizacion/versiones.md) · [Guía de carga](../actualizacion/carga.md)

## 7.1 Estrategia y herramientas

### Principios

- **La base nunca se simula.** Las pruebas que la usan corren contra PostgreSQL con PostGIS real.
- **Todo se prueba con dos inmobiliarias**, para comprobar que ninguna ve datos de la otra.
- **Los datos son inventados.** Nunca van datos de personas reales.
- **Una versión se acepta por riesgos, no por cantidad de pruebas.** Los riesgos acordados son la separación entre inmobiliarias, los datos privados, las bajas, las reservas y los precios. Están en [casos de aceptación](../../apps/api/pruebas/casos_de_aceptacion.md).

### Niveles

| Nivel | Qué comprueba | Herramienta | Comando |
|---|---|---|---|
| Estilo y tipos | Formato, errores comunes y tipos | Ruff, mypy estricto, ESLint, TypeScript estricto | `bash infra/controles.sh python` y `web` |
| Unitarias, Python | Reglas y cálculos sin base | pytest | `bash infra/controles.sh python` |
| Web | Pantallas, textos y formularios | Vitest | `bash infra/controles.sh web` |
| Contrato | Que la API responda lo que declara OpenAPI | pytest, con 208 casos | Dentro de `python` |
| Integración | API, trabajador, base y almacén reales | pytest, marca `integracion` | `bash infra/pruebas/integral.sh pruebas` |
| Servicios | Arranque, red, caídas y vuelta atrás | Bash y Docker Compose | `bash infra/pruebas/integral.sh servicios` |
| Alertas | Que cada alerta tenga prueba y se dispare | promtool, amtool y simulador | `bash infra/controles.sh alertas` |
| Claves en el código | Que no haya secretos en el repositorio | gitleaks | `bash infra/controles.sh secretos` |
| Respaldos | Copia y restauración completas | Bash y pgBackRest | `bash infra/respaldos/ensayo.sh` |
| Fallas parciales | Qué sigue andando en cada corte | Bash; Playwright solo para el mapa | `bash pruebas/fallas/ensayo.sh` |
| Recuperación | Reapertura después de restaurar | Bash y Python | `bash pruebas/recuperacion/ensayo.sh` |
| Carga | Demoras y colas con una inmobiliaria saturada | Python | Ver [7.3](#73-seguridad-y-carga) |

Los comandos se ejecutan desde la raíz y solo necesitan Docker, salvo la parte `mapa` de las fallas, que usa Node, Chrome y Playwright.

### Qué corre solo

```mermaid
flowchart LR
    PR(["Pull request o cambio<br/>en develop o main"]) --> C["control<br/>python · web · alertas · secretos"]
    PR --> D{"¿Cambió algo más<br/>que documentos?"}
    D -->|Sí| P["plataforma<br/>pruebas · servicios"]
    D -->|Sí| R["respaldos"]
    D -->|No| O(["Se saltean"])
```

*Figura 40. Controles que corren solos.*

Está en [controles.yml](../../.github/workflows/controles.yml). El trabajo de respaldos incluye recuperación aislada. Las pruebas específicas de fallas y carga requieren sus propios guiones.

### Ensayo anterior del 30 de diciembre de 2026

Ejecutado el 2026-12-30 sobre el commit `2c08148`, en un equipo de desarrollo.

| Control | Resultado |
|---|---|
| `python` | Ruff y mypy sin observaciones; 430 pruebas correctas |
| `web` | ESLint y TypeScript sin observaciones; 267 pruebas correctas en 21 archivos |
| `secretos` | Sin hallazgos |
| `integral.sh pruebas` | Correcto: 919 pruebas de integración, datos de ensayo, enlaces de una baja, entrega defectuosa y vuelta atrás |
| `alertas` | Correcto: las 12 alertas se activan en el ensayo. El equipo no tenía `wc` y se usó un reemplazo |
| `integral.sh servicios`, respaldos, fallas, recuperación y carga | No se ejecutaron para este manual |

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
    x-axis ["Integración", "Python", "Web"]
    y-axis "Pruebas correctas" 0 --> 919
    bar [919, 430, 267]
```

*Figura 41. Pruebas correctas en la ejecución de referencia.*

---

## 7.2 Matriz de casos de prueba

128 casos: 46 positivos, 54 negativos y 28 de borde. 123 tienen una prueba automática y 5 son manuales.

- **Tipo:** positiva es el camino esperado; negativa, algo que el sistema tiene que rechazar; de borde, un límite o una coincidencia en el tiempo.
- La [trazabilidad](#trazabilidad) dice qué prueba del repositorio cubre cada caso.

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
    x-axis ["Negativas", "Positivas", "De borde"]
    y-axis "Casos" 0 --> 54
    bar [54, 46, 28]
```

*Figura 42. Casos de prueba por tipo.*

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
    x-axis ["Reglas comunes", "Sesión y primer ingreso", "Alta y administración", "Inmobiliaria y equipo", "Propiedades y ofertas", "Revisión y aprobación", "Visibilidad", "Reservas, ventas y alquileres", "Ubicación y contorno", "Fotos", "Catálogo, ficha y recorrido", "Respuesta a consultas", "Canales externos", "Tareas y recuperación", "Recorridos completos en un navegador"]
    y-axis "Casos" 0 --> 13
    bar [9, 9, 11, 10, 9, 13, 5, 9, 8, 11, 11, 7, 5, 6, 5]
```

*Figura 43. Casos de prueba por tema.*

### Reglas comunes

| Caso | HU | Escenario | Precondiciones | Datos de entrada | Resultado esperado | Tipo |
|---|---|---|---|---|---|---|
| CP-001 | [HU-001](06-historias-de-usuario.md#hu-001--repetir-un-pedido-sin-duplicarlo) | Repetir un guardado con la misma clave | Oferta en borrador | El mismo pedido, dos veces | Un solo cambio y la misma respuesta | Positiva |
| CP-002 | [HU-001](06-historias-de-usuario.md#hu-001--repetir-un-pedido-sin-duplicarlo) | Misma clave con otro contenido | Clave ya usada | Otro cuerpo | 409, sin cambios | Negativa |
| CP-003 | [HU-001](06-historias-de-usuario.md#hu-001--repetir-un-pedido-sin-duplicarlo) | Un pedido que falla no deja rastro | Datos que la base rechaza | Clave nueva | Error y ningún comando guardado | Negativa |
| CP-004 | [HU-002](06-historias-de-usuario.md#hu-002--no-pisar-el-trabajo-de-otro) | Dos ediciones de la misma versión | Dos personas con la versión abierta | La misma `X-Version-Esperada` | Se guarda una; la otra recibe 409 | Negativa |
| CP-005 | [HU-002](06-historias-de-usuario.md#hu-002--no-pisar-el-trabajo-de-otro) | Campo no declarado | — | Cuerpo con un campo de más | 400 y nombra el campo | Negativa |
| CP-006 | [HU-002](06-historias-de-usuario.md#hu-002--no-pisar-el-trabajo-de-otro) | Agencia ajena y agencia inexistente | Vínculo en otra inmobiliaria | Dos identificadores | La misma respuesta 404 | Negativa |
| CP-007 | [HU-002](06-historias-de-usuario.md#hu-002--no-pisar-el-trabajo-de-otro) | Permisos de cada perfil | Dos inmobiliarias y todos los perfiles | Cada operación de la matriz | Coincide con la matriz de permisos | Positiva |
| CP-008 | [HU-002](06-historias-de-usuario.md#hu-002--no-pisar-el-trabajo-de-otro) | Una inmobiliaria satura el servicio | Dos inmobiliarias activas | Pedidos lentos de una | La otra trabaja y la saturada puede dar bajas | Borde |
| CP-009 | [HU-002](06-historias-de-usuario.md#hu-002--no-pisar-el-trabajo-de-otro) | La base no responde | Base caída | Cualquier operación | 503, sin perder lugares | Negativa |

### Sesión y primer ingreso

| Caso | HU | Escenario | Precondiciones | Datos de entrada | Resultado esperado | Tipo |
|---|---|---|---|---|---|---|
| CP-010 | [HU-003](06-historias-de-usuario.md#hu-003--ingresar-y-ver-mis-inmobiliarias) | Ver mis inmobiliarias | Persona con vínculos activos | Sesión válida | Lista con el perfil de cada una | Positiva |
| CP-011 | [HU-003](06-historias-de-usuario.md#hu-003--ingresar-y-ver-mis-inmobiliarias) | Cuenta sin persona registrada | Cuenta de Clerk desconocida | Sesión válida | 403, sin crear registros | Negativa |
| CP-012 | [HU-003](06-historias-de-usuario.md#hu-003--ingresar-y-ver-mis-inmobiliarias) | Token inválido | — | Token de otra firma o vencido | 401 en cualquier ruta | Negativa |
| CP-013 | [HU-003](06-historias-de-usuario.md#hu-003--ingresar-y-ver-mis-inmobiliarias) | Segundo factor activado | `INMORURAL_EXIGIR_SEGUNDO_FACTOR=si` | Sesión sin segundo factor | Se rechaza; apagado, se acepta | Borde |
| CP-014 | [HU-004](06-historias-de-usuario.md#hu-004--elegir-mi-contraseña-definitiva) | Elegir la definitiva | Temporal vigente y correo confirmado | Contraseña de 15 a 72 caracteres | 204 y la temporal deja de servir | Positiva |
| CP-015 | [HU-004](06-historias-de-usuario.md#hu-004--elegir-mi-contraseña-definitiva) | Operar con la temporal pendiente | Contraseña sin cambiar | Cualquier operación | Se rechaza hasta cambiarla | Negativa |
| CP-016 | [HU-004](06-historias-de-usuario.md#hu-004--elegir-mi-contraseña-definitiva) | Correo sin confirmar | Temporal vigente | Contraseña válida | 403 | Negativa |
| CP-017 | [HU-004](06-historias-de-usuario.md#hu-004--elegir-mi-contraseña-definitiva) | Largo fuera de los límites | Temporal vigente | Contraseñas muy corta y muy larga | Se rechaza sin mostrarla | Borde |
| CP-018 | [HU-004](06-historias-de-usuario.md#hu-004--elegir-mi-contraseña-definitiva) | Temporal vencida | Pasaron 7 días | La recuperada y otra distinta | Solo vale la recuperada | Borde |

### Alta y administración

| Caso | HU | Escenario | Precondiciones | Datos de entrada | Resultado esperado | Tipo |
|---|---|---|---|---|---|---|
| CP-019 | [HU-005](06-historias-de-usuario.md#hu-005--pedir-el-alta-de-mi-inmobiliaria) | Solicitud completa | — | Datos obligatorios | Queda pendiente y no crea nada más | Positiva |
| CP-020 | [HU-005](06-historias-de-usuario.md#hu-005--pedir-el-alta-de-mi-inmobiliaria) | Correo repetido | Solicitud pendiente | El mismo correo | La misma respuesta y ninguna solicitud nueva | Negativa |
| CP-021 | [HU-005](06-historias-de-usuario.md#hu-005--pedir-el-alta-de-mi-inmobiliaria) | Demasiadas solicitudes de un origen | — | Más de 5 seguidas desde una dirección | 429 con `Retry-After` | Borde |
| CP-022 | [HU-006](06-historias-de-usuario.md#hu-006--resolver-una-solicitud-de-alta) | Aprobar una solicitud | Pendiente y dirección libre | Dirección confirmada | Inmobiliaria creada con esa dirección | Positiva |
| CP-023 | [HU-006](06-historias-de-usuario.md#hu-006--resolver-una-solicitud-de-alta) | Dos personas la resuelven a la vez | Una pendiente | Dos resoluciones | Vale una sola | Borde |
| CP-024 | [HU-006](06-historias-de-usuario.md#hu-006--resolver-una-solicitud-de-alta) | Dirección reservada | Una pendiente | `panel` como dirección | No se registra ni se aprueba | Negativa |
| CP-025 | [HU-007](06-historias-de-usuario.md#hu-007--registrar-una-inmobiliaria-a-mano) | Alta completa y primer ingreso | — | Datos y encargado sin cuenta | El encargado entra al cambiar la contraseña | Positiva |
| CP-026 | [HU-007](06-historias-de-usuario.md#hu-007--registrar-una-inmobiliaria-a-mano) | Se corta en el medio | Clerk o la base fallan | Un alta válida | No queda nada y se puede repetir | Negativa |
| CP-027 | [HU-008](06-historias-de-usuario.md#hu-008--suspender-y-reactivar-una-inmobiliaria) | Suspender una de dos | Dos inmobiliarias activas | Motivo | Se corta solo esa; reactivar la devuelve | Positiva |
| CP-028 | [HU-008](06-historias-de-usuario.md#hu-008--suspender-y-reactivar-una-inmobiliaria) | Reactivar sin encargado | Suspendida y sin encargado activo | Motivo | 422 | Negativa |
| CP-029 | [HU-009](06-historias-de-usuario.md#hu-009--reemplazar-la-contraseña-del-encargado-inicial) | Reemplazar la contraseña inicial | El encargado no la cambió | — | Contraseña nueva, hasta que elija la suya | Positiva |

### Inmobiliaria y equipo

| Caso | HU | Escenario | Precondiciones | Datos de entrada | Resultado esperado | Tipo |
|---|---|---|---|---|---|---|
| CP-030 | [HU-010](06-historias-de-usuario.md#hu-010--mantener-los-datos-de-la-inmobiliaria) | Editar los datos | Encargado | Nombre y contacto | Cambia todo menos la dirección web | Positiva |
| CP-031 | [HU-010](06-historias-de-usuario.md#hu-010--mantener-los-datos-de-la-inmobiliaria) | Dato inválido | Encargado | Un campo mal escrito | Lo nombra y no guarda nada | Negativa |
| CP-032 | [HU-011](06-historias-de-usuario.md#hu-011--sumar-una-persona-al-equipo) | Persona sin cuenta | Encargado | Correo nuevo y perfil | Vínculo y contraseña temporal | Positiva |
| CP-033 | [HU-011](06-historias-de-usuario.md#hu-011--sumar-una-persona-al-equipo) | Persona que ya está | Vínculo vigente | El mismo correo | 409 | Negativa |
| CP-034 | [HU-011](06-historias-de-usuario.md#hu-011--sumar-una-persona-al-equipo) | Cuenta sin confirmar | Cuenta con el correo sin confirmar | Ese correo | 422, sin vínculo | Negativa |
| CP-035 | [HU-012](06-historias-de-usuario.md#hu-012--cambiar-el-perfil-o-el-acceso-de-una-persona) | El cambio rige enseguida | Persona con sesión abierta | Revocar | Su pedido siguiente se rechaza | Positiva |
| CP-036 | [HU-012](06-historias-de-usuario.md#hu-012--cambiar-el-perfil-o-el-acceso-de-una-persona) | Quitar al último encargado | Un solo encargado | Cambiar su perfil | 422 | Negativa |
| CP-037 | [HU-012](06-historias-de-usuario.md#hu-012--cambiar-el-perfil-o-el-acceso-de-una-persona) | Dos encargados se quitan a la vez | Dos encargados | Dos cambios simultáneos | Queda al menos uno | Borde |
| CP-038 | [HU-013](06-historias-de-usuario.md#hu-013--reemplazar-la-contraseña-de-un-integrante) | Reemplazar una perdida | Persona que no entró | — | Contraseña nueva; la anterior no sirve | Positiva |
| CP-039 | [HU-013](06-historias-de-usuario.md#hu-013--reemplazar-la-contraseña-de-un-integrante) | Persona con el correo confirmado | Correo confirmado | — | 409 | Negativa |

### Propiedades y ofertas

| Caso | HU | Escenario | Precondiciones | Datos de entrada | Resultado esperado | Tipo |
|---|---|---|---|---|---|---|
| CP-040 | [HU-014](06-historias-de-usuario.md#hu-014--registrar-una-propiedad), [HU-015](06-historias-de-usuario.md#hu-015--abrir-una-oferta) | Alta completa | Encargado, vendedor o colaborador | Propiedad, oferta y borrador | Aparecen en la lista | Positiva |
| CP-041 | [HU-014](06-historias-de-usuario.md#hu-014--registrar-una-propiedad), [HU-015](06-historias-de-usuario.md#hu-015--abrir-una-oferta) | Código y referencia repetidos | Ya existen | Los mismos valores | 409 | Negativa |
| CP-042 | [HU-014](06-historias-de-usuario.md#hu-014--registrar-una-propiedad) | La misma referencia en dos inmobiliarias | Dos inmobiliarias | Una referencia igual | Cada una guarda la suya | Borde |
| CP-043 | [HU-015](06-historias-de-usuario.md#hu-015--abrir-una-oferta) | Ofrecer un loteo | Propiedad de tipo loteo | Abrir oferta | 422 | Negativa |
| CP-044 | [HU-016](06-historias-de-usuario.md#hu-016--completar-el-borrador) | Editar algo publicado | Oferta publicada | Otro precio | Lo publicado no cambia | Positiva |
| CP-045 | [HU-016](06-historias-de-usuario.md#hu-016--completar-el-borrador) | Editar una revisión enviada | Revisión en revisión | Un cambio | 409 | Negativa |
| CP-046 | [HU-016](06-historias-de-usuario.md#hu-016--completar-el-borrador) | Datos inválidos | Borrador | Valores fuera de los límites | 400 | Negativa |
| CP-047 | [HU-017](06-historias-de-usuario.md#hu-017--encontrar-una-oferta-en-la-cartera) | Ver datos de otra inmobiliaria | Dos inmobiliarias con datos | Identificadores ajenos | Nada de la otra | Negativa |
| CP-048 | [HU-017](06-historias-de-usuario.md#hu-017--encontrar-una-oferta-en-la-cartera) | Recorrer la lista | Varias páginas de ofertas | Cursor | En orden, por referencia | Positiva |

### Revisión y aprobación

| Caso | HU | Escenario | Precondiciones | Datos de entrada | Resultado esperado | Tipo |
|---|---|---|---|---|---|---|
| CP-049 | [HU-018](06-historias-de-usuario.md#hu-018--registrar-el-permiso-del-propietario) | Cambio posterior al permiso | Permiso registrado | Otro contenido | El permiso deja de valer | Borde |
| CP-050 | [HU-018](06-historias-de-usuario.md#hu-018--registrar-el-permiso-del-propietario) | Guardar sin cambiar nada | Permiso registrado | El mismo contenido | El permiso se conserva | Borde |
| CP-051 | [HU-018](06-historias-de-usuario.md#hu-018--registrar-el-permiso-del-propietario) | Fecha futura | Borrador | Fecha posterior a hoy | Se rechaza | Negativa |
| CP-052 | [HU-019](06-historias-de-usuario.md#hu-019--ver-la-ficha-antes-de-publicar) | La vista previa y la ficha coinciden | Oferta sin faltantes | — | Muestran lo mismo | Positiva |
| CP-053 | [HU-019](06-historias-de-usuario.md#hu-019--ver-la-ficha-antes-de-publicar), [HU-020](06-historias-de-usuario.md#hu-020--enviar-a-revisión) | Con faltantes | Borrador incompleto | Vista previa y envío | Sin ficha y sin envío | Negativa |
| CP-054 | [HU-019](06-historias-de-usuario.md#hu-019--ver-la-ficha-antes-de-publicar) | Total por hectárea | Precio por hectárea | Un total con medio centavo | Redondea hacia arriba | Borde |
| CP-055 | [HU-020](06-historias-de-usuario.md#hu-020--enviar-a-revisión), [HU-021](06-historias-de-usuario.md#hu-021--aprobar-o-rechazar-una-revisión) | De borrador a publicada | Datos completos y permiso | Enviar y aprobar | La ficha queda publicada | Positiva |
| CP-056 | [HU-020](06-historias-de-usuario.md#hu-020--enviar-a-revisión) | Lo intenta un colaborador | Perfil colaborador | Enviar | 403, y puede consultar | Negativa |
| CP-057 | [HU-020](06-historias-de-usuario.md#hu-020--enviar-a-revisión), [HU-021](06-historias-de-usuario.md#hu-021--aprobar-o-rechazar-una-revisión) | Falla la regla RN08 | Regla sin responder | Enviar o aprobar | 503 solo en esas acciones | Negativa |
| CP-058 | [HU-021](06-historias-de-usuario.md#hu-021--aprobar-o-rechazar-una-revisión) | Rechazar y corregir | Revisión enviada | Motivo | Se puede corregir desde ahí | Positiva |
| CP-059 | [HU-022](06-historias-de-usuario.md#hu-022--reemplazar-un-borrador-bloqueado) | Permiso bloqueado | Propietario que no autorizó | Cambiar el permiso | No se cambia en la misma revisión | Negativa |
| CP-060 | [HU-022](06-historias-de-usuario.md#hu-022--reemplazar-un-borrador-bloqueado) | Relevar un borrador | Borrador abierto | Motivo | Otro borrador, con el mismo contenido | Positiva |
| CP-061 | [HU-023](06-historias-de-usuario.md#hu-023--ver-la-historia-de-una-oferta) | Recorrer la historia | Varias decisiones | Cursor | Todas, por páginas | Positiva |

### Visibilidad

| Caso | HU | Escenario | Precondiciones | Datos de entrada | Resultado esperado | Tipo |
|---|---|---|---|---|---|---|
| CP-062 | [HU-024](06-historias-de-usuario.md#hu-024--ocultar-y-volver-a-mostrar) | Ocultar y volver a mostrar | Oferta publicada | Motivos | Deja de verse y vuelve | Positiva |
| CP-063 | [HU-024](06-historias-de-usuario.md#hu-024--ocultar-y-volver-a-mostrar) | Ocultar con la regla caída | RN08 sin responder | Ocultar | Funciona igual | Borde |
| CP-064 | [HU-024](06-historias-de-usuario.md#hu-024--ocultar-y-volver-a-mostrar) | Lo intenta otro perfil | Vendedor o colaborador | Ocultar | 403 | Negativa |
| CP-065 | [HU-025](06-historias-de-usuario.md#hu-025--proteger-una-ubicación) | Mostrar una protegida | Ubicación protegida | Mostrar la misma revisión | Se rechaza | Negativa |
| CP-066 | [HU-026](06-historias-de-usuario.md#hu-026--retirar-una-oferta) | La retirada es definitiva | Oferta retirada | Cualquier acción | Se rechaza | Negativa |

### Reservas, ventas y alquileres

| Caso | HU | Escenario | Precondiciones | Datos de entrada | Resultado esperado | Tipo |
|---|---|---|---|---|---|---|
| CP-067 | [HU-027](06-historias-de-usuario.md#hu-027--reservar-una-propiedad), [HU-028](06-historias-de-usuario.md#hu-028--liberar-una-reserva) | Reservar, liberar y volver a reservar | Publicada y disponible | Confirmación y motivo | Cada estado, en orden | Positiva |
| CP-068 | [HU-027](06-historias-de-usuario.md#hu-027--reservar-una-propiedad) | Dos reservas a la vez | Una disponible | Dos pedidos simultáneos | Una sola | Borde |
| CP-069 | [HU-027](06-historias-de-usuario.md#hu-027--reservar-una-propiedad) | Sin confirmar | Una disponible | Pedido sin confirmación | Se rechaza | Negativa |
| CP-070 | [HU-028](06-historias-de-usuario.md#hu-028--liberar-una-reserva) | Liberar una oculta | Oculta y reservada | Motivo | Sigue oculta | Borde |
| CP-071 | [HU-029](06-historias-de-usuario.md#hu-029--registrar-una-venta-o-un-alquiler) | Cerrar una reservada | Reserva activa | Tipo y fecha | La reserva queda consumida | Positiva |
| CP-072 | [HU-029](06-historias-de-usuario.md#hu-029--registrar-una-venta-o-un-alquiler) | Tipo o fecha incorrectos | Oferta de venta | Alquiler, o una fecha futura | 422 | Negativa |
| CP-073 | [HU-030](06-historias-de-usuario.md#hu-030--guardar-el-importe-de-una-venta) | Corregir un importe | Venta con importe | Otro importe y motivo | Se conservan las dos versiones | Positiva |
| CP-074 | [HU-030](06-historias-de-usuario.md#hu-030--guardar-el-importe-de-una-venta) | Importe en un alquiler | Propiedad alquilada | Un importe | Se rechaza | Negativa |
| CP-075 | [HU-031](06-historias-de-usuario.md#hu-031--volver-a-ofrecer-una-propiedad) | Volver a ofrecer | Propiedad vendida | Referencia nueva | Borrador nuevo | Positiva |

### Ubicación y contorno

| Caso | HU | Escenario | Precondiciones | Datos de entrada | Resultado esperado | Tipo |
|---|---|---|---|---|---|---|
| CP-076 | [HU-032](06-historias-de-usuario.md#hu-032--mostrar-una-zona-aproximada) | El público ve solo la zona | Ubicación aproximada | Punto real y zona | Nunca sale el punto real | Positiva |
| CP-077 | [HU-032](06-historias-de-usuario.md#hu-032--mostrar-una-zona-aproximada) | Zona a menos de un kilómetro | Borrador con su punto | Una zona cercana | 422 | Borde |
| CP-078 | [HU-033](06-historias-de-usuario.md#hu-033--mostrar-la-ubicación-exacta-con-permiso) | Exacta con permiso | Permiso vigente | Entrada confirmada | La ficha muestra el punto | Positiva |
| CP-079 | [HU-033](06-historias-de-usuario.md#hu-033--mostrar-la-ubicación-exacta-con-permiso) | Exacta sin permiso | Sin permiso vigente | Aprobar | No se publica | Negativa |
| CP-080 | [HU-033](06-historias-de-usuario.md#hu-033--mostrar-la-ubicación-exacta-con-permiso) | Vence el permiso | Exacta publicada | Pasa la fecha de fin | Deja de verse sola | Borde |
| CP-081 | [HU-034](06-historias-de-usuario.md#hu-034--dibujar-el-contorno-de-la-parcela) | Dibujo que no sirve | Lugar cargado | Un contorno inválido | 422 | Negativa |
| CP-082 | [HU-034](06-historias-de-usuario.md#hu-034--dibujar-el-contorno-de-la-parcela) | Publicar un lote | Lote con contorno | Con y sin fracción confirmada | Se publica solo si está confirmada | Borde |
| CP-083 | [HU-034](06-historias-de-usuario.md#hu-034--dibujar-el-contorno-de-la-parcela) | Confirma otro perfil | Vendedor | Confirmar la fracción | 403 | Negativa |

### Fotos

| Caso | HU | Escenario | Precondiciones | Datos de entrada | Resultado esperado | Tipo |
|---|---|---|---|---|---|---|
| CP-084 | [HU-035](06-historias-de-usuario.md#hu-035--subir-fotos) | Subir una foto | Borrador | JPEG válido | Foto, comando y tarea quedan juntos | Positiva |
| CP-085 | [HU-035](06-historias-de-usuario.md#hu-035--subir-fotos) | La copia no lleva metadatos | Foto con datos del teléfono | JPEG con ubicación | Copia limpia | Positiva |
| CP-086 | [HU-035](06-historias-de-usuario.md#hu-035--subir-fotos) | Otro formato o demasiado grande | Borrador | Archivo que no es imagen, o más de 10 MiB | Se rechaza | Negativa |
| CP-087 | [HU-035](06-historias-de-usuario.md#hu-035--subir-fotos) | Imagen que se expande demasiado | Borrador | Archivo chico con muchísimos píxeles | Se rechaza | Borde |
| CP-088 | [HU-035](06-historias-de-usuario.md#hu-035--subir-fotos) | El almacén no responde | Almacén caído | JPEG válido | 503, sin registro | Negativa |
| CP-089 | [HU-036](06-historias-de-usuario.md#hu-036--autorizar-o-revocar-una-foto) | Autorizar con constancia | Foto lista | Constancia | Autorizada | Positiva |
| CP-090 | [HU-036](06-historias-de-usuario.md#hu-036--autorizar-o-revocar-una-foto) | Revocar mientras se procesa | Tarea en curso | Revocar | Gana la revocación | Borde |
| CP-091 | [HU-036](06-historias-de-usuario.md#hu-036--autorizar-o-revocar-una-foto) | Revocar una publicada | Foto en una ficha | Constancia | Sale también del enlace viejo | Positiva |
| CP-092 | [HU-037](06-historias-de-usuario.md#hu-037--elegir-y-ordenar-las-fotos-de-la-ficha) | Cambiar la portada | Varias fotos autorizadas | Otro orden | Cambia la portada, sin duplicar | Positiva |
| CP-093 | [HU-037](06-historias-de-usuario.md#hu-037--elegir-y-ordenar-las-fotos-de-la-ficha) | Cantidad máxima | Fotos autorizadas | 30 y 31 fotos | Se admiten hasta 30 | Borde |
| CP-094 | [HU-037](06-historias-de-usuario.md#hu-037--elegir-y-ordenar-las-fotos-de-la-ficha) | Foto sin autorizar | Foto lista | Sumarla a la ficha | 422 | Negativa |

### Catálogo, ficha y recorrido

| Caso | HU | Escenario | Precondiciones | Datos de entrada | Resultado esperado | Tipo |
|---|---|---|---|---|---|---|
| CP-095 | [HU-038](06-historias-de-usuario.md#hu-038--buscar-propiedades) | Solo lo publicado y disponible | Ofertas en todos los estados | Sin filtros | Aparecen solo las que corresponden | Positiva |
| CP-096 | [HU-038](06-historias-de-usuario.md#hu-038--buscar-propiedades) | Más de 50 hectáreas | Campos de 50 y de más | «Más de 50» | No incluye el de 50 | Borde |
| CP-097 | [HU-038](06-historias-de-usuario.md#hu-038--buscar-propiedades) | Filtro inválido | — | Precio sin moneda y similares | 400 con el campo | Negativa |
| CP-098 | [HU-038](06-historias-de-usuario.md#hu-038--buscar-propiedades) | Muchas ofertas | 101 publicadas | Recorrer las páginas | Sin huecos ni repetidas | Borde |
| CP-099 | [HU-038](06-historias-de-usuario.md#hu-038--buscar-propiedades) | Buscar en todas las inmobiliarias | Dos con ofertas | Sin filtros | De la más nueva a la más vieja | Positiva |
| CP-100 | [HU-039](06-historias-de-usuario.md#hu-039--abrir-la-ficha-de-una-propiedad) | Abrir una publicada | Oferta publicada | Su enlace | Datos y contacto | Positiva |
| CP-101 | [HU-039](06-historias-de-usuario.md#hu-039--abrir-la-ficha-de-una-propiedad) | Oculta o inexistente | Una oculta | Los dos enlaces | No se distinguen | Negativa |
| CP-102 | [HU-039](06-historias-de-usuario.md#hu-039--abrir-la-ficha-de-una-propiedad) | La API no responde | API caída | Un enlace válido | 503, nunca 404 | Negativa |
| CP-103 | [HU-039](06-historias-de-usuario.md#hu-039--abrir-la-ficha-de-una-propiedad) | Enlace de WhatsApp | Contacto cargado | Un celular escrito de varias formas | El mismo enlace | Borde |
| CP-104 | [HU-040](06-historias-de-usuario.md#hu-040--recorrer-el-terreno-en-3d) | Lotes del mismo loteo | Lote exacto con permiso | Su enlace | Contorno y lotes vecinos | Positiva |
| CP-105 | [HU-040](06-historias-de-usuario.md#hu-040--recorrer-el-terreno-en-3d) | Ubicación aproximada | Zona aproximada | Su enlace | Ninguna coordenada del contorno | Negativa |

### Respuesta a consultas

| Caso | HU | Escenario | Precondiciones | Datos de entrada | Resultado esperado | Tipo |
|---|---|---|---|---|---|---|
| CP-106 | [HU-041](06-historias-de-usuario.md#hu-041--preparar-una-respuesta) | Preparar | Publicada y disponible | Oferta y versión | Texto, enlace y vencimiento | Positiva |
| CP-107 | [HU-041](06-historias-de-usuario.md#hu-041--preparar-una-respuesta) | Oferta que no se ofrece | Reservada u oculta | Preparar | Se rechaza | Negativa |
| CP-108 | [HU-041](06-historias-de-usuario.md#hu-041--preparar-una-respuesta) | La abre otra persona | Preparación ajena | Su identificador | 404 | Negativa |
| CP-109 | [HU-042](06-historias-de-usuario.md#hu-042--copiar-o-cancelar-la-respuesta) | Copiar una vigente | Preparada | Copiar | El texto revisado | Positiva |
| CP-110 | [HU-042](06-historias-de-usuario.md#hu-042--copiar-o-cancelar-la-respuesta) | Cambió la oferta | Un cambio después de preparar | Copiar | No entrega nada | Negativa |
| CP-111 | [HU-042](06-historias-de-usuario.md#hu-042--copiar-o-cancelar-la-respuesta) | Pasaron 30 minutos | Preparación vencida | Leerla | Figura como caducada | Borde |
| CP-112 | [HU-042](06-historias-de-usuario.md#hu-042--copiar-o-cancelar-la-respuesta) | La API no habilita | Error al copiar | Tocar «Copiar» | No se escribe nada en el portapapeles | Negativa |

### Canales externos

| Caso | HU | Escenario | Precondiciones | Datos de entrada | Resultado esperado | Tipo |
|---|---|---|---|---|---|---|
| CP-113 | [HU-043](06-historias-de-usuario.md#hu-043--configurar-un-canal) | Crear y cambiar un canal | Encargado | Nombre, titular, suplente y plazo | Se guarda | Positiva |
| CP-114 | [HU-043](06-historias-de-usuario.md#hu-043--configurar-un-canal) | Renombrar con bajas pendientes | Una baja sin confirmar | Otro nombre | Se rechaza | Negativa |
| CP-115 | [HU-044](06-historias-de-usuario.md#hu-044--confirmar-la-baja-de-un-aviso) | Una baja por canal | Dos canales | Reservar | Dos bajas pendientes | Positiva |
| CP-116 | [HU-044](06-historias-de-usuario.md#hu-044--confirmar-la-baja-de-un-aviso) | Confirma quien no corresponde | Persona ajena al canal | Constancia | 403 | Negativa |
| CP-117 | [HU-044](06-historias-de-usuario.md#hu-044--confirmar-la-baja-de-un-aviso) | Vence el plazo | Baja sin confirmar | Pasa el plazo | Sigue pendiente, como vencida | Borde |

### Tareas y recuperación

| Caso | HU | Escenario | Precondiciones | Datos de entrada | Resultado esperado | Tipo |
|---|---|---|---|---|---|---|
| CP-118 | [HU-045](06-historias-de-usuario.md#hu-045--resolver-una-tarea-que-quedó-a-medias) | Se agotan los intentos | Tarea que falla siempre | 5 intentos | Queda en `revision` | Borde |
| CP-119 | [HU-045](06-historias-de-usuario.md#hu-045--resolver-una-tarea-que-quedó-a-medias) | Reintentar a mano | Tarea en `revision` | Comando `reintentar` | Se completa con un solo efecto | Positiva |
| CP-120 | [HU-045](06-historias-de-usuario.md#hu-045--resolver-una-tarea-que-quedó-a-medias) | Intento vencido | Pasaron 120 segundos | Confirmar | Se rechaza | Negativa |
| CP-121 | [HU-046](06-historias-de-usuario.md#hu-046--reabrir-sin-publicar-bajas-viejas) | Bajas que la copia no tenía | Copia vieja | Listas marcadas | No vuelven a publicarse | Positiva |
| CP-122 | [HU-046](06-historias-de-usuario.md#hu-046--reabrir-sin-publicar-bajas-viejas) | Falta decidir | Lista incompleta | Reabrir | No cambia nada | Negativa |
| CP-123 | [HU-046](06-historias-de-usuario.md#hu-046--reabrir-sin-publicar-bajas-viejas) | No se sabe si está cerrado | Marca de cierre ilegible | Abrir el catálogo | Se considera cerrado | Borde |

### Recorridos completos en un navegador

| Caso | HU | Escenario | Precondiciones | Datos de entrada | Resultado esperado | Tipo |
|---|---|---|---|---|---|---|
| CP-124 | [HU-021](06-historias-de-usuario.md#hu-021--aprobar-o-rechazar-una-revisión) | Cargar, aprobar y ver la ficha | Datos sintéticos y Clerk de prueba | Un campo completo | La ficha se ve en 390 y en 1440 píxeles | Positiva |
| CP-125 | [HU-042](06-historias-de-usuario.md#hu-042--copiar-o-cancelar-la-respuesta) | Copiar en un teléfono real | Teléfono con WhatsApp | Una oferta publicada | El texto se pega completo | Positiva |
| CP-126 | [HU-035](06-historias-de-usuario.md#hu-035--subir-fotos) | Subir desde la cámara | Teléfono y borrador | Una foto recién sacada | Llega a «lista» | Positiva |
| CP-127 | [HU-039](06-historias-de-usuario.md#hu-039--abrir-la-ficha-de-una-propiedad) | Escanear un QR impreso | Ficha retirada | Teléfono con cámara | Avisa que ya no está publicada | Negativa |
| CP-128 | [HU-038](06-historias-de-usuario.md#hu-038--buscar-propiedades) | Usar el mapa sin mouse | Catálogo con ofertas | Teclado y lector de pantalla | Se puede buscar desde la lista | Borde |

### Trazabilidad

Las rutas parten de `apps/api/pruebas/`, salvo las de `packages/comun/pruebas/` y `apps/web/pruebas/`. En Python, el nombre de la función lleva delante `test_`.

| Caso | Archivo | Prueba |
|---|---|---|
| CP-001 | `db/test_ofertas.py` | `repetir_un_guardado_no_lo_duplica` |
| CP-002 | `db/test_revision.py` | `la_misma_clave_con_otra_intencion_da_409` |
| CP-003 | `db/test_ofertas.py` | `un_fallo_no_deja_comando` |
| CP-004 | `db/test_ofertas.py` | `dos_ediciones_de_la_misma_version` |
| CP-005 | `test_errores.py` | `campo_no_declarado_da_400_y_lo_nombra` |
| CP-006 | `db/test_permisos.py` | `agencia_ajena_e_inexistente_responden_igual` |
| CP-007 | `db/test_permisos.py` | `matriz_con_dos_agencias` |
| CP-008 | `limites/test_agencia_saturada.py` | `una_saturada_puede_retirar_y_la_otra_trabaja` |
| CP-009 | `limites/test_agencia_saturada.py` | `con_la_base_caida_responde_503_y_no_pierde_lugares` |
| CP-010 | `db/test_permisos.py` | `mi_sesion_cumple_el_contrato` |
| CP-011 | `db/test_permisos.py` | `identidad_desconocida_no_crea_nada` |
| CP-012 | `db/test_permisos.py` | `un_token_invalido_da_401_en_cualquier_ruta` |
| CP-013 | `db/test_permisos.py` | `segundo_factor_apagado_y_encendido` |
| CP-014 | `db/test_clave_temporal.py` | `al_elegir_la_temporal_deja_de_servir` |
| CP-015 | `db/test_clave_temporal.py` | `hasta_cambiarla_no_se_admite_ninguna_operacion` |
| CP-016 | `db/test_clave_temporal.py` | `sin_confirmar_el_correo_no_se_elige` |
| CP-017 | `db/test_clave_temporal.py` | `el_largo_se_rechaza_sin_mostrarla` |
| CP-018 | `db/test_clave_temporal.py` | `vencida_la_temporal_vale_la_recuperada_y_no_otra` |
| CP-019 | `db/test_plataforma.py` | `una_solicitud_queda_pendiente_y_no_crea_nada_mas` |
| CP-020 | `db/test_plataforma.py` | `repetir_el_correo_responde_igual_y_no_crea_otra` |
| CP-021 | `infra/pruebas/integral.sh` | «el exceso de una dirección recibe un 429» |
| CP-022 | `db/test_plataforma.py` | `aprobar_crea_la_inmobiliaria_con_la_direccion_confirmada` |
| CP-023 | `db/test_plataforma.py` | `dos_resoluciones_a_la_vez_dejan_una` |
| CP-024 | `db/test_plataforma.py` | `el_nombre_de_una_pagina_no_se_registra_ni_se_aprueba` |
| CP-025 | `db/test_plataforma.py` | `el_alta_crea_todo_y_el_encargado_entra_al_cambiar_la_clave` |
| CP-026 | `db/test_plataforma.py` | `un_corte_no_deja_nada_y_se_puede_reintentar` |
| CP-027 | `db/test_plataforma.py` | `suspender_corta_solo_esa_inmobiliaria_y_reactivar_la_devuelve` |
| CP-028 | `db/test_plataforma.py` | `el_estado_no_cambia_con_version_vieja_ni_sin_encargado` |
| CP-029 | `db/test_plataforma.py` | `reemplaza_la_clave_inicial_hasta_que_la_cambia` |
| CP-030 | `db/test_equipo.py` | `editar_cambia_todo_menos_la_direccion_web` |
| CP-031 | `db/test_equipo.py` | `un_dato_invalido_se_nombra_y_no_guarda_nada` |
| CP-032 | `db/test_equipo.py` | `sumar_a_alguien_sin_cuenta` |
| CP-033 | `db/test_equipo.py` | `quien_ya_esta_no_se_suma_de_nuevo` |
| CP-034 | `db/test_equipo.py` | `un_correo_sin_confirmar_no_se_vincula` |
| CP-035 | `db/test_equipo.py` | `el_cambio_rige_en_el_pedido_siguiente` |
| CP-036 | `db/test_equipo.py` | `no_se_quita_al_ultimo_encargado` |
| CP-037 | `db/test_equipo.py` | `dos_encargados_se_quitan_a_la_vez` |
| CP-038 | `db/test_equipo.py` | `reemplazar_la_perdida` |
| CP-039 | `db/test_equipo.py` | `quien_confirmo_su_correo_no_recibe_otra_temporal` |
| CP-040 | `db/test_ofertas.py` | `alta_completa_y_lista` |
| CP-041 | `db/test_ofertas.py` | `referencia_y_codigo_repetidos` |
| CP-042 | `db/test_ofertas.py` | `cada_agencia_usa_sus_referencias` |
| CP-043 | `db/test_ofertas.py` | `un_loteo_no_se_ofrece` |
| CP-044 | `db/test_revision.py` | `editar_no_cambia_lo_publicado` |
| CP-045 | `db/test_ofertas.py` | `revision_enviada_queda_congelada` |
| CP-046 | `db/test_ofertas.py` | `borrador_invalido` |
| CP-047 | `db/test_ofertas.py` | `nada_de_otra_agencia` |
| CP-048 | `db/test_ofertas.py` | `paginas_en_orden_de_referencia` |
| CP-049 | `db/test_revision.py` | `un_cambio_posterior_invalida_el_permiso` |
| CP-050 | `db/test_revision.py` | `guardar_lo_mismo_conserva_el_permiso` |
| CP-051 | `db/test_revision.py` | `el_permiso_no_admite_fecha_futura` |
| CP-052 | `db/test_visibilidad.py` | `la_previa_muestra_lo_mismo_que_la_ficha` |
| CP-053 | `db/test_revision.py` | `con_faltantes_no_hay_ficha_ni_transicion` |
| CP-054 | `test_faltantes.py` | `el_total_redondea_mitad_hacia_arriba` |
| CP-055 | `db/test_revision.py` | `recorrido_completo` |
| CP-056 | `db/test_revision.py` | `el_colaborador_consulta_pero_no_envia` |
| CP-057 | `test_rn08.py` | `la_falla_da_503_solo_en_la_accion_que_usa_la_regla` |
| CP-058 | `db/test_revision.py` | `devolver_pide_motivo_y_deja_corregir` |
| CP-059 | `db/test_revision.py` | `un_bloqueo_no_se_cambia_en_la_misma_revision` |
| CP-060 | `db/test_revision.py` | `relevo_del_borrador` |
| CP-061 | `db/test_revision.py` | `el_historial_se_pagina` |
| CP-062 | `db/test_visibilidad.py` | `ocultar_y_volver_a_mostrar` |
| CP-063 | `db/test_visibilidad.py` | `rn08_caida_no_impide_ocultar` |
| CP-064 | `db/test_visibilidad.py` | `solo_el_encargado` |
| CP-065 | `db/test_visibilidad.py` | `proteger_no_se_deshace_mostrando` |
| CP-066 | `db/test_visibilidad.py` | `retirada_no_admite_nada` |
| CP-067 | `db/test_disponibilidad.py` | `reservar_liberar_y_volver_a_reservar` |
| CP-068 | `db/test_disponibilidad.py` | `dos_reservas_a_la_vez` |
| CP-069 | `db/test_disponibilidad.py` | `reservar_pide_confirmacion` |
| CP-070 | `db/test_disponibilidad.py` | `liberar_una_oculta_la_deja_oculta` |
| CP-071 | `db/test_disponibilidad.py` | `cerrar_consume_la_reserva` |
| CP-072 | `db/test_disponibilidad.py` | `tipo_y_fecha_del_cierre` |
| CP-073 | `db/test_disponibilidad.py` | `importe_con_correcciones` |
| CP-074 | `db/test_disponibilidad.py` | `un_alquiler_no_lleva_importe` |
| CP-075 | `db/test_disponibilidad.py` | `reofertar_una_vendida` |
| CP-076 | `db/test_ubicacion.py` | `a02_el_publico_ve_solo_la_zona` |
| CP-077 | `db/test_ubicacion.py` | `a05_la_zona_va_a_un_kilometro` |
| CP-078 | `db/test_ubicacion.py` | `a07_exacta_con_permiso_vigente` |
| CP-079 | `db/test_ubicacion.py` | `a08_la_exacta_sin_permiso_vigente_no_se_publica` |
| CP-080 | `db/test_visibilidad.py` | `vencida_deja_de_verse_sola` |
| CP-081 | `db/test_lotes.py` | `un_dibujo_que_no_sirve_da_422` |
| CP-082 | `db/test_lotes.py` | `un_lote_se_publica_solo_con_la_fraccion_confirmada` |
| CP-083 | `db/test_lotes.py` | `solo_el_encargado_confirma` |
| CP-084 | `db/test_fotos.py` | `c01_subir_registra_archivo_comando_y_tarea_juntos` |
| CP-085 | `packages/comun/pruebas/test_imagenes.py` | `la_copia_no_lleva_metadatos` |
| CP-086 | `db/test_fotos.py` | `n04_solo_jpeg_o_png_reales_y_dentro_del_limite` |
| CP-087 | `packages/comun/pruebas/test_imagenes.py` | `rechaza_una_imagen_chica_que_se_descomprime_enorme` |
| CP-088 | `db/test_fotos_fallas.py` | `con_el_almacen_caido_responde_503_y_no_registra` |
| CP-089 | `db/test_fotos.py` | `c06_la_encargada_autoriza_desde_listo_con_evidencia` |
| CP-090 | `db/test_fotos.py` | `c08_revocar_mientras_se_procesa_impide_confirmar` |
| CP-091 | `db/test_publicar_fotos.py` | `c06_revocar_saca_la_foto_de_todas_las_revisiones_y_del_enlace_viejo` |
| CP-092 | `db/test_publicar_fotos.py` | `c02_reordenar_o_quitar_cambia_la_portada_sin_duplicar` |
| CP-093 | `db/test_publicar_fotos.py` | `n01_hasta_30_fotos` |
| CP-094 | `db/test_publicar_fotos.py` | `n02_solo_se_asocian_fotos_autorizadas` |
| CP-095 | `db/test_catalogo.py` | `solo_lo_publicado_y_disponible` |
| CP-096 | `db/test_catalogo.py` | `mas_de_50_hectareas` |
| CP-097 | `db/test_catalogo.py` | `un_filtro_invalido_nombra_el_campo` |
| CP-098 | `db/test_catalogo.py` | `101_ofertas_sin_huecos_ni_repetidas` |
| CP-099 | `db/test_catalogo_general.py` | `las_dos_agencias_de_la_mas_nueva_a_la_mas_vieja` |
| CP-100 | `db/test_ficha_completa.py` | `la_ficha_lleva_los_datos_y_el_contacto` |
| CP-101 | `acceso/test_enlaces.py` | `oculta_no_se_distingue_de_una_que_no_existe` |
| CP-102 | `apps/web/pruebas/ficha-no-disponible.test.ts` | «si la API no responde, también 503 y nunca 404» |
| CP-103 | `apps/web/pruebas/ficha-publica.test.tsx` | «el mismo celular argentino, escrito de cualquier forma, da el mismo enlace» |
| CP-104 | `db/test_recorrido.py` | `los_lotes_del_mismo_loteo` |
| CP-105 | `db/test_recorrido.py` | `una_aproximada_no_manda_ninguna_coordenada_del_contorno` |
| CP-106 | `db/test_respuesta.py` | `c01_preparar_devuelve_texto_y_enlace` |
| CP-107 | `db/test_respuesta.py` | `n06_no_se_prepara_una_oferta_no_elegible` |
| CP-108 | `db/test_respuesta.py` | `n02_solo_el_autor_ve_y_usa_su_preparacion` |
| CP-109 | `db/test_respuesta.py` | `c03_copiar_habilita_el_texto_revisado` |
| CP-110 | `db/test_respuesta.py` | `c05_oferta_cambiada_entre_preparar_y_copiar` |
| CP-111 | `db/test_respuesta.py` | `c08_vencida_se_proyecta_caducada_sin_escribir` |
| CP-112 | `apps/web/pruebas/respuesta.test.tsx` | «si la API no habilita la copia, no se escribe nada» |
| CP-113 | `db/test_canales.py` | `cargar_y_cambiar_un_canal` |
| CP-114 | `db/test_canales.py` | `con_bajas_pendientes_no_cambia_el_nombre` |
| CP-115 | `db/test_canales.py` | `una_reserva_deja_una_baja_por_canal` |
| CP-116 | `db/test_canales.py` | `solo_confirma_un_responsable_y_con_constancia` |
| CP-117 | `db/test_canales.py` | `vence_sin_confirmarse_sola` |
| CP-118 | `db/test_cola.py` | `agota_los_intentos_y_queda_en_revision` |
| CP-119 | `db/test_recuperacion.py` | `reintentar_completa_con_un_solo_efecto` |
| CP-120 | `db/test_cola.py` | `un_intento_vencido_no_confirma` |
| CP-121 | `db/test_conciliacion.py` | `las_bajas_que_la_copia_no_tiene_no_vuelven` |
| CP-122 | `db/test_conciliacion.py` | `sin_decidir_no_cambia_nada` |
| CP-123 | `test_cerrado.py` | `si_no_se_puede_saber_queda_cerrado` |
| CP-124 | — | Manual |
| CP-125 | — | Manual |
| CP-126 | — | Manual |
| CP-127 | — | Manual |
| CP-128 | — | Manual |

---

## 7.3 Seguridad y carga

### Seguridad

| Riesgo | Cómo se comprueba | Dónde |
|---|---|---|
| Una inmobiliaria lee o escribe datos de otra | Consultas sin filtro con el usuario de la API, en todas las tablas | `db/test_aislamiento.py` |
| Una conexión reutilizada conserva la inmobiliaria anterior | Dos usos seguidos de la misma conexión | `db/test_aislamiento.py` |
| Un perfil hace lo que no puede | Cada operación contra la matriz, con dos inmobiliarias | `db/test_permisos.py`, `test_matriz.py` |
| Una sesión falsa o vencida | Otra firma, otro algoritmo, otro emisor | `test_ingreso.py` |
| Sale un punto privado | Se buscan las coordenadas en todas las respuestas públicas | `db/test_ubicacion.py`, `db/test_catalogo.py` |
| Una foto lleva datos del teléfono | Se leen los metadatos de la copia | `packages/comun/pruebas/test_imagenes.py` |
| Datos personales en registros o trazas | Datos señuelo que no deben aparecer | `packages/comun/pruebas/test_telemetria.py` |
| Claves en el repositorio | Revisión de los archivos y de la historia | gitleaks |
| Una baja vuelve después de restaurar | Se restaura una copia vieja y se concilia | `db/test_conciliacion.py` |

`[PENDIENTE DE DEFINICIÓN / INFERIDO DEL CÓDIGO]` No hay constancia de una prueba de intrusión hecha por terceros.

### Carga

Hay dos ensayos:

| Ensayo | Qué simula | Cuándo falla |
|---|---|---|
| [ensayo_de_carga.py](../../apps/api/pruebas/db/ensayo_de_carga.py) | 20 visitantes sobre dos inmobiliarias de distinto tamaño | Percentil 95 de más de 800 ms al leer o de 1,5 s al guardar, o 1 % de errores |
| [ensayo_de_colas.py](../../apps/api/pruebas/carga/ensayo_de_colas.py) | La inmobiliaria A satura con fotos mientras B trabaja | Se pasa alguno de los límites de la tabla siguiente |

Resultados publicados por el equipo en [C-22c](../../knowledge-base/entrega/C-22c.md), del 2026-12-30. **No se repitieron para este manual.**

| Medida | Límite | Resultado |
|---|---|---|
| Lecturas, percentil 95 de la peor etapa | 800 ms | 152 ms |
| Guardados de B, percentil 95 de la peor etapa | 1,5 s | 688 ms |
| Bajas de A saturada, percentil 95 | 1,5 s | 140 ms |
| Bajas de A saturada, la peor | 3 s | 270 ms |
| Bajas de A rechazadas | 0 | 0 |
| Foto de B lista, la peor | 20 s | 5,3 s |
| Cola vacía al volver el almacén | 10 min | 1 min 51 s |
| Fotos con una sola copia | Todas | 396 de 396 |
| Errores de B | Menos del 1 % | 0 |
| Memoria de la API | 1 GB | 304 MB |

```mermaid
---
config:
  xyChart:
    width: 900
    height: 298
    showDataLabel: true
  themeVariables:
    xyChart:
      plotColorPalette: "#7db1ee"
---
xychart-beta horizontal
    x-axis ["Guardados de B, percentil 95", "Memoria de la API", "Foto de B, la peor", "Lecturas, percentil 95", "Vaciado de la cola", "Bajas de A, percentil 95", "Bajas de A, la peor"]
    y-axis "% del límite" 0 --> 46
    bar [46, 30, 26, 19, 19, 9, 9]
```

*Figura 44. Cuánto del límite se usó en el ensayo de carga del equipo, en porcentaje. Calculado con la tabla anterior.*

El mismo informe advierte que **en un equipo sin memoria libre no se cumplen los límites**. Falta repetirlo en el servidor definitivo.

---

## 7.4 Cobertura pendiente

| Qué falta | Situación |
|---|---|
| Recorridos completos en un navegador | Playwright está propuesto en [15 Desarrollo y pruebas](../../knowledge-base/15_desarrollo_y_pruebas.md), pero no está instalado en el proyecto |
| Teléfono real: copiar, cámara y QR impreso | Sin prueba automática. Son casos manuales |
| Lector de pantalla y teclado | Sin prueba automática de los recorridos completos |
| Funciones aplazadas fuera de servicio (AC1) | La base integrada mantiene el pendiente. El PR 69 agrega test_ac1.py con ensayos entre dos agencias. Repetir sobre la integración definitiva. |
| Casos fuera de la aceptación | Tienen prueba, pero el equipo no revisó si cubre el caso entero |
| Servidor definitivo | Ni la carga ni la recuperación se midieron ahí |
| Ficha visible en 3 s con 4G | Límite provisorio, sin medición registrada |
| Porcentaje de código cubierto | `[PENDIENTE DE DEFINICIÓN / INFERIDO DEL CÓDIGO]` No se mide ni hay una meta |

### Casos manuales

CP-124, CP-125, CP-126, CP-127, CP-128 están en la matriz, en [Recorridos completos en un navegador](#recorridos-completos-en-un-navegador). `[PENDIENTE DE DEFINICIÓN / INFERIDO DEL CÓDIGO]` No tienen responsable ni fecha.

[Índice](README.md) · Anterior: [6. Historias de usuario](06-historias-de-usuario.md) · Siguiente: [8. Instalación y operación](08-instalacion-y-operacion.md)
