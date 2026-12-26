import { type NextRequest, NextResponse } from "next/server";

import { politicaDeContenido } from "./comun/csp";

export function proxy(request: NextRequest): NextResponse {
  const nonce = Buffer.from(crypto.randomUUID()).toString("base64");
  const politica = politicaDeContenido(nonce);
  const cabeceras = new Headers(request.headers);
  // Next.js lee el nonce desde esta cabecera y lo aplica a sus scripts.
  cabeceras.set("Content-Security-Policy", politica);
  const respuesta = NextResponse.next({ request: { headers: cabeceras } });
  respuesta.headers.set("Content-Security-Policy", politica);
  return respuesta;
}

export const config = { matcher: ["/((?!_next/static|_next/image).*)"] };
