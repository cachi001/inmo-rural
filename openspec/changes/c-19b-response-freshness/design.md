# Design

## Context

E04_06 ya revalida antes de entregar (C-09) y la web copia y comparte por ahí (C-19a). El catálogo existe solo por agencia (`catalogo_publico`, `0017`). La ficha pública (E04_02) ya entrega 404, 410 y el punto que corresponde. RN11: el dibujo privado no se difunde.

## Goals / Non-Goals

**Goals:** los de la propuesta, sin debilitar la separación por agencia fuera de la función nueva.

**Non-Goals:** cambiar E04_01, E04_06 o sus reglas; proveedores nuevos; cupos (C-18c); indexación (sigue `noindex`).

## Decisions

1. **Función aparte**, `catalogo_publico_general`, `STABLE SECURITY DEFINER` de `inmorural_funciones`, `search_path` fijo y solo `EXECUTE` para `inmorural_api`. Mismas columnas y reglas que `catalogo_publico`. Alternativa descartada: permitir `slug` nulo en la actual, que mezcla dos aislamientos en una función.
2. **Orden y cursor** por `(creado_en, id)`; el cursor lleva `agencia/referencia`, porque la referencia se repite entre agencias. Índice parcial `oferta (creado_en DESC, id DESC)` sobre publicadas y disponibles.
3. **Portadas:** `portadas_publicas` se llama por cada agencia de la página (hasta 25).
4. **Conciliación en la acción del servidor:** tras un resultado incierto, `ET_01`; confirmado al preparar, se lee con E04_05; confirmado al copiar, se repite E04_06 con la misma clave. No se guarda el texto.
5. **Visor:** misma lectura E04_02 en el servidor; al navegador solo llegan título, superficie, precio, punto público y precisión. MapLibre con `ARGENMAP`, `pitch` 52 y sin terreno. La CSP de la ruta habilita solo el mapa. Gobernanza CRITICO: las pruebas de qué llega al navegador se escriben primero.
6. **Portada y páginas:** servidor, formularios `GET`, sin JavaScript propio salvo el menú que ya existe. Fotos en `public/`, sin pedirlas a otro sitio.
7. **Identificadores reservados:** una sola lista en la API (alta) y en `publico/disponible.ts`, con una prueba que avisa si aparece una página de primer nivel sin sumar.

## Risks / Trade-offs

- [El catálogo general suma carga al grupo público de 2 conexiones] → se mide con el ensayo de C-18b; los límites por origen llegan con C-18c.
- [Un error en la función expone datos de otra agencia] → pruebas con dos agencias y todos los estados, en PostgreSQL real, y revisión de seguridad.
- [Sin relieve ni foto, el visor aporta poco] → aceptado; el fondo se cambia en un archivo.
- [Puede haber otra migración `0020` en otra rama] → quien entra segundo renumera.

## Migration Plan

`0020` crea función e índice; la bajada los quita. No toca datos. Antes de entregar, comprobar que ninguna inmobiliaria use un identificador reservado.

## Open Questions

- Fotos de la portada: la maqueta las toma de Wikimedia Commons. Falta autorizar su descarga y anotar autor y licencia.

## UI Mockups

- Design system revision: 7
- Decision: yes (2026-12-29)
- Mockups: mockups/ (copia de las de C-04 con lo que cambia)
- Approval: approved (2026-12-29, by user) para respuesta, catálogo general, portada, Nosotros y Sumá tu inmobiliaria. Recorrido 3D y lotes: approved (2026-12-30, by user)
- Preview: rendered (2026-12-29, mockups/previews/)

## Recorrido 3D y lotes (aprobado el 2026-12-30 por Emiliano)

- Reemplaza lo que este documento diga antes sobre el recorrido sin contorno ni lotes.
- Imagen: Esri con clave; sin clave, IGN y Sentinel-2. Relieve: AWS terrain tiles. Mapa: MapLibre.
- Contorno: solo revisión publicada, exacta y con permiso vigente. Cambia RN11; va en `knowledge-base/11`.
- Lotes: sin tablas nuevas. Son las ofertas publicadas cuyo inmueble comparte `conjunto_id`.
- Lectura pública por una función SECURITY DEFINER nueva (`0021`), como el catálogo.
- La clave es de aplicación pública y llega al navegador; no va al repositorio ni a las imágenes.
- Pendiente antes de publicar: restringir la clave por dirección, consultar a Esri sobre marcar contornos y confirmar la licencia del IGN.
- Probado por Emiliano (2026-12-30): arrastrar mueve, botón derecho gira; se muestran las medidas por lado, como aproximadas.
