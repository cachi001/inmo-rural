import Link from "next/link";

import { type Campos, OPERACIONES, TIPOS, unidadDe } from "./ficha";
import { Icono } from "./Icono";
import { leerImporte, leerSuperficie, mostrarImporte, mostrarSuperficie, mostrarTotalPorHectarea } from "./lectura";
import { Paisaje } from "./Paisaje";
import ui from "./carga.module.css";

export function lecturaDe(c: Campos) {
  const casa = c.tipo === "casa";
  const unidad = casa ? "m2" : unidadDe(c.tipo);
  const area = leerSuperficie(casa ? c.cubierta : c.ofrecida, unidad);
  const superficie = area && mostrarSuperficie(area, unidad) + (unidad === "ha" ? " ha" : " m²");
  const importe = c.modo === "informado" ? leerImporte(c.importe) : null;
  const porHa = !casa && c.base === "ha";
  const valor = importe && c.moneda + " " + mostrarImporte(importe);
  const total = porHa
    ? area && importe && mostrarTotalPorHectarea(c.moneda, importe, area)
    : valor;
  return { area, superficie, valor, porHa, total };
}

export function VistaPrevia({ campos, propiedad, borrador, portada, paso, comprobacion }: {
  comprobacion?: { completa: boolean; permiso: boolean; fotos: number };
  portada?: string | undefined;
  paso?: "Ubicación" | "Fotos" | "Revisión";
  campos: Campos;
  propiedad: string | undefined;
  borrador: boolean;
}) {
  const { tipo, operacion, nombre, referencia, paraje, modo } = campos;
  const { superficie, valor, porHa, total } = lecturaDe(campos);
  const unitario = porHa && valor ? valor + " por ha" : null;
  const pendiente = [
    !nombre.trim() && "nombre",
    !paraje.trim() && "paraje",
    !superficie && "superficie",
    modo !== "consultar" && !valor && "precio",
  ].filter(Boolean);
  return (
    <aside className={ui.lateral} aria-label="Resumen de la propiedad">
      <section className={ui.tarjeta}>
        <header>
          <strong><Icono nombre="vista" /> Vista previa</strong>
          <span className={ui.estado}>{referencia.trim().toUpperCase() || "Sin código"}</span>
        </header>
        {portada ? <img className={ui.portada} src={portada}
          alt={"Portada de " + (nombre.trim() || referencia)} /> : <Paisaje />}
        <div className={ui.resumen}>
          <h2>{nombre.trim() || TIPOS[tipo] + " en " + operacion}</h2>
          <p><Icono nombre="lugar" /> {paraje.trim() || "Paraje por completar"}</p>
          <div className={ui.etiquetas}>
            <span>{TIPOS[tipo]}</span><span>{OPERACIONES[operacion]}</span>
            {superficie && <span>{superficie}{tipo === "casa" && " cubiertos"}</span>}
          </div>
          <div className={ui.precio}>
            <b>{modo === "consultar" ? "A consultar" : total ?? unitario ?? "Precio pendiente"}</b>
            {total && unitario && <p>{unitario}</p>}
          </div>
        </div>
      </section>
      {(paso !== "Revisión" || borrador) && <section className={ui.ayuda}>
        {comprobacion ? (
          <>
            <h3>Antes de enviar</h3>
            <a href="#resumen-datos">Datos obligatorios {comprobacion.completa ? <Icono nombre="tilde" /> : "· Revisar"}</a>
            <a href="#resumen-permiso">Permiso de difusión {comprobacion.permiso ? <Icono nombre="tilde" /> : "· Pendiente"}</a>
            <a href="#resumen-fotos">Fotos · Opcionales ({comprobacion.fotos}) <Icono nombre="seguir" /></a>
          </>
        ) : tipo === "local" || tipo === "departamento" ? (
          <>
            <h3>Solo borrador</h3>
            <p>El envío está disponible para campos, lotes y casas.</p>
          </>
        ) : propiedad ? (
          <>
            <h3>Antes de enviar</h3>
            {pendiente.length
              ? <p>Por completar · {pendiente.join(", ")}</p>
              : <p><Icono nombre="tilde" /> Datos comerciales completos</p>}
            <Link href={propiedad + "/revision"}>Revisar permiso de difusión <Icono nombre="seguir" /></Link>
            {paso === "Fotos" ? <p>Fotos · Opcionales</p>
              : <Link href={propiedad + "/fotos"}>Fotos · Opcionales <Icono nombre="seguir" /></Link>}
          </>
        ) : (
          <>
            <h3>Cómo continuar</h3>
            <p>Guardá el borrador para habilitar los demás pasos. Después podés completar los datos a tu ritmo.</p>
          </>
        )}
        {borrador && <footer><Icono nombre="candado" /> Borrador visible solo para tu equipo</footer>}
      </section>}
    </aside>
  );
}
