# respaldos Specification

## Purpose

Conservar fuera del servidor una copia cifrada que permita recuperar la base, las fotos y los permisos.

## Requirements

### Requirement: Copia continua cifrada fuera del servidor
El sistema MUST enviar la base y las fotos, cifradas, a un almacenamiento externo, con una demora máxima de 15 minutos.

#### Scenario: Se registra un cambio
- **WHEN** se guarda una oferta con una foto y pasan menos de 15 minutos
- **THEN** ambos están en el destino externo
- **AND** el destino no permite leer su contenido sin la clave de cifrado

#### Scenario: Se borra un objeto del almacén
- **WHEN** un objeto desaparece del almacén y vuelve a correr la copia
- **THEN** la copia externa lo conserva

#### Scenario: Sin destino configurado
- **WHEN** el entorno arranca sin destino externo
- **THEN** los servicios atienden y se informa que no hay respaldos

### Requirement: Restauración aislada y completa
Quien opera el sistema MUST poder restaurar base, fotos y permisos a un momento dado en un entorno sin acceso público.

#### Scenario: Restauración correcta
- **WHEN** se restaura con la clave custodiada
- **THEN** están los datos hasta el momento pedido, cada foto referenciada y el aislamiento entre agencias
- **AND** no se publica ningún puerto ni corre el trabajador

#### Scenario: Falta una foto o la clave
- **WHEN** falta un objeto referenciado o la clave no corresponde
- **THEN** la restauración termina con error y dice qué falta

### Requirement: Pérdida y tiempo medidos
El ensayo MUST medir la pérdida de datos y el tiempo de recuperación y compararlos con 15 minutos y 4 horas.

#### Scenario: Ensayo completo
- **WHEN** se corre el ensayo y se destruye el origen
- **THEN** informa ambas medidas y falla si supera un límite

### Requirement: Aviso de respaldo detenido
El sistema MUST avisar cuando el archivado o las copias dejan de salir.

#### Scenario: El destino no responde
- **WHEN** no se puede archivar durante 10 minutos
- **THEN** se dispara una alerta con su procedimiento, sin datos personales

#### Scenario: El servicio sigue caído
- **WHEN** el servicio de respaldo lleva más de un día sin informar
- **THEN** la alerta sigue activa

#### Scenario: Cambia el destino o su clave
- **WHEN** se carga un destino nuevo con el comando de configuración
- **THEN** la base y el servicio de respaldo usan el mismo
