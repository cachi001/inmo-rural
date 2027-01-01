import { consultarRecepcion, subirFoto } from "../../../../../fotos/servir";

/** Sube una foto al borrador. La entrada admite hasta 11 MB solo en esta dirección. */
export async function POST(request: Request, { params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  return subirFoto(request, slug);
}

export async function GET(request: Request, { params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  return consultarRecepcion(request, slug);
}
