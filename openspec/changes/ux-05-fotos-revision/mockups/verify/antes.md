# Evidencia de reproducción previa · 31/12/2026

> Registro de pruebas con datos ficticios. Las capturas de ejecución se conservan en el laboratorio. Las [maquetas](../README.md) muestran el diseño aprobado.

Estado anterior a la corrección. Consultá los [resultados posteriores](README.md) para comparar el comportamiento.

## Respuesta perdida de una foto

En una base independiente, crear un borrador CA-015 y seleccionar casa.jpg, potrero.jpg y parcela.webp. Interrumpir la entrega de la primera respuesta 201 después del guardado. La interfaz anterior ofrece Reintentar junto a dos miniaturas ya recibidas. No asumir que la posición o el nombre permiten identificar el archivo.

Al reintentar se repitió la misma clave y el mismo ID. Al sustituir el WebP por PNG, cuatro respuestas 201 correspondieron a tres archivos distintos. La API anterior interpreta la consulta propuesta como un listado corriente. En una prueba con dos imágenes devolvió ambas a la persona con acceso a la galería. Por eso el panel deberá reconocer de manera explícita si el servidor confirmó la consulta individual.

## Transición lenta

Con la misma referencia se demoraron los pedidos de lectura de Revisión en Playwright. A los 800 ms se seguía en Fotos con el botón Seguir sin fotos habilitado, sin indicación de apertura. Terminó abriendo Revisión. El ensayo reproduce la falta de respuesta visible, sin establecer una causa de infraestructura para el episodio de UX-04.

## Preparación de pruebas de referencia

La interfaz anterior 947162c abrió las ventanas separadas del encargado y del vendedor. CA-014 quedó libre en cada sesión de escritorio. Se verificaron tres arranques automáticos, el primero tras generar el índice del menú y los dos siguientes desde cero, con limpieza de los recursos temporales de cada sesión. Las comprobaciones no son observaciones de campo. El material usa el cuaderno y los archivos de UX-04.
