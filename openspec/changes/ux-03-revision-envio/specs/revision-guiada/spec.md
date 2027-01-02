## Purpose

Verificar la ficha actual y lograr que una autorización y un envío correspondan a esa versión.

## ADDED Requirements

### Requirement: Solicitud de difusión por versión

La API SHALL comprobar agencia, perfil, borrador completo y versión esperada antes de registrar un pedido interno. La bandeja solo muestra pedidos vigentes y fichas en revisión.

#### Scenario: Solicitud única
- **WHEN** el vendedor solicita permiso y reintenta la misma operación
- **THEN** hay un solo pedido vigente en su inmobiliaria y la ficha sigue en borrador

#### Scenario: Cambio de versión
- **WHEN** cambia el borrador o el encargado registra su decisión
- **THEN** el pedido anterior deja de figurar y la ficha no se envía automáticamente

### Requirement: Corrección directa

El último paso SHALL separar los faltantes, indicar responsables, mostrar la vista previa de la versión y permitir reintentar una comprobación fallida.

#### Scenario: Solo falta el paraje
- **WHEN** el vendedor corrige el paraje desde Revisión
- **THEN** se enfoca ese campo y al guardarlo se vuelve a Revisión sin recorrer el asistente

### Requirement: Enviar y decidir

La API SHALL revalidar contenido, fotos y permiso de difusión al enviar y al aprobar. El colaborador prepara, el vendedor puede enviar y el encargado decide.

#### Scenario: Falta o denegación de permiso
- **WHEN** no hay autorización de difusión para el borrador
- **THEN** no se permite el envío y el borrador se conserva

#### Scenario: Devolución
- **WHEN** el encargado devuelve la revisión indicando un motivo
- **THEN** la ficha informa el motivo y habilita la corrección sin reemplazar la versión pública anterior
