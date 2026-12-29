import estilos from "../../ingreso/ingreso.module.css";
import { Tarjeta } from "../../ingreso/Tarjeta";

export default function NoEncontrada() {
  return (
    <Tarjeta titulo="No encontramos esta página" bajada="Puede que ya no exista o que no sea tuya.">
      <div className={estilos.acciones}>
        <a className={estilos.boton} href="/panel">
          Ir a tu panel
        </a>
      </div>
    </Tarjeta>
  );
}
