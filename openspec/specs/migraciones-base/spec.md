# migraciones-base Specification

## Purpose

Cambiar el esquema de forma repetible y sin perder datos.

## Requirements

### Requirement: Esquema solo por migraciones
El entorno MUST aplicar las migraciones antes de iniciar la API y el trabajador, con un usuario que ellos no usan.

#### Scenario: Entorno nuevo
- **WHEN** se levanta el entorno desde cero
- **THEN** la API recibe tráfico solo con el esquema al día

#### Scenario: Entorno existente de C-01
- **WHEN** se actualiza un entorno creado con C-01
- **THEN** se crean los usuarios y las tablas sin borrar el volumen de datos

#### Scenario: Migración defectuosa
- **WHEN** una migración falla
- **THEN** los servicios nuevos no arrancan y el error nombra la migración sin mostrar claves

### Requirement: Repetición sin efectos
Volver a aplicar las migraciones MUST NOT cambiar el esquema ni los datos.

#### Scenario: Segunda ejecución
- **WHEN** se aplican otra vez
- **THEN** el esquema y los recuentos son iguales

### Requirement: Recuperación de una interrupción
Una migración interrumpida MUST dejar la base en el estado anterior.

#### Scenario: Corte a la mitad
- **WHEN** el proceso se corta durante la migración y se vuelve a ejecutar
- **THEN** no quedan tablas a medias, los recuentos coinciden y la migración termina

### Requirement: Compatibilidad con la versión anterior
La versión anterior de los servicios MUST seguir leyendo y escribiendo con el esquema nuevo.

#### Scenario: Volver atrás
- **WHEN** se vuelve a la versión anterior con una migración posterior aplicada
- **THEN** una lectura y una escritura de ensayo funcionan y no se pierden datos
