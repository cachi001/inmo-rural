# qr-e-impresion Specification

## Purpose

Compartir una oferta fuera de línea: un código QR que no cambia con el estado y una hoja para imprimir.

## Requirements

### Requirement: QR estable
El código QR SHALL llevar a la dirección pública de la oferta, que no cambia con su estado.

#### Scenario: Propiedad reservada o cerrada
- **WHEN** alguien escanea el QR de una propiedad reservada, vendida o alquilada
- **THEN** llega a la misma dirección y ve el aviso de su estado

#### Scenario: Reserva liberada
- **WHEN** se libera la reserva de una propiedad publicada
- **THEN** el mismo QR vuelve a mostrar la ficha

#### Scenario: Propiedad que se volvió a ofrecer
- **WHEN** la propiedad tiene otra oferta con referencia nueva
- **THEN** el QR anterior no redirige a ella

### Requirement: QR solo de lo disponible
La página del QR SHALL mostrar el código solo si la oferta está publicada y disponible.

#### Scenario: Oferta no disponible
- **WHEN** se abre la página del QR de una oferta que no está disponible
- **THEN** se ve el mismo aviso que en su ficha, sin el código

#### Scenario: Sin servicio
- **WHEN** no se puede comprobar el estado
- **THEN** la página del QR responde 503 con el mismo aviso que la ficha

### Requirement: Impresión desde el navegador
Una oferta disponible SHALL poder imprimirse en una hoja A4 con sus datos públicos, el QR, la referencia y la fecha de impresión.

#### Scenario: Oferta disponible
- **WHEN** se imprime su ficha
- **THEN** la hoja no lleva menús, botones ni mapa y aclara que los datos pueden cambiar

#### Scenario: Textos muy largos
- **WHEN** la descripción o las características no entran en la hoja
- **THEN** se recortan en la hoja, que sigue siendo una sola, y se leen completas en la ficha

#### Scenario: Oferta no disponible
- **WHEN** se imprime la página de una oferta reservada o cerrada
- **THEN** la hoja solo lleva el aviso
