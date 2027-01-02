# InmoRural

Aplicación multiagencia para cargar, aprobar, mostrar y responder ofertas de terrenos y campos.

## Maquetas de las nuevas pantallas

[Explorá las maquetas por funcionalidad](docs/maquetas/README.md) y compará las vistas de computadora y celular. El índice incluye instrucciones para probar los recorridos sin conexión.

## Estado

Está especificado y en construcción. La etapa 1 de 5 está terminada.

| Ya funciona | Todavía no |
|---|---|
| Proyecto en Docker con integración continua | Carga y aprobación de ofertas |
| Datos separados por agencia en PostgreSQL | Alta de inmobiliarias y usuarios |
| Registros y trazas sin datos personales | Fotos, ubicación y mapa |
| Ingreso con Clerk y permisos por agencia | Ficha pública, catálogo y respuestas |
| Cola de trabajos | Pantallas dentro de cada inmobiliaria |

El objetivo es un software que funcione con inmobiliarias y datos reales. Para probar y mostrar se usan datos inventados.

## Levantar el proyecto

Hace falta Docker con Compose. **No hay variables de entorno que configurar**: todo tiene valores por defecto. Lo único que se carga a mano son las dos claves de Clerk, y solo para poder ingresar.

```bash
docker compose -f infra/compose.yml up --build --wait
```

El sitio queda en <https://inmorural.localhost:8443>, con un certificado local que el navegador pide aceptar. Para ingresar hacen falta las claves de una instancia de desarrollo de Clerk, en un archivo fuera del proyecto, y un usuario vinculado: está en [infra/README.md](infra/README.md).

## Probar

```bash
bash infra/controles.sh python
bash infra/controles.sh web
bash infra/controles.sh secretos
bash infra/pruebas/integral.sh
```

## Carpetas

| Carpeta | Contenido |
|---|---|
| `apps/web` | Sitio en Next.js |
| `apps/api` | API en FastAPI |
| `apps/worker` | Trabajador de tareas en segundo plano |
| `packages` | Código común y cliente generado del contrato |
| `infra` | Docker Compose, controles y entrega |
| `design-system` | Diseño aprobado |
| `knowledge-base` | Qué se construye y por qué |
| `openspec` | Especificaciones y cambios archivados |
| `Definitiva` | Documentación de base ([LEEME](Definitiva/LEEME.md)) |

## Cómo se trabaja

- [CHANGES.md](CHANGES.md) tiene las fichas, sus dependencias y las seis etapas.
- [Quién hace qué](knowledge-base/entrega/asignaciones.md): el reparto de las fichas que faltan entre las siete personas del equipo. Al clonar, preguntale a tu asistente «soy <tu nombre>, ¿qué tengo que hacer?».
- Una rama y un worktree por ficha, desde `develop`. Los pull request van contra `develop`.
- A `main` solo pasa lo probado, al cerrar una etapa y con autorización del responsable del repositorio.
- Las reglas completas están en [AGENTS.md](AGENTS.md).

Los antecedentes anteriores están en el historial de Git, en el commit `a2f12c8`.
