# Ensayo de consultas y degradación · Coevo R3

Laboratorio desechable. Requiere Docker con Compose, Node.js con npm y tar. El archivo compose.yaml usa la red interna de un proyecto nuevo sin puertos publicados. PostgreSQL y Redis usan memoria temporal. Las imágenes y los paquetes pueden requerir acceso al registro al preparar el entorno. No ejecutar contra la base de una inmobiliaria ni reutilizar los valores de conexión del ensayo.

## Qué compara

- Dos agencias, cada una con 12.000 puntos deterministas sintetizados en EPSG 4326. Mismas referencias y diferentes precios. Búsquedas por agencia, disponibilidad, intersección con una ventana, orden por ID y primera página de hasta 25.
- Detalle completo frente a referencia indexada. El ensayo sólo usa tres campos, sin copiar datos ni funciones privadas de producción.
- Primera ronda base de control y segunda ronda comparar con dos estrategias, 160 consultas de cada patrón por camino. Las dos primeras ventanas de cada ronda se repiten sobre cuatro zonas precargadas. El último patrón usa 160 ventanas diferentes. Las comprobaciones de igualdad incluyen los identificadores, la agencia, la referencia, el precio y el orden.
- Se detiene Redis antes de iniciar un cliente, se reinicia vacío y se detiene PostgreSQL con una clave de Redis activa. Los datos temporales desaparecen al detener cada servicio. No ejecutar los pasos fuera de orden.

## Reproducir en PowerShell

Ejecutar dentro de una copia limpia de la carpeta Laboratorio con Docker Desktop en modo Linux. Los comandos preparan dependencias sólo en esa copia. Los informes de ejecución quedan en la salida del terminal. El archivo [Resultados.json](Resultados.json) conserva el ensayo original. El arranque y apagado se limitan al identificador aleatorio de Compose creado para esta sesión.

```powershell
$proyecto = 'coevo-lab-' + [guid]::NewGuid().ToString('N').Substring(0,12)
function Invoke-CoevoEnsayo {
    docker compose -p $proyecto @args
    if ($LASTEXITCODE -ne 0) { throw 'Falló el ensayo de Coevo.' }
}
npm.cmd ci --ignore-scripts --no-fund --no-audit
if ($LASTEXITCODE -ne 0) { throw 'Falló la instalación local.' }
tar.exe -czf dependencias.tgz node_modules
if ($LASTEXITCODE -ne 0) { throw 'No se pudieron preparar las dependencias.' }
Invoke-CoevoEnsayo config --quiet
try {
    Invoke-CoevoEnsayo up -d --wait datos cache
    Invoke-CoevoEnsayo run --no-deps -T --rm prueba base
    Invoke-CoevoEnsayo stop -t 2 cache
    Invoke-CoevoEnsayo run --no-deps -T --rm prueba sin-redis
    Invoke-CoevoEnsayo up -d --wait cache
    Invoke-CoevoEnsayo run --no-deps -T --rm prueba recuperado
    Invoke-CoevoEnsayo run --no-deps -T --rm prueba comparar
    Invoke-CoevoEnsayo stop -t 6 datos
    Invoke-CoevoEnsayo run --no-deps -T --rm prueba sin-postgres
} finally {
    Invoke-CoevoEnsayo down --timeout 5
}
```

Usar el mismo nombre de proyecto durante los pasos. El modo base requiere una base temporal nueva. Una repetición debe comenzar con un identificador nuevo. El último paso debe ejecutarse antes de que venza la clave de 90 segundos. Si ya venció, repetir el ensayo completo. El cliente exige que la clave esté presente para considerar válida la interrupción.

## Interpretación y versiones

Los tiempos son del proceso Node e incluyen red local, controladores y deserialización. Son secuenciales y sensibles a la carga y virtualización del equipo. No indican capacidad en solicitudes por segundo, rendimiento real del sitio ni tiempo de conmutación. Cada prueba termina con error si falla una aserción. El ensayo de base usa la variante A para la caída de Redis. La variante B comprueba la caída de SQL. La generación por agencia es un mecanismo de laboratorio que no está implementado en R2.

Versiones observadas en Linux x86_64. Las etiquetas del archivo de Compose pueden cambiar. Para repetir con las imágenes originales se pueden usar estas referencias en la copia de laboratorio.

- node@sha256:deb5d6677935319519001805859a80efb24b45a7e9e291f574809f3b938eba6f
- redis@sha256:3811787313eba226a2ef38658c6ccb91cd5e110edc89c37767de373120a0e5a0
- postgis/postgis@sha256:681931a625df344215e9b8998bf34daf146b6a395ceacee4439eb9c85869239f

No es un Compose de producción. Las imágenes del ensayo son las disponibles localmente. Revalidar versiones, soporte y procedimientos operativos antes de contratar o desplegar.
