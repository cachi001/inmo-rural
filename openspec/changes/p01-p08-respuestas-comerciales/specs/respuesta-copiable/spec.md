# Spec Delta

## MODIFIED Requirements

### Requirement: Pantalla «Responder consultas»
La web SHALL ofrecer las ofertas publicadas y disponibles, mostrar el texto preparado y copiar o compartir solo la respuesta revalidada por la API para ese intento. El selector y las acciones SHALL permanecer bloqueados hasta finalizar también la operación del navegador.

#### Scenario: Copiar desde la pantalla
- **WHEN** se elige una oferta y se toca «Copiar respuesta»
- **THEN** solo al completarse la escritura se confirma la copia con la referencia seleccionada

#### Scenario: La propiedad dejó de ofrecerse
- **WHEN** se vuelve a preparar una propiedad que ya no está publicada y disponible
- **THEN** la pantalla lo avisa y no pasa a otra propiedad por su cuenta

#### Scenario: La oferta cambió antes de preparar
- **WHEN** la API responde 409 al preparar
- **THEN** la pantalla ofrece «Preparar de nuevo», que vuelve a leer la cartera

#### Scenario: La oferta cambió
- **WHEN** la API responde 409 al copiar o compartir
- **THEN** la pantalla indica el cambio y pide una nueva preparación sin entregar el texto anterior

#### Scenario: Segundo toque y pérdida de señal
- **WHEN** el dispositivo bloquea el menú y luego se intenta compartir o copiar, incluso sin señal
- **THEN** se solicita otra validación y se impide la salida de texto sin confirmación

#### Scenario: Escritura lenta o cancelada
- **WHEN** termina con éxito, cancelación o error la operación del portapapeles o del menú
- **THEN** la selección se libera y no hay confirmación de éxito si no se completó

## ADDED Requirements

### Requirement: Precisión comercial de las superficies
La ficha y la respuesta SHALL mostrar la misma superficie exacta con separadores argentinos. El redondeo monetario SHALL ser independiente del área.

#### Scenario: Campo pequeño
- **WHEN** se consulta un campo de 50 m²
- **THEN** ambos textos muestran 0,005 ha

#### Scenario: Vivienda o lote
- **WHEN** se responde por una casa o un lote
- **THEN** la casa comunica la superficie cubierta y el lote la ofrecida en metros cuadrados sin recortar decimales
