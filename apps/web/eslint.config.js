import tseslint from "typescript-eslint";

export default tseslint.config(
  { ignores: [".next/", "next-env.d.ts", "generado/"] },
  ...tseslint.configs.strict,
  {
    rules: {
      "no-console": "error",
      "no-restricted-syntax": [
        "error",
        {
          // Los datos van como campos, así pasan por la lista de permitidos.
          selector: "CallExpression[callee.object.name='registro'][arguments.0.type!='Literal']",
          message: "El mensaje del registro tiene que ser un texto fijo.",
        },
      ],
    },
  },
  { files: ["comun/telemetria.ts", "scripts/**"], rules: { "no-console": "off" } },
);
