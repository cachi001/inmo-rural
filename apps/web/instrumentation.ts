import type { Instrumentation } from "next";

export async function register(): Promise<void> {
  if (process.env.NEXT_RUNTIME !== "nodejs") return;
  const { iniciarTelemetria, silenciarConsola } = await import("./comun/telemetria");
  iniciarTelemetria();
  if (process.env.NODE_ENV === "production") silenciarConsola();
}

export const onRequestError: Instrumentation.onRequestError = async (error, _pedido, origen) => {
  if (process.env.NEXT_RUNTIME !== "nodejs") return;
  const { registro } = await import("./comun/registro");
  const { tipoDeError } = await import("./comun/permitidos");
  registro.error("Falla no prevista", {
    "error.type": tipoDeError(error),
    "http.route": origen.routePath,
  });
};
