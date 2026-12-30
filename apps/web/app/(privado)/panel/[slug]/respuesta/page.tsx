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
  // Si se pidió una que ya no se ofrece, se avisa: pasar a otra haría copiar la propiedad equivocada.
  const inicial = pedida === undefined ? ofertas[0] : ofertas.find((o) => o.referencia === pedida);
  return (
    <>
      <div className={p.head}>
        <div>
          <h1>Responder consultas</h1>
          <p className={p.muted}>Texto listo para copiar o compartir</p>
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
      ) : ofertas.length > 0 ? (
        <div className={p.empty}>
          <h3>Esa propiedad ya no está disponible</h3>
          <p className={p.muted}>No está publicada o cambió su disponibilidad, así que no se puede responder.</p>
          <p className={p.conAire}>
            <a className={p.btn} href={`/panel/${slug}/respuesta`}>
              Elegir otra propiedad
            </a>
          </p>
        </div>
      ) : (
        <div className={p.empty}>
          <h3>No hay propiedades publicadas</h3>
          <p className={p.muted}>Cuando se apruebe una propiedad disponible, la vas a poder responder desde acá.</p>
        </div>
      )}
    </>
  );
}
