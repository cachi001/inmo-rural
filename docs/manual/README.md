# Manual Técnico y Funcional de InmoRural

Referencia para desarrollo, análisis funcional, pruebas y operación. La edición del 2 de enero de 2027 distingue la base integrada 947162c del contrato del PR 70, la carga del PR 69 y el catálogo del PR 71. Las fechas de pruebas anteriores corresponden a su ejecución original.

| Dato | Valor |
|---|---|
| Sistema | InmoRural, aplicación multiagencia para ofertas de campos, lotes y casas |
| Código de referencia | Base `947162c`, contrato `a50c6bd`, carga `4121e4c` y catálogo `5468e25` |
| Contrato de la API | OpenAPI `1.8.0-piloto.r14-s6`, [openapi.json](../../Definitiva/anexos/openapi.json) |
| Fecha | 2027-01-02 |
| Estado del manual | Ocho capítulos revisados. El piloto sigue pendiente de aceptación |

[Manual en Word](Manual-Tecnico-y-Funcional-InmoRural.docx) · [Guía paso a paso](../actualizacion/carga.md) · [Evidencia de las versiones](../actualizacion/versiones.md)

Para probar los recorridos de ejemplo, abrí el [catálogo](https://cortezalberto.github.io/inmorural-maquetas/#catalogo) o la [carga de propiedades](https://cortezalberto.github.io/inmorural-maquetas/#carga). Los datos y envíos son ficticios. El [estado del proyecto](../actualizacion/estado.md) explica qué cambios están integrados.

## Cómo leer este manual

- **Todo sale del código o de los archivos del repositorio.** Cada regla indica el archivo donde se aplica.
- `[PENDIENTE DE DEFINICIÓN / INFERIDO DEL CÓDIGO]` marca un dato que falta, que nadie definió o que se dedujo sin estar escrito.
- **`RN-01` y `RN01` no son lo mismo.** Con guion es la numeración de este manual. Sin guion es el código original del dominio, en [Reglas de negocio](../../Definitiva/02-Reglas-de-negocio.md).
- `E02_05` y similares son los identificadores de operación del contrato. Aparecen igual en la API, en la matriz de permisos y en los registros.
- Las rutas de la API se escriben sin el prefijo común `/api/v1`.
- Donde la documentación previa y el código no coinciden, manda el código y se avisa.

## Índice ejecutivo

### [1. Visión General y Objetivos del Sistema](01-vision-general.md)

| Apartado | Contenido |
|---|---|
| 1.1 Descripción ejecutiva | Qué problema resuelve y cómo |
| 1.2 Objetivos | De negocio y técnicos, con la medida de éxito |
| 1.3 Alcance | Qué cubre y qué queda fuera |
| 1.4 Actores y roles | Perfiles, permisos y nivel de acceso |

### [2. Arquitectura del Sistema e Infraestructura](02-arquitectura.md)

| Apartado | Contenido |
|---|---|
| 2.1 Estilo arquitectónico | Monolito modular con trabajador separado, y su evidencia |
| 2.2 Stack tecnológico | Tecnologías y versiones exactas |
| 2.3 Contexto y contenedores | Diagramas C4, niveles 1 y 2 |
| 2.4 Infraestructura y despliegue | Contenedores, redes, volúmenes y puertos |
| 2.5 Seguridad y autenticación | Ingreso, sesión, permisos, cifrado, CORS y límites |

### [3. Catálogo de Módulos y Funcionalidades](03-modulos.md)

| Apartado | Operaciones |
|---|---|
| 3.1 Reglas comunes a todos los módulos | ET_01 y sondas de salud |
| 3.2 Sesión y primer ingreso | E01_01, E01_20 |
| 3.3 Alta y administración de inmobiliarias | E01_02, E01_03, E01_14 a E01_17, E01_21 |
| 3.4 Inmobiliaria y equipo | E01_04, E01_05, E01_11 a E01_13, E01_18, E01_19 |
| 3.5 Propiedades y ofertas | E02_01 a E02_06, E02_08, E02_09 |
| 3.6 Revisión y aprobación | E02_10 a E02_12, E02_14 |
| 3.7 Visibilidad | E02_13 |
| 3.8 Reservas, ventas y alquileres | E05_01 a E05_08 |
| 3.9 Ubicación y contorno | E03_01 a E03_03 |
| 3.10 Fotos | E07_01 a E07_05 |
| 3.11 Catálogo, ficha pública y recorrido 3D | E04_01 a E04_03, E04_07, E04_08 |
| 3.12 Respuesta a consultas | E04_04 a E04_06 |
| 3.13 Canales externos | E09_02, E09_04 a E09_06 |
| 3.14 Tareas en segundo plano | Sin endpoints |
| 3.15 Reapertura después de una restauración | Sin endpoints; línea de comandos |

### [4. Procesos de Negocio (BPMN / Flujo)](04-procesos.md)

| Apartado | Contenido |
|---|---|
| 4.1 Alta de una inmobiliaria y primer ingreso | De la solicitud a la contraseña definitiva |
| 4.2 Carga, revisión y publicación | Del borrador a la ficha pública |
| 4.3 Respuesta a una consulta | Preparar, revisar y copiar el texto |
| 4.4 Reserva, cierre y nueva oferta | Estados comerciales |
| 4.5 Carga y autorización de una foto | Subida, copia sin metadatos y permiso |
| 4.6 Baja y su confirmación en canales | Avisos en sitios externos |
| 4.7 Restauración y reapertura | Volver a abrir sin publicar bajas viejas |

### [5. Modelo de Datos y Persistencia](05-modelo-de-datos.md)

| Apartado | Contenido |
|---|---|
| 5.1 Diagrama entidad-relación | General y por tema |
| 5.2 Diccionario de datos | 25 tablas, con columnas, límites y reglas |
| 5.3 Seguridad por fila | Usuarios, políticas y permisos |
| 5.4 Índices | Claves, únicos y de búsqueda |
| 5.5 Migraciones | `v0001` a `v0023` |
| 5.6 Respaldos | Qué se copia y cada cuánto |

### [6. Requerimientos e Historias de Usuario](06-historias-de-usuario.md)

46 historias, `HU-001` a `HU-046`, con criterios de aceptación en Gherkin. Siguen los módulos de la sección 3 y cubren las 58 operaciones del contrato.

### [7. Plan de Pruebas y QA](07-plan-de-pruebas.md)

| Apartado | Contenido |
|---|---|
| 7.1 Estrategia y herramientas | Niveles, comandos y resultado de referencia |
| 7.2 Matriz de casos | 128 casos, `CP-001` a `CP-128`, y la prueba que cubre cada uno |
| 7.3 Seguridad y carga | Riesgos, ensayos y límites |
| 7.4 Cobertura pendiente | Lo que no tiene prueba automática |

### [8. Guía de Instalación, Operación y Mantenimiento](08-instalacion-y-operacion.md)

| Apartado | Contenido |
|---|---|
| 8.1 Requisitos y variables de entorno | Qué instalar y qué se puede cambiar |
| 8.2 Despliegue local | Paso a paso |
| 8.3 Entrega de una versión y vuelta atrás | Qué falta para producción y cómo se entrega |
| 8.4 Registros y monitoreo | Dónde mirar y qué avisa |
| 8.5 Errores comunes | Síntoma, causa y solución |

## Pendientes y diferencias encontradas

| N.º | Tema | Resultado de la revisión |
|---|---|---|
| 1 | Rutas públicas | Se corrigió la guía de roles. E01_14 permite solicitar un alta y E04_01, E04_02, E04_03, E04_07 y E04_08 cubren el acceso público. |
| 2 | Administrador de la plataforma | Se corrigió la guía. El administrador gestiona inmobiliarias. E02_13 está reservada al encargado de la agencia. |
| 3 | Segundo factor | El mecanismo está previsto para administradores y encargados. Comprobar activación y recuperación con el proveedor antes de trabajar con datos reales. |
| 4 | Servidor | Hay un antecedente en EasyPanel de Hostinger. Falta identificar la versión efectiva de los servicios y validar el entorno. |
| 5 | Alertas | El receptor del laboratorio deja registro local. Falta comprobar la entrega a la guardia y obtener acuses. |
| 6 | Copias externas | Se probó la recuperación aislada. Falta verificar destino independiente, custodia, retención y recuperación con los responsables. |
| 7 | Cartografía | Sigue pendiente la comprobación de las condiciones comerciales de la cartografía y de los créditos de las imágenes. |
| 8 | Datos personales | Quedan pendientes las decisiones de tratamiento y conservación. Usar datos ficticios para los ensayos. |
| 9 | Modelo DBML | El anexo conserva referencias a perfiles anteriores. Contrastar la tabla administrador y las reglas de acceso con migraciones y matriz vigente. |
| 10 | Invitaciones | La tabla invitacion permanece en el esquema. Para altas del equipo seguir el procedimiento de acceso implementado. |
| 11 | Avance | El índice actualizado identifica 32 fichas en seis etapas. El cierre de las fichas no autoriza por sí solo el uso en producción. |
| 12 | Orden de integración | Revisar primero el contrato para actualizar la carga. El catálogo se revisa de forma independiente. Repetir los controles al combinar cambios. |
