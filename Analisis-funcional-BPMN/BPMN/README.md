# Procesos de Coevo en BPMN 2.0

[Manual completo](../Manual-funcional-Coevo-BPMN.md) · [Álbum PDF](../pdf/Procesos-BPMN-Coevo.pdf) · [Historias y reglas](../Historias-y-reglas.md) · [Otros diagramas](../Diagramas.md)

Los modelos representan la versión [21a9866](https://github.com/coevoagency-dotcom/coevo-inmobiliarias/tree/21a98662b221df6af09b8ad8e6c09e063a42d730) y el relevamiento disponible. Una rama documentada como manual, prevista o simulada conserva ese límite. Los cambios hacia Clerk y PostGIS se describen en [Arquitectura objetivo](../Arquitectura-objetivo.md).

Abrí el archivo .bpmn en un modelador compatible con BPMN 2.0 para editar tareas, carriles y conexiones. El SVG es la vista estática del modelo. Si cambia el modelo, volver a exportar esa vista y revisar reglas e historias asociadas. El número de lámina coincide con el orden de los procesos.

Las flechas continuas muestran la secuencia dentro de un participante. Las discontinuas muestran intercambios entre participantes. Los rombos con X indican una elección o una reunión de alternativas. Los círculos de borde grueso cierran una rama. Las tareas azules son automáticas. Para asignar una responsabilidad usá el carril y el tipo de tarea.

Validación técnica de los 15 modelos según el esquema XML de [BPMN 2.0.2](https://www.omg.org/spec/BPMN/2.0.2) incluido en bpmn-moddle 10.4.0, con importación y reexportación en bpmn-js 18.33.1 y segunda validación del XML. Los modelos son descriptivos. La validación operativa corresponde a la inmobiliaria.

| Proceso | Objeto | Modelo | Vista | Reglas | Historias |
| --- | --- | --- | --- | --- | --- |
| P01 | El trabajo comercial de Romero | [P01.bpmn](P01.bpmn) | [SVG](SVG/P01.svg) | RN01–RN03 | HU01–HU02 |
| P02 | Agencia, invitación y entrada al panel | [P02.bpmn](P02.bpmn) | [SVG](SVG/P02.svg) | RN04–RN06 | HU03–HU05 |
| P03 | Alta a partir de texto o carga manual | [P03.bpmn](P03.bpmn) | [SVG](SVG/P03.svg) | RN07–RN09 | HU06–HU08 |
| P04 | Ubicación, contorno y precisión pública | [P04.bpmn](P04.bpmn) | [SVG](SVG/P04.svg) | RN10–RN12 | HU09–HU11 |
| P05 | Guardar, publicar y retirar una ficha | [P05.bpmn](P05.bpmn) | [SVG](SVG/P05.svg) | RN13–RN15 | HU12–HU14 |
| P06 | Encontrar inmuebles en el catálogo | [P06.bpmn](P06.bpmn) | [SVG](SVG/P06.svg) | RN16–RN18 | HU15–HU17 |
| P07 | Leer, consultar e imprimir la ficha | [P07.bpmn](P07.bpmn) | [SVG](SVG/P07.svg) | RN19–RN21 | HU18–HU20 |
| P08 | Responder enviando una ficha | [P08.bpmn](P08.bpmn) | [SVG](SVG/P08.svg) | RN22–RN24 | HU21–HU23 |
| P09 | Reservar, cerrar y volver a ofrecer | [P09.bpmn](P09.bpmn) | [SVG](SVG/P09.svg) | RN25–RN27 | HU24–HU26 |
| P10 | Registrar y eliminar interesados | [P10.bpmn](P10.bpmn) | [SVG](SVG/P10.svg) | RN28–RN30 | HU27–HU29 |
| P11 | Cruzar oferta y demanda y marcar avisos | [P11.bpmn](P11.bpmn) | [SVG](SVG/P11.svg) | RN31–RN33 | HU30–HU32 |
| P12 | Preparar publicaciones y videos | [P12.bpmn](P12.bpmn) | [SVG](SVG/P12.svg) | RN34–RN36 | HU33–HU35 |
| P13 | Loteos y pieza «Desde arriba» | [P13.bpmn](P13.bpmn) | [SVG](SVG/P13.svg) | RN37–RN39 | HU36–HU38 |
| P14 | Interpretar el resumen de actividad | [P14.bpmn](P14.bpmn) | [SVG](SVG/P14.svg) | RN40–RN42 | HU39–HU41 |
| P15 | Portales y seguimiento fuera del sistema | [P15.bpmn](P15.bpmn) | [SVG](SVG/P15.svg) | RN43–RN45 | HU42–HU44 |
