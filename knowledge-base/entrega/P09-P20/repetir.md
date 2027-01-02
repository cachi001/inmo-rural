# Cómo repetir las comprobaciones locales de UX-01

Ejecutá estos pasos en una copia limpia de la rama documental, desde la raíz del repositorio. Los comandos usan Python 3.11 o posterior con PyYAML y Git. Para el último paso se necesita `promtool`. Conservá las planillas completadas en una carpeta de trabajo independiente.

## 1. Identificar el alcance

```sh
python -B knowledge-base/entrega/UX-04/T24/identificar.py
```

Comprobá la rama, la revisión base, la cantidad de archivos y la huella. La herramienta incluye archivos locales que Git reconoce en las rutas indicadas. Cambiar la revisión, los archivos o los finales de línea puede alterar el resultado. Este inventario corresponde a la copia local.

## 2. Contrastar las matrices

El siguiente comando vuelve a escribir [AC1.csv](AC1.csv) y [Accesos.csv](Accesos.csv). Usá una copia de ensayo y revisá la diferencia antes de conservarla.

```sh
python -B knowledge-base/entrega/P09-P20/inventario.py
git diff -- knowledge-base/entrega/P09-P20/AC1.csv knowledge-base/entrega/P09-P20/Accesos.csv
```

Con la base `947162c` se esperan 31 filas de alcance y 44 de acceso, sin contar los encabezados. El segundo archivo expresa resultados esperados a partir de la matriz de permisos. Para comprobarlos por la API hacen falta las pruebas de integración de la versión correspondiente.

## 3. Simular la decisión de apertura

```sh
python -B knowledge-base/entrega/P09-P20/salida.py
```

En una copia limpia el resultado esperado incluye 45 rechazos, un caso positivo y 16 decisiones de retorno. Al faltar el registro privado de la versión, el programa debe mostrar «P20 BLOQUEADA» y terminar con código 2. Es una comprobación intencional. Nunca uses un registro ficticio para acreditar una apertura. La herramienta no realiza despliegues ni consulta GitHub.

## 4. Probar las alertas de disco

Desde la raíz, ejecutá en un entorno de prueba con `promtool` y espacio temporal disponible.

```sh
cd knowledge-base/entrega/P09-P20
promtool check rules disco.yml
promtool test rules prueba-disco.yml
```

Se esperan dos reglas válidas y el resultado `SUCCESS`. [Interpretar las alertas](operacion.md#pocoespacio). Las reglas usan métricas sintéticas y se mantienen separadas de la configuración activa.

[Volver al índice de la entrega](../UX-01.md)
