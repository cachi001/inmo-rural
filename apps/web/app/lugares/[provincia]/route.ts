import { localidades } from "../../../alta/lugares";

/** Datos públicos de Georef, de a una provincia. */
export async function GET(_: Request, { params }: { params: Promise<{ provincia: string }> }) {
  const { provincia } = await params;
  const lista = /^\d{2}$/.test(provincia) ? localidades(provincia) : [];
  if (lista.length === 0) return new Response(null, { status: 404 });
  return Response.json(lista, { headers: { "Cache-Control": "public, max-age=86400" } });
}
