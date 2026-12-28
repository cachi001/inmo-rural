"use client";

import { type FormEvent, useState } from "react";

import { Entrega } from "../acceso/Entrega";
import type { Acceso } from "../acceso/olvidar";
import { useAcceso } from "../acceso/useAcceso";
import { CAMPOS_DE_PERSONA, CamposDePersona } from "../alta/CamposDeAlta";
import { armarMiembro } from "../alta/datos";
import { useApi } from "../comun/api";
import { clases } from "../comun/clases";
import { contiene } from "../comun/parecido";
import { MenuDeAcciones } from "../comun/pantalla/Acciones";
import { Buscador } from "../comun/pantalla/Buscador";
import { Lista } from "../comun/pantalla/Campos";
import estilos from "../comun/pantalla/pantalla.module.css";
import { Aviso, Cabecera, Estado, type Tono } from "../comun/pantalla/Piezas";
import { useFocoEnError } from "../comun/pantalla/useFoco";
import { Ventana } from "../comun/pantalla/Ventana";
import { textoDeFallo } from "../comun/resultado";
import { useEnvio } from "../comun/useEnvio";
import { controlar, type Errores, erroresDeCampos, leerFormulario } from "../comun/validar";
import { encargadosActivos, type Miembro, PERFIL, type Perfil } from "./perfiles";

type Agencia = { id: string; nombre: string; slug: string };

export function estadoDeMiembro({ estado, clave_temporal }: Miembro): [Tono, string] {
  if (estado === "suspendida") return ["apagado", "Suspendido"];
  if (estado === "revocada") return ["mal", "Quitado"];
  if (estado === "pendiente" || clave_temporal) return ["atencion", "Acceso pendiente"];
  return ["bien", "Activo"];
}

const PERFILES = ["vendedor", "colaborador", "encargado"] as const satisfies readonly Perfil[];

export function Equipo({
  agencia,
  miembros,
  administra,
}: {
  agencia: Agencia;
  miembros: readonly Miembro[];
  /** Solo para no ofrecer lo que la API va a rechazar. */
  administra: boolean;
}) {
  const [acceso, setAcceso] = useAcceso();
  const [sumada, setSumada] = useState<{ miembro: Miembro; correo: string }>();
  const [agregando, setAgregando] = useState(false);
  const listado = `/panel/${agencia.slug}/usuarios`;

  return (
    <>
      <Cabecera titulo="Usuarios" bajada={`Inmobiliaria ${agencia.nombre}`}>
        {administra && (
          <button
            type="button"
            className={clases(estilos.boton, estilos.ancho)}
            onClick={() => setAgregando(true)}
          >
            + Agregar persona
          </button>
        )}
      </Cabecera>
      <Directorio miembros={miembros} listado={listado} administra={administra} />
      {sumada && acceso ? (
        <Creada {...sumada} acceso={acceso} listado={listado} />
      ) : (
        agregando && (
          <Sumar
            agenciaId={agencia.id}
            alCerrar={() => setAgregando(false)}
            alSumar={(miembro, correo, nuevo) => {
              setSumada({ miembro, correo });
              setAcceso(nuevo);
            }}
          />
        )
      )}
    </>
  );
}

/** Lo que se le pasa a quien se acaba de sumar. Cerrarla carga el listado de nuevo. */
function Creada({
  miembro,
  correo,
  acceso,
  listado,
}: {
  miembro: Miembro;
  correo: string;
  acceso: Acceso;
  listado: string;
}) {
  const conCuenta = acceso.tipo === "cuenta_existente";
  return (
    <Ventana
      titulo={conCuenta ? `${miembro.nombre} ya está en tu equipo` : "Usuario creado"}
      alCerrar={() => window.location.assign(listado)}
    >
      <p className={estilos.tenue}>
        {conCuenta
          ? "No hace falta pasarle una contraseña."
          : PERFIL[miembro.perfil]}
      </p>
      <Entrega
        persona={miembro.nombre}
        correo={correo}
        acceso={acceso}
        listo={listado}
        {...(conCuenta && { perfil: PERFIL[miembro.perfil], salida: "Volver a Usuarios" })}
      />
    </Ventana>
  );
}

const ALCANCE: Record<Perfil, string> = {
  vendedor: "Vendedor: carga, envía a revisión, responde y reserva.",
  colaborador: "Colaborador: ve propiedades y carga borradores y fotos.",
  encargado: "Encargado: todo, incluidos los usuarios.",
};

const ESTADOS = ["Activo", "Acceso pendiente", "Suspendido"] as const;

/** La tabla con su buscador y sus filtros. */
function Directorio({
  miembros,
  listado,
  administra,
}: {
  miembros: readonly Miembro[];
  listado: string;
  administra: boolean;
}) {
  const [busqueda, setBusqueda] = useState("");
  const [perfil, setPerfil] = useState("");
  const [estado, setEstado] = useState("");
  const visibles = miembros.filter(
    (m) =>
      (!perfil || m.perfil === perfil) &&
      (!estado || estadoDeMiembro(m)[1] === estado) &&
      contiene(busqueda, m.nombre),
  );
  return (
    <div>
      <Buscador texto="Buscar por nombre" valor={busqueda} alEscribir={setBusqueda}>
        <Lista etiqueta="Perfil" value={perfil} onChange={(e) => setPerfil(e.target.value)}>
          <option value="">Todos los perfiles</option>
          {PERFILES.map((p) => (
            <option key={p} value={p}>
              {PERFIL[p]}
            </option>
          ))}
        </Lista>
        <Lista etiqueta="Estado" value={estado} onChange={(e) => setEstado(e.target.value)}>
          <option value="">Todos los estados</option>
          {ESTADOS.map((e) => (
            <option key={e}>{e}</option>
          ))}
        </Lista>
      </Buscador>
      <Tabla
        miembros={visibles}
        encargados={encargadosActivos(miembros)}
        listado={listado}
        administra={administra}
      />
    </div>
  );
}

function Tabla({
  miembros,
  encargados,
  listado,
  administra,
}: {
  miembros: readonly Miembro[];
  /** Los de todo el equipo, no solo los que se ven. */
  encargados: number;
  listado: string;
  administra: boolean;
}) {
  return (
    <table className={clases(estilos.tabla, estilos.gente)}>
      <thead>
        <tr>
          <th>Persona</th>
          <th>Perfil</th>
          <th>Estado</th>
          {administra && <th aria-label="Acciones" />}
        </tr>
      </thead>
      <tbody>
        {miembros
          // Quien se quitó puede volver solo si se lo suma de nuevo.
          .filter((m) => m.estado !== "revocada")
          .map((miembro) => {
            const [tono, estado] = estadoDeMiembro(miembro);
            const detalle = `${listado}/${miembro.id}`;
            const unico =
              miembro.perfil === "encargado" && miembro.estado === "activa" && encargados === 1;
            return (
              <tr key={miembro.id}>
                <td>
                  <b>{miembro.nombre}</b>
                </td>
                <td>{PERFIL[miembro.perfil]}</td>
                <td>
                  <Estado tono={tono}>{estado}</Estado>
                </td>
                {administra && (
                  <td>
                    {unico ? (
                      <span className={estilos.tenue}>Único encargado</span>
                    ) : (
                      <MenuDeAcciones de={miembro.nombre}>
                        <a className={clases(estilos.boton, estilos.secundario)} href={detalle}>
                          Ver detalle
                        </a>
                        <Accion miembro={miembro} detalle={detalle} />
                      </MenuDeAcciones>
                    )}
                  </td>
                )}
              </tr>
            );
          })}
      </tbody>
    </table>
  );
}

function Accion({ miembro, detalle }: { miembro: Miembro; detalle: string }) {
  if (miembro.estado === "suspendida") {
    return (
      <a className={clases(estilos.boton, estilos.suave)} href={`${detalle}?accion=activar`}>
        Reactivar
      </a>
    );
  }
  const quitar = miembro.estado === "pendiente" || miembro.clave_temporal;
  return (
    <a
      className={clases(estilos.boton, estilos.peligro)}
      href={`${detalle}?accion=${quitar ? "revocar" : "suspender"}`}
    >
      {quitar ? "Quitar" : "Suspender"}
    </a>
  );
}

function Sumar({
  agenciaId,
  alSumar,
  alCerrar,
}: {
  agenciaId: string;
  alCerrar: () => void;
  alSumar: (miembro: Miembro, correo: string, acceso: Acceso) => void;
}) {
  const api = useApi();
  const [errores, setErrores] = useState<Errores>({});
  const [enviado, setEnviado] = useState<ReturnType<typeof armarMiembro>>();
  const formulario = useFocoEnError(errores);
  const [perfilElegido, setPerfilElegido] = useState<Perfil>("vendedor");
  const { ocupado, fallo, mandar } = useEnvio(
    (cuerpo: ReturnType<typeof armarMiembro>, { clave }) =>
      api((cliente, comunes) =>
        cliente.POST("/agencias/{agenciaId}/miembros", {
          ...comunes,
          params: { path: { agenciaId }, header: { "Idempotency-Key": clave } },
          body: cuerpo,
        }),
      ),
  );
  // No se sabe si quedó hecho: se repite tal cual, con la misma clave.
  const incierto = fallo?.estado === 503 ? enviado : undefined;

  const enviar = async (evento: FormEvent<HTMLFormElement>) => {
    evento.preventDefault();
    let cuerpo = incierto;
    if (!cuerpo) {
      const formularioActual = new FormData(evento.currentTarget);
      const datos = leerFormulario(formularioActual);
      const propios = controlar(datos, CAMPOS_DE_PERSONA);
      setErrores(propios);
      if (Object.keys(propios).length > 0) return;
      const perfil = PERFILES.find((p) => p === datos.perfil) ?? "vendedor";
      cuerpo = armarMiembro(datos, perfil);
      setEnviado(cuerpo);
    }
    const resultado = await mandar(cuerpo);
    if (!resultado) return;
    if (resultado.bien) {
      return alSumar(resultado.datos.miembro, cuerpo.correo, resultado.datos.acceso);
    }
    const { estado, campos } = resultado.fallo;
    if (estado === 422) {
      setErrores({
        "encargado.correo":
          "Ese correo tiene una cuenta sin verificar. Pedile a la persona que ingrese y lo verifique, o usá otro.",
      });
    } else if (estado === 409) {
      setErrores({ "encargado.correo": "Esa persona ya está en tu equipo." });
    } else {
      // El contrato los nombra sin «encargado»; el formulario es el mismo del alta.
      setErrores(
        erroresDeCampos(
          campos.map((c) => `encargado.${c}`),
          CAMPOS_DE_PERSONA,
        ),
      );
    }
  };

  const conErrores = Object.keys(errores).length > 0;
  // Mientras la API responde no se cierra: se perdería la contraseña.
  const cerrar = () => {
    if (!ocupado) alCerrar();
  };
  return (
    <Ventana titulo="Agregar una persona" alCerrar={cerrar}>
      <form ref={formulario} method="post" noValidate onSubmit={(evento) => void enviar(evento)}>
        <fieldset className={estilos.grupo} disabled={ocupado || incierto !== undefined}>
          <CamposDePersona errores={errores} />
          <Lista
            etiqueta="Perfil"
            name="perfil"
            ayuda={ALCANCE[perfilElegido]}
            value={perfilElegido}
            onChange={(e) =>
              setPerfilElegido(PERFILES.find((p) => p === e.target.value) ?? "vendedor")
            }
          >
            {PERFILES.map((perfil) => (
              <option key={perfil} value={perfil}>
                {PERFIL[perfil]}
              </option>
            ))}
          </Lista>
        </fieldset>
        {fallo && !conErrores && (
          <div className={estilos.acciones}>
            <Aviso tipo="mal">
              {textoDeFallo(fallo, {
                503: "No pudimos completar el alta. Esperá un momento y reintentá.",
              })}
            </Aviso>
          </div>
        )}
        <div className={estilos.fin}>
          <button
            type="button"
            className={clases(estilos.boton, estilos.secundario)}
            disabled={ocupado}
            onClick={cerrar}
          >
            Cancelar
          </button>
          <button className={estilos.boton} disabled={ocupado}>
            {ocupado ? "Un momento…" : incierto ? "Reintentar" : "Crear usuario"}
          </button>
        </div>
      </form>
    </Ventana>
  );
}
