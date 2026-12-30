# fotos-publicadas Specification

## Purpose

TBD - created by archiving change C-11b-private-photos-publishing. Update Purpose after archive.

## Requirements

### Requirement: Elegir y ordenar las fotos de un borrador
El encargado, el vendedor y el colaborador SHALL poder guardar en el borrador la lista ordenada de sus fotos (`fotos`); la primera es la portada. Cada foto MUST estar autorizada y ser de la misma oferta y agencia, y la lista MUST tener hasta 30. Una foto de otra revisión de la misma oferta se puede reusar sin cambiar esa revisión.

#### Scenario: Asociar en orden
- **WHEN** se guarda el borrador con tres fotos autorizadas
- **THEN** la revisión las devuelve en ese orden y quedan en las posiciones 1, 2 y 3

#### Scenario: Reordenar o quitar
- **WHEN** se guarda otra lista
- **THEN** la revisión queda exactamente con esa lista, sin duplicados; con la lista vacía, sin fotos

#### Scenario: Sin la lista
- **WHEN** se guarda el borrador sin `fotos`
- **THEN** las fotos no cambian; un borrador nuevo copia las de la revisión anterior

#### Scenario: Reusar de la aprobada
- **WHEN** el borrador nuevo lleva una foto de la revisión aprobada
- **THEN** se asocia al borrador y la aprobada sigue con las suyas

#### Scenario: Más de 30
- **WHEN** la lista tiene 31 fotos
- **THEN** la respuesta es 422 y quedan las anteriores

#### Scenario: Foto no autorizada
- **WHEN** la lista lleva una foto pendiente, lista o revocada
- **THEN** la respuesta es 422 y no cambia nada

#### Scenario: De otra oferta o agencia
- **WHEN** la lista lleva una foto de otra oferta o de otra agencia
- **THEN** la respuesta es 404 o 422 y no cambia nada

#### Scenario: Revisión enviada o aprobada
- **WHEN** se intenta cambiar las fotos de una revisión enviada o aprobada
- **THEN** la respuesta es 409 o 422, y la base tampoco lo permite

### Requirement: Vista previa y ficha con fotos
La vista previa y la ficha pública SHALL traer `imagenes` en orden, con la portada primero, y solo fotos autorizadas. Cada imagen de la ficha MUST ser `{SITIO}/api/v1/publico/{slug}/ofertas/{ref}/imagenes/{id}`. Un texto autorizado sin fotos se publica con `imagenes` vacío.

#### Scenario: Vista previa
- **WHEN** el borrador tiene dos fotos autorizadas
- **THEN** la ficha de la vista previa las lista en ese orden

#### Scenario: Ficha publicada
- **WHEN** se aprueba una revisión con fotos
- **THEN** la ficha pública lista sus imágenes en orden

#### Scenario: Ficha textual
- **WHEN** se aprueba una revisión sin fotos
- **THEN** la ficha pública tiene `imagenes` vacío y las fotos de la anterior ya no se sirven

### Requirement: Descarga revalidada
E04_03 SHALL revalidar en cada pedido que la agencia esté activa, la oferta publicada y disponible, la foto asociada a la revisión publicada y todavía autorizada, y servir solo la copia depurada con su tipo y `Cache-Control: no-store`, sin redirigir.

#### Scenario: Foto de la ficha
- **WHEN** se pide una foto de la ficha publicada
- **THEN** la respuesta es 200 con la copia depurada, `no-store`, sin `public` ni `Location`

#### Scenario: Fuera de la revisión publicada
- **WHEN** la foto está autorizada pero no en la revisión publicada, o se pide bajo otra agencia, otra referencia o un identificador que no existe
- **THEN** la respuesta es 404 sin imagen

#### Scenario: Permiso de precisión vencido
- **WHEN** vence o se revoca el permiso de una oferta con ubicación exacta
- **THEN** sus fotos dan 404 sin imagen, también por un enlace anterior

#### Scenario: Galería completa
- **WHEN** se piden juntas las 30 fotos de una ficha
- **THEN** responden todas, sin 429, y la ficha y el catálogo conservan sus lugares

#### Scenario: Baja de la oferta
- **WHEN** la oferta se oculta, se retira o se reserva
- **THEN** sus fotos dan 404 o 410 sin imagen, también por un enlace anterior

### Requirement: Revocar corta todo
Revocar una foto SHALL sacarla, en la misma operación, de todas las revisiones, correr las demás un lugar y caducar lo preparado para responder.

#### Scenario: Usada en dos revisiones
- **WHEN** el encargado revoca una foto de la publicada y del borrador
- **THEN** sale de las dos, la ficha sigue con el texto y las demás fotos, y el enlace viejo da 404 o 410 sin imagen

#### Scenario: Respuesta preparada
- **WHEN** se revoca una foto de la ficha con una respuesta preparada
- **THEN** la preparación se lee caducada y copiarla da 409 sin texto

### Requirement: Pantalla de fotos
La pantalla SHALL dejar subir JPEG o PNG, mostrar el estado de cada foto (Pendiente, Lista, Autorizada, Revocada), elegir las de la ficha, moverlas y elegir la portada. Solo con el perfil de encargado MUST mostrar Autorizar, en una lista, y Revocar, en una pendiente, lista o autorizada.

#### Scenario: Orden y portada
- **WHEN** se abre la pantalla con fotos elegidas
- **THEN** aparecen en orden y solo la primera dice «Portada»

#### Scenario: Mover y hacer portada
- **WHEN** se mueve una foto o se la hace portada
- **THEN** el orden cambia sin perder ni repetir fotos

#### Scenario: Sin perfil de encargado
- **WHEN** la abre el vendedor o el colaborador
- **THEN** ve las fotos y sus estados, sin Autorizar ni Revocar

### Requirement: Portada en el catálogo
El catálogo SHALL traer en `imagenes` la primera foto de cada oferta de la página, con la dirección de E04_03, y ninguna si la oferta no tiene fotos autorizadas.

#### Scenario: Con fotos
- **WHEN** la revisión publicada tiene fotos
- **THEN** la tarjeta muestra la primera

#### Scenario: Portada revocada
- **WHEN** se revoca la portada
- **THEN** la tarjeta muestra la siguiente, o ninguna si no quedan
