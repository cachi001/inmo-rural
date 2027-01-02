## ADDED Requirements

### Requirement: Evidencia separada de preparación

El registro SHALL distinguir pruebas con datos ficticios, verificaciones del proveedor y aprobación de los responsables.

#### Scenario: Ensayo sin acceso al servidor

- **WHEN** se prueban dos agencias en una base descartable
- **THEN** el informe identifica la versión ensayada y deja pendientes los controles externos sin simular su aceptación

### Requirement: Control de reapertura y entrega

El laboratorio SHALL conservar cerrada la salida cuando falte evidencia de una baja o de la revisión de una versión.

#### Scenario: Cambio no revisado o restauración sin conciliar

- **WHEN** la revisión no corresponde al código ensayado o faltan bajas posteriores al respaldo
- **THEN** la verificación rechaza la habilitación e identifica el motivo

#### Scenario: Diferencias entre permisos y contenido

- **WHEN** se retira un permiso de imagen o ubicación
- **THEN** se comprueba que la salida ya no entrega el recurso revocado y que la otra agencia sigue aislada

### Requirement: Continuidad de las entregas locales

La verificación SHALL mantener los controles integrales, medir su duración y observar la API y la portada al cambiar de versión y al volver atrás.

#### Scenario: Entrada equivalente y migración compatible

- **WHEN** se entrega B sobre A y luego se vuelve a A con la misma entrada
- **THEN** se comprueba la continuidad desde el equipo, la persistencia de los datos y la ausencia de destinos temporales al final

#### Scenario: Fallo anterior a la activación

- **WHEN** falla la migración o no arranca la API candidata
- **THEN** la versión sana conserva el tráfico y se retiran las candidatas fallidas

### Requirement: Atribución de las imágenes de muestra

Cada página institucional con una imagen de muestra SHALL identificar su autor, enlazar el original e indicar la licencia y el recorte.

#### Scenario: Fotografías diferentes por página

- **WHEN** una persona visita Inicio o Nosotros
- **THEN** encuentra antes del pie las referencias de las dos fotos de Inicio o de la foto de la casa en Nosotros, respectivamente
