import Link from "next/link";
import { type Campos, TIPOS } from "../cartera/ficha";
import { Icono } from "../cartera/Icono";
import { lecturaDe } from "../cartera/VistaPrevia";
import { FRACCION } from "./datos";
import s from "./final.module.css";

type Pendiente = {
  texto: string;
  paso: "Datos" | "Ubicación" | "Fotos";
  destino?: string;
  ayuda?: string;
};

/** Los códigos de la API nunca se convierten en rutas sin pasar por esta lista. */
export function porCorregir(codigos: readonly string[], encargado: boolean): Pendiente[] {
  const datos = (texto: string, campo: string): Pendiente => ({
    texto, paso: "Datos", destino: "/editar?corregir=" + campo,
  });
  return [...new Set(codigos)].map((codigo): Pendiente => {
    switch (codigo) {
      case "titulo": return datos("Nombre", "nombre");
      case "zona": return { ...datos("Paraje o zona", "paraje"), paso: "Ubicación" };
      case "cubierta_m2": return datos("Superficie cubierta", "cubierta");
      case "ofrecida_m2": return datos("Superficie ofrecida", "ofrecida");
      case "precio_pendiente": return datos("Precio", "precio");
      case "total_fuera_rango": return datos("Importe fuera de rango", "importe");
      case "base_no_admitida": return datos("Unidad de precio", "precio");
      case FRACCION: return {
        texto: "Falta confirmar la fracción", paso: "Ubicación",
        ...(encargado ? { destino: "/ubicacion?corregir=fraccion", ayuda: "Permiso de difusión pendiente. Se da después de confirmar la fracción." }
          : { ayuda: "La confirma el encargado en Ubicación." }),
      };
      case "permiso_precision": return {
        paso: "Ubicación", texto: "Ubicación exacta sin permiso vigente",
        ayuda: "El encargado debe revisar el permiso de precisión o preparar una ubicación aproximada.",
      };
      case "tipo_fuera_piloto": return {
        paso: "Datos", texto: "Este tipo solo admite borradores",
        ayuda: "El envío está habilitado para campos, lotes y casas. Consultá al encargado.",
      };
      case "no_disponible": return {
        paso: "Datos", texto: "Disponibilidad", ayuda: "El encargado debe revisar el estado de la propiedad.",
      };
      case "fotos": return { paso: "Fotos", texto: "Permisos de fotos", destino: "/fotos?corregir=fotos" };
      default: return {
        paso: "Datos", texto: "Datos por resolver", ayuda: "Revisá el detalle de la ficha con el encargado.",
      };
    }
  });
}

export function Pendientes({ base, items }: { base: string; items: Pendiente[] }) {
  return (
    <div className={s.faltan} id="pendientes">
      <h3>Para poder enviar</h3>
      {items.map(({ texto, destino, ayuda }, i) => (
        <div key={i}>
          <Icono nombre="alerta" />
          <span>{texto}{ayuda && <small>{ayuda}</small>}</span>
          {destino && <Link href={base + destino} aria-label={"Completar " + texto}>Completar <Icono nombre="seguir" /></Link>}
        </div>
      ))}
    </div>
  );
}

function Fila({ id, titulo, detalle, lista, ruta }: {
  id: string; titulo: string; detalle: string; lista: boolean; ruta?: string | undefined;
}) {
  return (
    <div className={s.fila} id={"resumen-" + id}>
      <span className={lista ? s.ok : s.espera} role="img" aria-label={lista ? "Listo" : "Por revisar"}>
        <Icono nombre={lista ? "tilde" : "reloj"} />
      </span>
      <div><h3>{titulo}</h3><p>{detalle}</p></div>
      {ruta && <Link href={ruta} aria-label={(id === "fotos" ? "Ver " : "Editar ") + titulo}>
        {id === "fotos" ? "Ver fotos" : "Editar"}
      </Link>}
    </div>
  );
}

export function ResumenFinal({ campos, base, editar, pendientes, fotos, zona, permiso, autorizada }: {
  campos: Campos; base: string; editar: boolean; pendientes: string[]; fotos: number;
  zona: boolean | undefined; permiso: string; autorizada: boolean;
}) {
  const { superficie, porHa, valor } = lecturaDe(campos);
  const precio = campos.modo === "consultar" ? "A consultar" : valor ? valor + (porHa ? " por\u00a0ha" : "") : "Precio pendiente";
  const lugar = campos.paraje || "Sin paraje";
  const mapa = zona === undefined ? "Ubicación exacta" : zona ? "Zona aproximada" : "Sin mapa";
  return (
    <section className={s.resumen} aria-label="Comprobaciones de la ficha">
      <Fila id="datos" titulo="Datos de la propiedad" lista={!pendientes.includes("Datos")}
        detalle={[TIPOS[campos.tipo] + " en " + campos.operacion, superficie, precio].filter(Boolean).join(" · ")}
        ruta={editar ? base + "/editar?corregir=datos" : undefined} />
      <Fila id="ubicacion" titulo="Ubicación" lista={!pendientes.includes("Ubicación")}
        detalle={campos.paraje ? lugar + " · " + mapa : lugar}
        ruta={editar ? base + (campos.paraje ? "/ubicacion?corregir=ubicacion" : "/editar?corregir=paraje") : undefined} />
      <Fila id="fotos" titulo="Fotos" lista={!pendientes.includes("Fotos")}
        detalle={fotos ? fotos + " en la ficha · Portada elegida" : "Sin fotos · Opcional"}
        ruta={editar ? base + "/fotos?corregir=fotos" : undefined} />
      <Fila id="permiso" titulo="Permiso de difusión" lista={autorizada} detalle={permiso} />
    </section>
  );
}
