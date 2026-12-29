import { clerkMiddleware } from "@clerk/nextjs/server";
import { type NextFetchEvent, type NextRequest, NextResponse } from "next/server";

import { clavePublicable, origenDeClerk } from "./comun/clerk";
import { politicaDeContenido } from "./comun/csp";
import { esPrivada } from "./comun/rutas";
import { ORIGEN_DEL_MAPA } from "./ubicacion/mapaBase";
import { fichaDe, PAGINA_SIN_SERVICIO, sinServicio } from "./publico/disponible";

function conPolitica(request: NextRequest, extras?: Parameters<typeof politicaDeContenido>[1]): NextResponse {
  const nonce = Buffer.from(crypto.randomUUID()).toString("base64");
  const politica = politicaDeContenido(nonce, extras);
  const cabeceras = new Headers(request.headers);
  // Next.js lee el nonce desde esta cabecera y lo aplica a sus scripts.
  cabeceras.set("Content-Security-Policy", politica);
  cabeceras.set("x-nonce", nonce);
  const respuesta = NextResponse.next({ request: { headers: cabeceras } });
  respuesta.headers.set("Content-Security-Policy", politica);
  return respuesta;
}

// Solo lee la sesión. El control de acceso está en cada página y, sobre todo, en la API.
const conSesion = clerkMiddleware(
  (_auth, request) => conPolitica(request, { clerk: origenDeClerk(clavePublicable()), mapa: ORIGEN_DEL_MAPA }),
  // Sin esto, quien no tiene sesión termina en la página alojada por Clerk.
  () => ({ publishableKey: clavePublicable(), signInUrl: "/ingresar" }),
);

export async function proxy(request: NextRequest, evento: NextFetchEvent) {
  const ruta = request.nextUrl.pathname;
  if (esPrivada(ruta)) return conSesion(request, evento);
  const ficha = fichaDe(ruta);
  const base = process.env.INMORURAL_API_URL ?? "http://api:8000";
  if (ficha && (await sinServicio(base, ficha.slug, ficha.referencia))) {
    const politica = politicaDeContenido(Buffer.from(crypto.randomUUID()).toString("base64"));
    return new NextResponse(PAGINA_SIN_SERVICIO, {
      status: 503,
      headers: {
        "Content-Type": "text/html; charset=utf-8",
        "Cache-Control": "no-store",
        "Content-Security-Policy": politica,
        "Retry-After": "30",
      },
    });
  }
  return conPolitica(request);
}

export const config = { matcher: ["/((?!_next/static|_next/image).*)"] };
