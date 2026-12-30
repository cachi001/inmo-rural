import { verFoto } from "../../../../../../fotos/servir";

/** La copia depurada de una foto de la inmobiliaria, para verla en el panel. */
export async function GET(_: Request, { params }: { params: Promise<{ slug: string; archivo: string }> }) {
  const { slug, archivo } = await params;
  return verFoto(slug, archivo);
}
