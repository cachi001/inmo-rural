# Laboratorios de ZEN · reglas de negocio

| Carpeta | Qué prueba | Estado |
| --- | --- | --- |
| [vigente-S6](vigente-S6/) | RN08 de R14-S6 con sus 18 casos, esquemas de entrada y salida y manifiesto | Vigente |
| [antecedente-R3](antecedente-R3/LEEME.md) | RN08 anterior, RN31 y RN33 con 24 casos | Antecedente. No usar como regla actual |

Para ejecutar ambos, con Node.js 24, desde esta carpeta:

```powershell
npm install --ignore-scripts
```

```powershell
npm test
```

Sólo se usan datos ficticios. No prueba la API, la base, los permisos ni el trabajador.
