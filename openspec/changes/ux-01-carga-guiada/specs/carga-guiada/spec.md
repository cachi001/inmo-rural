## Purpose

Permitir a la inmobiliaria identificar una propiedad, guardar una ficha incompleta y continuar con sus datos comerciales sin perder lo escrito.

## ADDED Requirements

### Requirement: Crear un borrador mínimo

El panel SHALL separar los datos que quedan fijos de los comerciales y esperar la confirmación del servidor antes de avanzar.

#### Scenario: Alta de una propiedad
- **WHEN** se guarda una referencia válida, el tipo y la operación con Crear borrador y seguir
- **THEN** se abre la edición de esa propiedad con precio pendiente sin exigir nombre, zona ni superficie

#### Scenario: Lote en conjunto
- **WHEN** se indica Parte de un loteo
- **THEN** el panel exige elegir un conjunto o nombrar uno nuevo e indicar el número antes de guardar, sin elegir por la persona

### Requirement: Completar los datos al propio ritmo

El editor SHALL distinguir los requisitos de guardado y envío, conservar los detalles opcionales e interpretar importes y superficies según el tipo.

#### Scenario: Datos parciales
- **WHEN** se guarda un borrador válido todavía incompleto con Guardar y continuar
- **THEN** se abre Ubicación de la misma referencia sin enviar ni publicar la oferta

#### Scenario: Valor inválido o falta de confirmación
- **WHEN** hay un error, una respuesta incierta o un conflicto de versiones
- **THEN** se conserva la entrada y se muestra cómo corregir, reintentar o comparar antes de continuar

### Requirement: Retomar desde la cartera

La cartera SHALL ofrecer acceso directo a la edición del borrador por referencia y conservar el acceso al detalle.

#### Scenario: Salir y continuar
- **WHEN** se confirma Guardar y salir y se selecciona Continuar en la cartera
- **THEN** se edita la misma oferta con los valores guardados sin volver a crearla
