# cupos-por-agencia Specification

## Purpose

Que la actividad de una inmobiliaria no impida trabajar a las demás ni demore las bajas, propias o ajenas.

## Requirements

### Requirement: Cupo por inmobiliaria
La API SHALL limitar cuántos pedidos simultáneos atiende y deja en espera por inmobiliaria, por separado para catálogo y ficha, fotos públicas, lecturas del panel, guardados y carga de fotos. Una sola inmobiliaria MUST NOT ocupar más de la mitad de los lugares de un tipo.

#### Scenario: Búsquedas agotadas en una inmobiliaria
- **WHEN** A ocupa todo su cupo de catálogo y ficha
- **THEN** el exceso de A recibe 429 y las consultas de B responden

#### Scenario: Panel agotado en una inmobiliaria
- **WHEN** A ocupa todo su cupo de lecturas, de guardados o de carga de fotos
- **THEN** B lee, guarda y carga fotos

#### Scenario: Un tipo no agota a otro
- **WHEN** A agota su cupo de fotos públicas
- **THEN** la ficha y el catálogo de A siguen respondiendo

#### Scenario: Galería completa
- **WHEN** se piden juntas las 30 fotos de una ficha
- **THEN** responden todas, sin 429

### Requirement: Bajas y reservas con capacidad propia
Ocultar, proteger la ubicación, retirar, reservar, cerrar y autorizar o revocar una foto SHALL tener capacidad propia, incluida la comprobación del permiso. Ningún otro tipo de pedido MUST ocuparla.

#### Scenario: Retirar con todo lo demás agotado
- **WHEN** A tiene agotados el catálogo, las fotos, las lecturas, los guardados y la carga de fotos
- **THEN** A retira una oferta, reserva otra, cierra otra que estaba disponible y revoca una foto, todo dentro de 1,5 segundos

#### Scenario: Muchas bajas de una inmobiliaria
- **WHEN** A acumula bajas hasta agotar su cupo
- **THEN** una baja de B se atiende sin esperar a que terminen todas las de A

### Requirement: Rechazo reconocible
Superar un cupo o el plazo de espera SHALL dar 429 con `Retry-After`, sin efecto en los datos. Una dependencia obligatoria caída MUST dar 503.

#### Scenario: Guardado rechazado
- **WHEN** un guardado recibe 429 y se repite con la misma clave de intento
- **THEN** se aplica una sola vez

#### Scenario: Base caída
- **WHEN** la base no responde
- **THEN** la respuesta es 503 y no 429

### Requirement: Un tercero no agota un cupo ajeno
Un pedido del panel sin sesión válida MUST NOT ocupar lugares. Una sola persona MUST NOT ocupar más de la mitad del cupo de una inmobiliaria, tenga o no permiso en ella.

#### Scenario: Persona de otra inmobiliaria
- **WHEN** una persona de B repite pedidos sobre la dirección de A
- **THEN** recibe 404 o 429 y el equipo de A sigue trabajando

### Requirement: Primer golpe de visitas
La API SHALL atender 20 visitas que entran en el mismo instante, repartidas entre dos inmobiliarias, con menos del 1 % de errores. Un 429 MUST contarse como error.

#### Scenario: Pasada corta
- **WHEN** 20 visitantes entran juntos y navegan durante 15 segundos
- **THEN** falla menos del 1 % y el percentil 95 queda en hasta 800 ms

### Requirement: Rechazos medidos sin identificar
La API SHALL contar los rechazos por tipo de pedido. La medida MUST NOT incluir la inmobiliaria, la persona ni la dirección pedida.

#### Scenario: Cupo superado
- **WHEN** se rechaza un pedido por cupo
- **THEN** aumenta el contador de su tipo, sin otro dato
