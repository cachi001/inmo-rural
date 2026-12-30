import { iniciales } from "./contacto";
import e from "./publico.module.css";
import { dibujarQr } from "./qr";

/** La marca de la inmobiliaria: su nombre con las iniciales, porque todavía no hay dónde cargar un logo. */
export function Inmobiliaria({ nombre, sobre = "Publicado por" }: { nombre: string; sobre?: string }) {
  return (
    <div className={e.inmobiliaria}>
      <span className={e.monograma} aria-hidden="true">
        {iniciales(nombre)}
      </span>
      <span>
        <span className={`muted ${e.chica}`}>{sobre}</span>
        <b>{nombre}</b>
      </span>
    </div>
  );
}

/** El QR de la ficha. Se dibuja en el servidor y no se guarda. */
export function Codigo({ url }: { url: string }) {
  const { lado, trazo } = dibujarQr(url);
  return (
    <svg className={e.qr} viewBox={`0 0 ${lado} ${lado}`} shapeRendering="crispEdges" role="img" aria-label="Código QR de esta propiedad">
      <rect width={lado} height={lado} fill="#fff" />
      <path d={trazo} fill="#000" />
    </svg>
  );
}
