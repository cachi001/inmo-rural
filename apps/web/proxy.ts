import { clerkMiddleware } from "@clerk/nextjs/server";
import { type NextFetchEvent, type NextRequest, NextResponse } from "next/server";

import { clavePublicable, origenDeClerk } from "./comun/clerk";
import { politicaDeContenido } from "./comun/csp";
import { esPrivada } from "./comun/rutas";

function conPolitica(request: NextRequest, clerk?: string): NextResponse {
  const nonce = Buffer.from(crypto.randomUUID()).toString("base64");
  const politica = politicaDeContenido(nonce, clerk);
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
  (_auth, request) => conPolitica(request, origenDeClerk(clavePublicable())),
  // Sin esto, quien no tiene sesión termina en la página alojada por Clerk.
  () => ({ publishableKey: clavePublicable(), signInUrl: "/ingresar" }),
);

export function proxy(request: NextRequest, evento: NextFetchEvent) {
  return esPrivada(request.nextUrl.pathname) ? conSesion(request, evento) : conPolitica(request);
}

export const config = { matcher: ["/((?!_next/static|_next/image).*)"] };
