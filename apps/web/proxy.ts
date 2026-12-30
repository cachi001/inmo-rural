import { clerkMiddleware } from "@clerk/nextjs/server";
import { type NextFetchEvent, type NextRequest, NextResponse } from "next/server";

import { clavePublicable, origenDeClerk } from "./comun/clerk";
import { catalogoDe, CATALOGO_SIN_SERVICIO, catalogoSinServicio, RUTA_GENERAL } from "./catalogo/disponible";
import { politicaDeContenido } from "./comun/csp";
import { esPrivada } from "./comun/rutas";
import { ORIGEN_DEL_MAPA } from "./ubicacion/mapaBase";
import { fichaDe, paginaSinServicio, sinServicio } from "./publico/disponible";
import { ORIGENES_DEL_RECORRIDO } from "./recorrido/fuentes";

// En el panel se marca sobre calles o satélite, y se pasa de una pantalla a otra sin recargar.
const MAPA_DEL_PANEL = [ORIGEN_DEL_MAPA, ...ORIGENES_DEL_RECORRIDO].join(" ");

function conPolitica(request: NextRequest, extras?: Parameters<typeof politicaDeContenido>[1]): NextResponse {
  const nonce = Buffer.from(crypto.randomUUID()).toString("base64");
  const politica = politicaDeContenido(nonce, extras);
  const cabeceras = new Headers(request.headers);
  // Next.js lee el nonce desde esta cabecera y lo aplica a sus scripts.
  cabeceras.set("Content-Security-Policy", politica);
  cabeceras.set("x-nonce", nonce);
  // El menú marca la página en la que se está. Se pisa lo que mande el visitante.
  cabeceras.set("x-ruta", `${request.nextUrl.pathname}${request.nextUrl.search}`);
  const respuesta = NextResponse.next({ request: { headers: cabeceras } });
  respuesta.headers.set("Content-Security-Policy", politica);
  return respuesta;
}

// Solo lee la sesión. El control de acceso está en cada página y, sobre todo, en la API.
const conSesion = clerkMiddleware(
  (_auth, request) => conPolitica(request, { clerk: origenDeClerk(clavePublicable()), mapa: MAPA_DEL_PANEL }),
  // Sin esto, quien no tiene sesión termina en la página alojada por Clerk.
  () => ({ publishableKey: clavePublicable(), signInUrl: "/ingresar" }),
);

/** 503 con un aviso propio: una página de Next.js no puede responderlo. */
function sinServicioPara(titulo?: string, aviso?: string): NextResponse {
  const nonce = Buffer.from(crypto.randomUUID()).toString("base64");
  const politica = politicaDeContenido(nonce).replace("style-src 'self'", `style-src 'nonce-${nonce}'`);
  return new NextResponse(paginaSinServicio(nonce, titulo, aviso), {
    status: 503,
    headers: {
      "Content-Type": "text/html; charset=utf-8",
      "Cache-Control": "no-store",
      "Content-Security-Policy": politica,
      "Retry-After": "30",
      "X-Robots-Tag": "noindex",
    },
  });
}

export async function proxy(request: NextRequest, evento: NextFetchEvent) {
  const ruta = request.nextUrl.pathname;
  if (esPrivada(ruta)) return conSesion(request, evento);
  const ficha = fichaDe(ruta);
  const catalogo = catalogoDe(ruta);
  const general = ruta === RUTA_GENERAL;
  const base = process.env.INMORURAL_API_URL ?? "http://api:8000";
  if ((catalogo || general) && (await catalogoSinServicio(base, catalogo))) {
    return sinServicioPara("Propiedades no disponibles", CATALOGO_SIN_SERVICIO);
  }
  if (ficha && (await sinServicio(base, ficha.slug, ficha.referencia))) return sinServicioPara();
  if (!ficha && !catalogo && !general) return conPolitica(request);
  // El mapa está en el catálogo y en la ficha: la página del QR no lo usa. La imagen y el relieve
  // de otros proveedores se habilitan solo en el recorrido 3D.
  const [, , , pagina] = ruta.split("/");
  const mapa = pagina === "recorrido" ? ORIGENES_DEL_RECORRIDO.join(" ") : pagina === undefined ? ORIGEN_DEL_MAPA : undefined;
  const respuesta = conPolitica(request, mapa ? { mapa } : {});
  respuesta.headers.set("X-Robots-Tag", "noindex");
  return respuesta;
}

export const config = { matcher: ["/((?!_next/static|_next/image).*)"] };
