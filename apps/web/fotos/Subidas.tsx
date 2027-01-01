import { useRef, useState, useSyncExternalStore } from "react";
import { Icono } from "../cartera/Icono";
import { type Archivo, LIMITE_DE_BYTES, TIPOS_ADMITIDOS } from "./datos";
import { enviarIntento } from "./recepcion";
import f from "./fotos.module.css";

type Intento = { archivo: File; clave: string; estado: "espera" | "enviando" | "comprobando" | "incierta" | "error"; error?: string; reemplazar?: boolean };
export function problemaDeArchivo(archivo: Pick<File, "type" | "size">) {
  if (!TIPOS_ADMITIDOS.split(",").includes(archivo.type)) return "Formato no admitido. Elegí JPG o PNG.";
  if (!archivo.size) return "El archivo está vacío. Elegí otra foto.";
  if (archivo.size > LIMITE_DE_BYTES) return "Supera los 10 MB. Elegí una versión más liviana.";
}

const sinCambios = () => () => undefined;

export function Subidas({ slug, revision, ocupado, alOcupar, alRecibir, actualizar }: {
  slug: string;
  revision: string;
  ocupado: boolean;
  alOcupar: (valor: boolean) => void;
  alRecibir: (foto: Archivo, nombre: string, recuperada: boolean) => void;
  actualizar: () => void;
}) {
  // El HTML inicial aún no tiene el manejador que consume y conserva el archivo.
  const preparado = useSyncExternalStore(sinCambios, () => true, () => false);
  const [cola, setCola] = useState<Intento[]>([]);
  const enviando = useRef(false);
  const [arrastrando, setArrastrando] = useState(false);

  const subir = async (intentos: Intento[]) => {
    if (!intentos.length || ocupado || enviando.current) return;
    enviando.current = true;
    alOcupar(true);
    let recibidas = 0;
    try {
      for (const intento of intentos) {
        const actualizarFila = (cambio: Partial<Intento>) => setCola((antes) =>
          antes.map((i) => i.clave === intento.clave ? { ...i, ...cambio } : i),
        );
        const problema = problemaDeArchivo(intento.archivo);
        if (problema) {
          actualizarFila({ estado: "error", error: problema, reemplazar: true });
          continue;
        }
        const resultado = await enviarIntento(
          slug, revision, intento, intento.estado === "incierta" || intento.estado === "error",
          (estado) => actualizarFila({ estado }),
        );
        if ("foto" in resultado) {
          alRecibir(resultado.foto, intento.archivo.name, resultado.recuperada);
          setCola((antes) => antes.filter((i) => i.clave !== intento.clave));
          recibidas++;
        } else if ("incierta" in resultado) actualizarFila({ estado: "incierta" });
        else actualizarFila({ estado: "error", ...resultado });
      }
    } finally {
      enviando.current = false;
      alOcupar(false);
      if (recibidas) actualizar();
    }
  };

  const elegir = (lista: FileList | null, reemplazo?: string) => {
    if (!preparado || !lista?.length || ocupado || enviando.current) return;
    const intentos: Intento[] = Array.from(lista, (archivo) => ({ archivo, clave: crypto.randomUUID(), estado: "espera" }));
    setCola((antes) => [...antes.filter((i) => i.clave !== reemplazo), ...intentos]);
    void subir(intentos);
  };

  return (
    <>
      <label className={f.drop} data-arrastrando={arrastrando}
        onDragOver={(e) => { e.preventDefault(); if (!ocupado) setArrastrando(true); }}
        onDragLeave={() => setArrastrando(false)}
        onDrop={(e) => { e.preventDefault(); setArrastrando(false); elegir(e.dataTransfer.files); }}>
        <Icono nombre="foto" />
        <span>Elegí fotos<span className={f.arrastrar}> o arrastralas acá</span><small>JPG o PNG · Hasta 10 MB por foto</small></span>
        <input id="elegir-archivos" type="file" multiple accept={TIPOS_ADMITIDOS} disabled={!preparado || ocupado}
          onChange={(e) => { elegir(e.target.files); e.target.value = ""; }} />
      </label>
      <div aria-live="polite" className={f.cola}>
        {cola.map((i) => i.estado === "comprobando" || i.estado === "incierta" ? (
          <div className={f.recepcion} key={i.clave} data-espera="">
            <strong>{i.archivo.name} · {i.estado === "comprobando" ? "Comprobando recepción" : "Recepción sin confirmar"}</strong>
            {i.estado === "comprobando" ? (
              <p>Se interrumpió la conexión. Estamos verificando si la foto llegó.</p>
            ) : (
              <>
                <p>Usá Reintentar. Primero vamos a comprobar si la foto llegó para evitar duplicados.</p>
                <div className={f.botones}>
                  <button type="button" disabled={ocupado} onClick={() => void subir([i])}>Reintentar</button>
                  <button type="button" disabled={ocupado}
                    onClick={() => setCola((antes) => antes.filter((a) => a.clave !== i.clave))}>Descartar</button>
                </div>
              </>
            )}
          </div>
        ) : (
          <div className={f.intento} key={i.clave}>
            <strong>{i.archivo.name}</strong>
            {i.estado === "error" ? (
              <>
                <p role="alert">Error de carga · {i.error}</p>
                <div className={f.botones}>
                  {i.reemplazar ? (
                    <label>Reintentar con otra foto
                      <input type="file" accept={TIPOS_ADMITIDOS} disabled={ocupado}
                        onChange={(e) => { elegir(e.target.files, i.clave); e.target.value = ""; }} />
                    </label>
                  ) : (
                    <button type="button" disabled={ocupado} onClick={() => void subir([i])}>Reintentar</button>
                  )}
                  <button type="button" disabled={ocupado}
                    onClick={() => setCola((antes) => antes.filter((a) => a.clave !== i.clave))}>Descartar</button>
                </div>
              </>
            ) : i.estado === "espera" ? <span>En espera</span> : <span>Subiendo… <progress aria-label={"Subiendo " + i.archivo.name} /></span>}
          </div>
        ))}
      </div>
    </>
  );
}
