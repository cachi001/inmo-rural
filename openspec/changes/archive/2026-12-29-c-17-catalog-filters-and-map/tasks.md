# Tasks

## 1. Antes de programar

- [x] 1.1 Aprobar propuesta y [maquetas](mockups/README.md)
- [x] 1.2 Avisar a `m7` (C-13) la regla de elegibilidad y a `m2` (C-16) el cambio en `csp.ts` y `proxy.ts`; verificar que no haya objeciones

## 2. Base

- [x] 2.1 Crear `catalogo_publico` con una migración; verificar subida, bajada, permisos y que no salga ninguna columna privada
- [x] 2.2 Probar elegibilidad y aislamiento con dos agencias, una suspendida y una oferta en cada estado
- [x] 2.3 Probar superficie, presupuesto y zona: «más de 50 ha», monedas distintas, 150,015, dos topes, casas y total fuera de rango
- [x] 2.4 Probar la ventana con un punto privado adentro y la zona pública afuera

## 3. API

- [x] 3.1 Publicar E04_01 con sus validaciones; verificar cada 400, el 404, `no-store` y las pruebas de contrato
- [x] 3.2 Sumar el cursor; verificar 101 ofertas sin huecos ni repetidas y el 400 con otros filtros
- [x] 3.3 Comprobar que el exceso de visitas recibe 429 y el panel sigue leyendo

## 4. Web

- [x] 4.1 Leer y validar los filtros de la dirección; verificar conversiones, errores por campo y valores conservados
- [x] 4.2 Crear la lista con sus estados; verificar resultados, sin resultados, sin propiedades, página siguiente y `noindex`
- [x] 4.3 Crear el mapa; verificar mismas ofertas que la lista, aviso de las que no tienen zona, teclado y mapa caído
- [x] 4.4 Habilitar el mapa en la política del catálogo y el 503 sin servicio; verificar que las demás páginas públicas no cambien

## 5. Integración

- [x] 5.1 Recorrer catálogo, filtros, mapa y ficha con la API y PostGIS reales; verificar que no salgan puntos privados en la página ni en los registros
- [x] 5.2 Comparar cada pantalla con su maqueta en teléfono y escritorio y registrar el resultado
- [x] 5.3 Correr `controles.sh` e `integral.sh`
- [x] 5.4 Completar el traspaso `knowledge-base/entrega/C-17.md` con tiempo y tokens, y avisar a C-11b y C-18b
