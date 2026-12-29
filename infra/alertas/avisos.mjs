// Recibe los avisos de Alertmanager y anota una línea por cada uno. Para verlos:
//   docker compose -f infra/compose.yml logs avisos
import { createServer } from "node:http";

const MAXIMO = 256 * 1024;
// Solo salen estos datos, y con la forma esperada.
const FORMAS = {
  alerta: /^[A-Za-z]{1,60}$/,
  severidad: /^(critica|alta|media)$/,
  estado: /^(firing|resolved)$/,
  hora: /^\d{4}-\d\d-\d\dT[\d:.]+(Z|[+-]\d\d:\d\d)$/,
  persona: /^(\(TBD\)|m\d{1,2})$/,
  procedimiento: /^infra\/alertas\/README\.md#[a-z]{1,60}$/,
};
const ESTADOS = { firing: "activa", resolved: "normalizada" };
const con = (forma, valor) => (FORMAS[forma].test(String(valor)) ? String(valor) : undefined);

function anotar({ status, labels = {}, annotations = {}, startsAt, endsAt }) {
  const estado = ESTADOS[con("estado", status)];
  console.log(
    JSON.stringify({
      tiempo: new Date().toISOString(),
      alerta: con("alerta", labels.alertname),
      severidad: con("severidad", labels.severidad),
      estado,
      desde: con("hora", startsAt),
      hasta: estado === "normalizada" ? con("hora", endsAt) : undefined,
      responsable: con("persona", annotations.responsable),
      suplente: con("persona", annotations.suplente),
      procedimiento: con("procedimiento", annotations.procedimiento),
    }),
  );
}

const servidor = createServer(async (pedido, respuesta) => {
  const responder = (codigo) => respuesta.writeHead(codigo).end();
  if (pedido.method !== "POST") return responder(405);
  try {
    let cuerpo = "";
    pedido.setEncoding("utf8");
    for await (const parte of pedido) {
      cuerpo += parte;
      if (cuerpo.length > MAXIMO) return responder(413);
    }
    for (const aviso of JSON.parse(cuerpo).alerts) anotar(aviso);
    responder(204);
  } catch {
    responder(400);
  }
});
servidor.listen(8080);
process.on("SIGTERM", () => process.exit(0));
