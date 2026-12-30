# Spec Delta

## Purpose

Comprobar con números acordados que una inmobiliaria saturada no frena a otra y que la cola de fotos se recupera sin repetir efectos.

## ADDED Requirements

### Requirement: Límites aprobados antes de medir
El ensayo MUST compararse con los límites de la ficha D02 aprobados antes de correrlo. Un límite sin definir MUST quedar como pendiente y MUST NOT informarse como cumplido.

#### Scenario: Un límite no se cumple
- **WHEN** una medida supera su límite
- **THEN** el ensayo termina con error y nombra la medida

#### Scenario: Falta un límite
- **WHEN** la ficha D02 no tiene un valor para una medida
- **THEN** el informe la muestra como pendiente

### Requirement: Aislamiento con una agencia saturada
Con A saturando la cola y sus cupos, B MUST leer, guardar y tener sus fotos listas dentro de los límites, y las bajas de A MUST cumplir el suyo.

#### Scenario: A satura y B trabaja
- **WHEN** A tiene 200 fotos en la cola y sube otras 100, mientras B navega, guarda y sube 30
- **THEN** B cumple los límites de demora, de errores y de fotos listas

#### Scenario: A se da de baja a sí misma
- **WHEN** A retira ofertas mientras satura
- **THEN** ninguna baja se rechaza y todas cumplen su límite

### Requirement: Recuperación de la cola
Con un trabajador congelado hasta después de su plazo, otro MUST retomar su tarea y vaciar la cola dentro del límite. Al despertar, el primero MUST NOT confirmar.

#### Scenario: Congelar y despertar
- **WHEN** se congela el trabajador con una foto en curso, otro atiende la cola y el primero despierta después del plazo
- **THEN** cada foto queda con una sola copia registrada y ninguna tarea se pierde

#### Scenario: Respuestas perdidas
- **WHEN** el almacén guarda varias copias sin que llegue su respuesta
- **THEN** se reintentan con su espera, ninguna pasa de cinco intentos y quedan completas

### Requirement: Ensayo aislado y sin datos reales
El ensayo MUST usar una base descartable y datos inventados, y MUST borrar lo que creó aunque termine con error. Su informe MUST NOT incluir identificadores de agencias, personas ni fotos.

#### Scenario: Termina con error
- **WHEN** el ensayo se corta a la mitad
- **THEN** no quedan su base, sus objetos ni sus procesos
