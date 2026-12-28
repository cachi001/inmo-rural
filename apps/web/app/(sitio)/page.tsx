import estilos from "../../comun/pantalla/pantalla.module.css";
import { consultarEstado } from "../../inicio/consultarEstado";
import { Estado } from "../../inicio/Estado";
import { Reintentar } from "../../inicio/Reintentar";

export default async function Inicio() {
  const estado = await consultarEstado(process.env.INMORURAL_API_URL ?? "http://api:8000");
  return (
    <>
      <Estado estado={estado} accion={<Reintentar />} />
      <p>
        ¿Tenés una inmobiliaria? <a className={estilos.enlace} href="/registrar">Registrala</a>
      </p>
    </>
  );
}
