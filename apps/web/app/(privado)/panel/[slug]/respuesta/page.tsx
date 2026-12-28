import { exigirAcceso } from "../../../../../cartera/acceso";
import { todasLasOfertas } from "../../../../../cartera/api";
import p from "../../../../../cartera/panel.module.css";
import { type Elegible, Responder } from "../../../../../respuesta/Responder";

type Props = { params: Promise<{ slug: string }>; searchParams: Promise<{ ref?: string | string[] }> };

/** «Responder consultas»: solo lo publicado y disponible se ofrece; la API lo vuelve a comprobar. */
export default async function PaginaDeRespuesta({ params, searchParams }: Props) {
  const { slug } = await params;
  const { ref } = await searchParams;
  const { acceso, api } = await exigirAcceso(slug);
  const ofertas: Elegible[] =
    acceso.perfil === "colaborador"
      ? []
      : (await todasLasOfertas(api))
          .filter((o) => o.visibilidad === "publicada" && o.disponibilidad === "disponible")
          .map((o) => ({
            id: o.id,
            referencia: o.referencia,
            titulo: o.resumen?.titulo ?? "Sin nombre",
            version_comercial: o.version_comercial,
          }));
  const pedida = typeof ref === "string" ? ref.toLowerCase() : undefined;
  const inicial = ofertas.find((o) => o.referencia === pedida) ?? ofertas[0];
  return (
    <>
      <div className={p.head}>
        <div>
          <h1>Responder consultas</h1>
          <p className={p.muted}>Texto listo para copiar</p>
        </div>
      </div>
      {acceso.perfil === "colaborador" ? (
        <div className={p.empty}>
          <h3>Tu perfil no prepara respuestas</h3>
          <p className={p.muted}>Pedíselo al encargado o a un vendedor de la inmobiliaria.</p>
        </div>
      ) : inicial ? (
        <Responder
          // Si cambia lo publicado, la pantalla empieza de nuevo con la versión vigente.
          key={ofertas.map((o) => `${o.id}:${o.version_comercial}`).join() + inicial.referencia}
          slug={slug}
          ofertas={ofertas}
          inicial={inicial.referencia}
        />
      ) : (
        <div className={p.empty}>
          <h3>No hay propiedades publicadas</h3>
          <p className={p.muted}>Cuando se apruebe una propiedad disponible, la vas a poder responder desde acá.</p>
        </div>
      )}
    </>
  );
}
