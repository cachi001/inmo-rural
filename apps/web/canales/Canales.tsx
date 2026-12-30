"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useState } from "react";

import { Icono } from "../cartera/Icono";
import p from "../cartera/panel.module.css";
import e from "./canales.module.css";
import { Confirmar } from "./Confirmar";
import { type Baja, type Canal, type Canales, faltanEn, lugarLibre, motivoDe, vencimiento } from "./datos";

export function PantallaDeCanales({
  agencia,
  datos,
  administra,
  ahora,
}: {
  agencia: { id: string; slug: string };
  datos: Canales;
  administra: boolean;
  ahora: string;
}) {
  const router = useRouter();
  const [abierta, setAbierta] = useState<Baja>();
  const [listo, setListo] = useState(0);
  const { canales, bajas, total_de_bajas: total } = datos;
  const base = `/panel/${agencia.slug}/canales`;
  const libre = lugarLibre(canales);
  const bloqueados = canales.filter((c) => !c.listo);
  return (
    <>
      <div className={p.head}>
        <div>
          <h1>Canales</h1>
          <p className={p.muted}>Dónde más se anuncian tus propiedades y qué avisos faltan bajar</p>
        </div>
      </div>
      {bloqueados.map((c) => (
        <Bloqueado key={c.id} canal={c} administra={administra} />
      ))}
      {canales.length === 0 ? (
        <div className={`${p.empty} ${e.vacio}`}>
          <h2>Todavía no hay canales cargados</h2>
          <p className={p.muted}>
            {administra
              ? "Agregá los sitios donde también anunciás, para que no quede ningún aviso de una propiedad vendida."
              : "Los carga el encargado: son los sitios donde también se anuncian las propiedades."}
          </p>
          {administra && (
            <Link className={p.btn} href={`${base}/1`}>
              Agregar canal
            </Link>
          )}
        </div>
      ) : (
        <div className={p.cols}>
          <section className={p.box}>
            <h2>
              <Icono nombre={total ? "alerta" : "tilde"} /> Bajas pendientes
            </h2>
            {total === 0 ? (
              <>
                <p>No hay avisos por bajar.</p>
                <p className={`${p.muted} ${p.small} ${e.nota}`}>
                  Cuando una propiedad se reserve, se cierre, se oculte o se retire, va a aparecer acá.
                </p>
              </>
            ) : (
              bajas.map((b) => (
                <Fila
                  key={`${b.oferta_id}-${b.canal_id}`}
                  baja={b}
                  ahora={ahora}
                  slug={agencia.slug}
                  asignar={administra ? base : undefined}
                  numero={canales.find((c) => c.id === b.canal_id)?.numero}
                  alConfirmar={() => setAbierta(b)}
                />
              ))
            )}
            {total > bajas.length && (
              <p className={`${p.muted} ${p.small} ${p.conAire}`}>
                Se ven las {bajas.length} que vencen antes, de {total}.
              </p>
            )}
          </section>
          <aside className={p.box}>
            <h2>
              <Icono nombre="canales" /> Canales
            </h2>
            {canales.map((c) => (
              <DatosDeCanal key={c.id} canal={c} editar={administra ? `${base}/${c.numero}` : undefined} />
            ))}
            {administra && libre && (
              <div className={p.conAire}>
                <Link className={`${p.btn} ${p.sec}`} href={`${base}/${libre}`}>
                  Agregar otro canal
                </Link>
              </div>
            )}
            <p className={`${p.muted} ${p.small} ${p.conAire}`}>
              {administra
                ? "Hasta dos canales. El sistema no publica ni borra avisos: solo lleva el control."
                : "Los canales los cambia el encargado."}
            </p>
          </aside>
        </div>
      )}
      {abierta && (
        <Confirmar
          agenciaId={agencia.id}
          baja={abierta}
          ahora={ahora}
          alCerrar={() => {
            setAbierta(undefined);
            router.refresh();
          }}
          alConfirmar={() => {
            setAbierta(undefined);
            setListo((vez) => vez + 1);
            router.refresh();
          }}
        />
      )}
      {listo > 0 && (
        <p key={listo} className={p.listo} role="status">
          Baja confirmada
        </p>
      )}
    </>
  );
}

function Bloqueado({ canal, administra }: { canal: Canal; administra: boolean }) {
  const faltan = faltanEn(canal);
  return (
    <div className={`${p.alerta} ${p.aviso}`}>
      <h2>
        <Icono nombre="alerta" /> «{canal.nombre}» está bloqueado
      </h2>
      <p>
        {faltan.map((f) => f.nombre).join(" y ")} {faltan.length > 1 ? "ya no pueden" : "ya no puede"} hacerse cargo.{" "}
        {administra ? "Hasta que asignes a otra persona" : "Hasta que el encargado asigne a otra persona"}, sus bajas no
        se pueden confirmar.
      </p>
    </div>
  );
}

function Fila({
  baja,
  ahora,
  slug,
  asignar,
  numero,
  alConfirmar,
}: {
  baja: Baja;
  ahora: string;
  slug: string;
  /** La dirección de los canales, si esta persona los puede cambiar. */
  asignar: string | undefined;
  numero: number | undefined;
  alConfirmar: () => void;
}) {
  const motivo = motivoDe(baja);
  const bloqueado = !baja.titular.activo || !baja.suplente.activo;
  const vencida = baja.estado === "vencida";
  return (
    <div className={e.fila}>
      <div>
        <div className={`${p.row} ${e.titulo}`}>
          <Link href={`/panel/${slug}/propiedad/${baja.referencia}`}>
            <b>{baja.titulo ?? baja.referencia.toUpperCase()}</b>
          </Link>
          <span className={`${p.st} ${p[motivo.tono]}`}>{motivo.texto}</span>
          {vencida && <span className={`${p.st} ${e.rojo}`}>Vencida</span>}
        </div>
        <p className={`${p.small} ${p.muted}`}>
          {baja.referencia.toUpperCase()} · {baja.canal}
        </p>
        <p className={`${e.vence} ${vencida || bloqueado ? e.mal : ""}`}>
          {vencimiento(baja, ahora)}
          {bloqueado && " · Canal bloqueado"}
        </p>
        <p className={`${p.small} ${p.muted}`}>
          Titular: {baja.titular.nombre} · Suplente: {baja.suplente.nombre}
        </p>
      </div>
      {baja.puede_confirmar ? (
        <button type="button" className={`${p.btn} ${e.confirmar}`} onClick={alConfirmar}>
          Confirmar baja
        </button>
      ) : bloqueado && asignar && numero ? (
        <Link className={`${p.btn} ${p.sec} ${e.confirmar}`} href={`${asignar}/${numero}`}>
          Asignar responsable
        </Link>
      ) : (
        <span className={`${p.small} ${p.muted}`}>La confirma su responsable</span>
      )}
    </div>
  );
}

function DatosDeCanal({ canal, editar }: { canal: Canal; editar: string | undefined }) {
  return (
    <div className={e.canal}>
      <header>
        <h3>{canal.nombre}</h3>
        <span className={`${p.st} ${canal.listo ? p.ok : e.rojo}`}>{canal.listo ? "Listo" : "Bloqueado"}</span>
      </header>
      <dl className={e.canal}>
        {(["titular", "suplente"] as const).map((cual) => (
          <div key={cual} className={e.par}>
            <dt>{cual === "titular" ? "Titular" : "Suplente"}</dt>
            <dd className={canal[cual].activo ? undefined : e.falta}>
              {canal[cual].activo ? canal[cual].nombre : "Falta asignar"}
            </dd>
          </div>
        ))}
        <div className={e.par}>
          <dt>Plazo</dt>
          <dd>{canal.plazo_horas === 1 ? "1 hora" : `${canal.plazo_horas} horas`}</dd>
        </div>
      </dl>
      {editar && (
        <div>
          <Link className={`${p.btn} ${p.sm} ${canal.listo ? p.sec : ""}`} href={editar}>
            {canal.listo ? "Editar" : "Asignar responsable"}
          </Link>
        </div>
      )}
    </div>
  );
}
