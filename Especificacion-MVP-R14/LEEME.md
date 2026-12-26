# Coevo Inmobiliarias · Especificación del piloto de Romero

**Perfil acelerado de 14 sprints sobre arquitectura R3.** Ensayo de respuesta comercial en las semanas 27 y 28, sujeto a D17. Consulta anónima, ficha vigente y respuesta lista para copiar. No hay envío real, captación de compradores ni operación productiva.

[Auditoría de la documentación](Auditoria.md) · [Informe y fichas en PDF](Coevo-Especificacion-R14.pdf) · [Control editable](outputs/01a2aa37-9081-7992-8ef1-7279cbdd00b6/Control-Piloto-R14.xlsx) · [Plan y diagrama de ejecución](Plan.md)

## Lectura por módulo

| Unidad | Alcance funcional | Estado | API piloto | API fuera | Tablas | Horas propias | USD equipo |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [E01](modulos/E01.md) | Agencias, usuarios y permisos | Acceso y aislamiento | 13 | 0 | 4 | 99 | 2.950 |
| [E02](modulos/E02.md) | Inventario y publicación | Alta manual y publicación | 13 | 1 | 5 | 242 | 7.280 |
| [E03](modulos/E03.md) | Ubicación y lotes | Ubicación y lotes | 3 | 0 | 1 | 104 | 3.175 |
| [E04](modulos/E04.md) | Catálogo y respuesta comercial | Catálogo y respuesta | 6 | 0 | 1 | 265 | 7.980 |
| [E05](modulos/E05.md) | Disponibilidad y operaciones | Disponibilidad y cierres | 8 | 0 | 3 | 94 | 2.875 |
| [E06](modulos/E06.md) | Interesados y seguimiento | CRM deshabilitado | 0 | 12 | 0 | 0 | 0 |
| [E07](modulos/E07.md) | Contenido y archivos | Fotos y derechos | 5 | 3 | 2 | 106 | 3.255 |
| [E08](modulos/E08.md) | Panel de control | Historial sin tablero | 0 | 4 | 1 | 0 | 0 |
| [E09](modulos/E09.md) | Operación asistida y portales | Operación manual | 0 | 11 | 0 | 40 | 1.180 |
| [ET](modulos/ET.md) | Servicios transversales | Plataforma y verificación | 1 | 0 | 2 | 564 | 17.170 |

ET concentra las capacidades transversales y no es un décimo módulo comercial. Los costos de validación de E06 y E08 se incluyen en las tareas de las demás unidades. No se agregan horas al plan anterior. Total de 1.514 h y USD 46.608,99 incluido el ensayo.

## Material para revisión

- [Plan y condiciones de avance](Plan.md) · [Calendario](trazabilidad/Calendario-14.csv) · [Backlog con historias, criterios y dependencias](trazabilidad/Backlog-14.csv) · [Destino de los 101 trabajos](trazabilidad/Destino-101.csv)
- [50 reglas con impacto y responsables](trazabilidad/Reglas-50.csv) · [44 historias de origen](trazabilidad/Historias-44.csv) · [Transiciones del piloto](trazabilidad/Transiciones.csv) · [Impacto en las 100 transiciones](trazabilidad/Impacto-transiciones.csv)
- [API por módulo](api/Contratos.md) · [OpenAPI](api/openapi.json) · [80 operaciones de origen](api/Matriz-80.csv) · [Permisos](api/Permisos.csv) · [Casos JSON](api/Casos-contrato.json)
- [PostgreSQL y PostGIS](datos/Modelo.md) · [DBML](datos/Modelo-Coevo.dbml) · [Diccionario](datos/Diccionario.csv) · [Relaciones](datos/Relaciones.csv)
- [15 criterios de R3 y límites para B57](Criterios.md) · [Ocho críticos](trazabilidad/Criticos-8.csv) · [Decisiones](trazabilidad/Decisiones.csv) · [Aceptación de 37 casos](trazabilidad/Aceptacion-37.csv) · [Tratamiento de 55 pruebas](trazabilidad/Pruebas-55.csv)
- [Diagrama del piloto](diagramas/Piloto.svg) · [Mermaid](diagramas/Piloto.mmd) · [Relaciones](diagramas/Relaciones.svg) · [Mermaid de datos](diagramas/Relaciones.mmd). Cada módulo contiene además su fuente Mermaid y su SVG.

## Condiciones de lectura

Esta edición propone usar la copia local sin abrir WhatsApp. Es una interpretación conservadora del ensayo sin envíos que debe confirmarse en D05 y D10. La herramienta no puede recuperar texto que ya se copió. El contacto de la agencia y la identidad del equipo de prueba son distintos de los datos de compradores.

ZEN ejecuta únicamente RN08. RN31 y RN33 quedan deshabilitadas. La conversión de superficie y el cálculo rural permanecen en el backend. Los hechos de negocio se mantienen sin habilitar un tablero comercial. E09 conserva un procedimiento asistido sin conexión a portales.

**Origen y vigencia.** Base documental Coevo 21a9866, Revision-R3 y Piloto-Romero-R3 del espacio de trabajo. Los nuevos límites del perfil, fechas de integración por operación y controles se presentan para acuerdo. En caso de discrepancia, para el piloto utilizar esta propuesta junto con las decisiones documentadas y mantener R3 como arquitectura de referencia. Los CSV usan UTF-8 con separador punto y coma. No se ejecutaron cambios en código, datos ni servicios.
