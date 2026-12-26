# Qué cambia respecto de R14 · S1

**R14 · S1 · Documento de trabajo.** Las once decisiones están pendientes de validación. Los resultados se expresan como condiciones que habrá que comprobar. No hay autorización de inicio.

[Supuestos y datos faltantes](Supuestos.md) · [Reglas](Reglas.md) · [Backlog](Backlog.md) · [Casos de RN08](Publicacion.md)

## Alcance de la actualización

Esta edición aplica las 54 elecciones recomendadas del cuestionario de Romero a las once decisiones pendientes. Se conservan los identificadores para comparar con las actas futuras. No se escribió en las versiones de referencia ni se cambiaron servicios, código del producto, datos o permisos.

| Área | Qué usar desde ahora | Qué sigue sin demostrarse |
| --- | --- | --- |
| Especificación | Nueve módulos y servicios transversales. HU12 y HU25 quedan parciales por el rol que retira o cierra y por la ausencia de totales comerciales. | Permisos reales, fuentes y ratificación de Romero. |
| Reglas | 50 reglas con 47 textos precisados y 3 exclusiones sin cambio. Sólo RN08 pertenece al motor activo. | Conformidad del paquete y comparación en dos agencias. |
| Plan | Cada una de las 67 líneas conserva identificación, prioridad, dependencia, estimación y sprint. Se agregan criterios y referencias. | Disponibilidad diaria, soporte y eventual ampliación del plazo para B64. |
| API y datos | 49 operaciones, 84 esquemas, 19 tablas, 197 atributos y 54 relaciones. Notas de dominio adicionales sin nuevos campos obligatorios ni rutas. | Despliegue, migraciones, recuperación y pruebas sobre la aplicación real. |
| Validación | 37 pruebas pendientes y nueve variantes de RN08 por agencia. 21 ejemplos JSON de estructura, seis más que R14. | Las mediciones y firmas no se generan a partir de las recomendaciones. |

## Cómo cambiar el plan cuando responda Romero

| Si cambia la respuesta | Revisar | Repetir o estimar |
| --- | --- | --- |
| D04 exige portada o permite casas sin cubierta | RN08, RN14, RN19, RN49 y el lote D12. | B26, B28, B29, B77 y B82. Repetir PR14, PR21 y PR29. |
| D05 prohíbe cierre directo o pide un comprobante digital en el sistema | RN05, RN25, RN26 y E05_04. | B04, B31 y PR07. Si se requiere adjunto, estimar persistencia, permisos y API. |
| D05 exige abrir WhatsApp o D06 incorpora personas | RN24, RN28, RN29 y el punto de medición D10. | B37, B38, AC1 y AC2. Revisar D06 completa y B44 antes de recontacto. |
| D07 cambia el dueño o D08 fija metas más exigentes | RN03, RN43, RN45 y RN48. | B54, B55, B60b, B94 y AC3. Estimar capacidad extra si la prueba no alcanza. |
| D10 cambia objetivo o muestra | RN02, RN03 y el protocolo de B61. | Ajustar el libro y revalidar D17 antes de medir. No modificar metas después de observar los resultados para justificar un éxito. |
| Cambia versión, política o autorización | RN47 y RN50. | Conservar la evidencia anterior, revisar D12 y repetir controles con la nueva candidata en B57 y B59. Verificar la nueva D17 antes de B63. |

## Evidencia y fuentes

- La tabla [Supuestos-54](trazabilidad/Supuestos-54.csv) conserva la letra de origen, el texto de cada alternativa, el criterio provisional y los efectos declarados en el cuestionario. Respuesta y evidencia permanecen vacías. D10-07 y D17-04 se tratan como condiciones a cumplir.
- La tabla [Reglas-50](trazabilidad/Reglas-50.csv) conserva la regla anterior de R3, la aplicación previa de R14 y la nueva formulación. Una relación adicional identifica un impacto de diseño, sin alterar las dependencias contractuales.
- La [auditoría de referencia](Auditoria.md) describe el punto de partida anterior. Sus validaciones corresponden a los archivos de aquella edición.
- Fuentes locales de comparación en el directorio de informes de Coevo 21a9866. Especificacion-MVP-R14 y Validacion-Romero-R14, en particular Decisiones.csv, Backlog-14.csv, Reglas-50.csv, Cuestionario.md e Impactos-162.csv.
