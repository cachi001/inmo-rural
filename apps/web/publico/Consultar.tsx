"use client";

import { Icono } from "../catalogo/Icono";
import { useRef, useState } from "react";

import { type Ficha, leerFicha } from "./api";
import { consultaDe, mensajeDe, mismaOferta } from "./contacto";
import e from "./publico.module.css";

export function Consultar({ ficha }: { ficha: Ficha }) {
  const dialogo = useRef<HTMLDialogElement>(null);
  const intento = useRef(0);
  const [ocupado, ocupar] = useState(false);
  const [aviso, avisar] = useState("");
  const [contacto, mostrar] = useState("");
  const canal = consultaDe(ficha)?.texto;

  async function confirmar() {
    const id = ++intento.current;
    ocupar(true);
    avisar("");
    try {
      const slug = new URL(ficha.url).pathname.split("/")[1];
      if (!slug) throw new Error("Falta la inmobiliaria");
      const lectura = await leerFicha(window.location.origin, slug, ficha.referencia);
      // Al cerrar el diálogo se descarta también una lectura pendiente.
      if (id !== intento.current || !dialogo.current?.open) return;
      if (lectura.tipo !== "ficha") {
        avisar(lectura.tipo === "antecedente" ? lectura.antecedente.mensaje : "La propiedad ya no está publicada.");
        return;
      }
      if (!mismaOferta(ficha, lectura.ficha)) {
        avisar("La publicación cambió. Actualizá la ficha para ver los datos vigentes.");
        return;
      }
      const consulta = consultaDe(lectura.ficha);
      if (consulta) {
        window.location.assign(consulta.enlace);
        dialogo.current.close();
      } else {
        mostrar(lectura.ficha.contacto);
      }
    } catch {
      if (id === intento.current) avisar("No pudimos verificar la disponibilidad. Volvé a intentarlo.");
    } finally {
      if (id === intento.current) ocupar(false);
    }
  }

  function abrir() {
    avisar("");
    mostrar("");
    dialogo.current?.showModal();
    if (!canal) void confirmar();
  }

  function cancelar() {
    intento.current++;
    ocupar(false);
    mostrar("");
  }

  return (
    <div className={e.consultar}>
      <button id="consultar-propiedad" className="btn primary block" type="button" aria-haspopup="dialog" onClick={abrir}>
        <Icono de="chat" />{canal ?? "Ver contacto"}
      </button>
      <p className={`muted ${e.chica}`}>
        {canal ? "El mensaje incluye la referencia y el enlace." : "Consultá los datos de la inmobiliaria."}
      </p>
      <dialog ref={dialogo} className={e.dialogo} aria-labelledby="consulta" onCancel={cancelar} onClose={cancelar}>
        <div className={e.encabezado}>
          <h2 id="consulta">{canal ? "Revisá tu consulta" : "Contacto de la agencia"}</h2>
          <button className="btn" type="button" aria-label="Cerrar" onClick={() => { cancelar(); dialogo.current?.close(); }}><span aria-hidden="true">×</span></button>
        </div>
        <p>{ficha.referencia.toUpperCase()} · {ficha.agencia}</p>
        {aviso ? <p role="alert">{aviso}</p> : (
          <p role="status">{ocupado ? "Verificando disponibilidad…" : canal ? mensajeDe(ficha) : contacto}</p>
        )}
        {aviso && <button type="button" className="btn block" onClick={() => window.location.reload()}>Actualizar ficha</button>}
        {!contacto && (
          <button className="btn primary block" type="button" onClick={confirmar} disabled={ocupado}>
            {aviso ? "Reintentar" : canal ?? "Ver contacto"}
          </button>
        )}
      </dialog>
    </div>
  );
}
