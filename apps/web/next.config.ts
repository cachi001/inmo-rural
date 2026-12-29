import { join } from "node:path";

import type { NextConfig } from "next";

const raiz = join(import.meta.dirname, "../..");

const config: NextConfig = {
  output: "standalone",
  outputFileTracingRoot: raiz,
  turbopack: { root: raiz },
  transpilePackages: ["@inmorural/cliente", "@inmorural/georef"],
  poweredByHeader: false,
};

export default config;
