"use client";

import { useState } from "react";

import p from "../cartera/panel.module.css";
import { useApi } from "../comun/api";
import { textoDeFallo } from "../comun/resultado";
import { useEnvio } from "../comun/useEnvio";
import { Campo, Ventana } from "../disponibilidad/Ventana";
import e from "./canales.module.css";
import { type Baja, cuando, errorDeConstancia } from "./datos";

const RESULTADOS = { retirada: "Bajé el aviso", no_publicada: "No estaba publicada" } as const;

/** La baja de un aviso externo, con su constancia. Si otra persona se adelantó, muestra la suya. */
export function Confirmar({
  agenciaId,
  baja,
  ahora,
  alCerrar,
  alConfirmar,
}: {
  agenciaId: string;
  baja: Baja;
  ahora: string;
  alCerrar: () => void;
  alConfirmar: () => void;
}) {
  const api = useApi();
  const [resultado, setResultado] = useState<keyof typeof RESULTADOS>("retirada");
  const [constancia, setConstancia] = useState("");
  const [error, setError] = useState<string>();
  /** Lo que hay ahora, después de un 409: la de otra persona, o nada si volvió a ofrecerse. */
  const [cambio, setCambio] = useState<{ ahora: Baja | undefined }>();
  const { ocupado, fallo, mandar } = useEnvio(
    (body: { canal_id: string; desde: string; resultado: keyof typeof RESULTADOS; constancia: string }, { clave }) =>
      api((cliente, comunes) =>
        cliente.POST("/agencias/{agenciaId}/ofertas/{ofertaId}/bajas", {
          ...comunes,
          params: { path: { agenciaId, ofertaId: baja.oferta_id }, header: { "Idempotency-Key": clave } },
          body,
        }),
      ),
  );
  const nombre = baja.titulo ?? baja.referencia.toUpperCase();

  if (cambio) {
    const otra = cambio.ahora?.estado === "confirmada" ? cambio.ahora : undefined;
    return (
      <Ventana
        titulo={otra ? `Ya la confirmó ${otra.confirmada_por ?? "otra persona"}` : "Esta baja cambió recién"}
        texto={`${nombre} · ${baja.canal}${otra?.confirmada_en ? ` · ${cuando(otra.confirmada_en, ahora)}` : ""}`}
        boton="Entendido"
        soloCerrar
        ocupado={false}
        alConfirmar={alCerrar}
        alCerrar={alCerrar}
      >
        {otra && <p className={e.constancia}>{otra.constancia}</p>}
        <p className={`${p.small} ${p.muted} ${e.nota}`}>
          {otra
            ? "Quedó guardada su constancia. La tuya no se guardó."
            : "La propiedad volvió a ofrecerse o dejó de ofrecerse otra vez. Tu constancia no se guardó."}
        </p>
      </Ventana>
    );
  }

  const enviar = async () => {
    const texto = constancia.trim();
    const falta = errorDeConstancia(texto);
    setError(falta);
    if (falta) return;
    const r = await mandar({ canal_id: baja.canal_id, desde: baja.desde, resultado, constancia: texto });
    if (r?.bien) return alConfirmar();
    if (r?.fallo.estado !== 409) return;
    const lectura = await api((cliente, comunes) =>
      cliente.GET("/agencias/{agenciaId}/ofertas/{ofertaId}/bajas", {
        ...comunes,
        params: { path: { agenciaId, ofertaId: baja.oferta_id } },
      }),
    );
    if (lectura.bien) setCambio({ ahora: lectura.datos.items.find((b) => b.canal_id === baja.canal_id) });
  };

  return (
    <Ventana
      titulo="Confirmar baja"
      texto={`${nombre} (${baja.referencia.toUpperCase()}) · ${baja.canal}`}
      boton={fallo?.estado === 503 ? "Reintentar" : "Confirmar baja"}
      ocupado={ocupado}
      error={
        fallo &&
        textoDeFallo(fallo, {
          403: "Solo el titular o el suplente de este canal pueden confirmarla.",
          409: "Esta baja cambió recién. Cerrá y volvé a mirar la lista.",
          422: "El canal quedó bloqueado: falta un responsable. Lo asigna el encargado.",
        })
      }
      alConfirmar={() => void enviar()}
      alCerrar={alCerrar}
    >
      <div className={`${p.seg} ${e.opciones}`} role="radiogroup" aria-label="Qué pasó con el aviso">
        {(Object.keys(RESULTADOS) as (keyof typeof RESULTADOS)[]).map((r) => (
          <label key={r}>
            <input type="radio" name="resultado" checked={resultado === r} onChange={() => setResultado(r)} />
            {RESULTADOS[r]}
          </label>
        ))}
      </div>
      <Campo
        id="constancia"
        rotulo="Constancia"
        ayuda="Escribí qué viste, sin nombres ni teléfonos de clientes. Se guarda con tu nombre y la hora, y no se puede cambiar."
        error={error}
      >
        {(atributos) => (
          <textarea
            {...atributos}
            value={constancia}
            maxLength={500}
            placeholder="Cómo lo comprobaste"
            onChange={(ev) => {
              setConstancia(ev.target.value);
              setError(undefined);
            }}
          />
        )}
      </Campo>
    </Ventana>
  );
}
