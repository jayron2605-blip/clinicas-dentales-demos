import path from "path";
import fs from "fs";
import { fileURLToPath } from "url";
import tailwindcss from "@tailwindcss/vite";
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";
import { viteSingleFile } from "vite-plugin-singlefile";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Optimización Essenza #3: vite-plugin-singlefile mete los ~370 KB de JS
// inline dentro del <head> (el <script type="module"> + el bundle).
// Este plugin, al final del build, mueve esos scripts al final del
// <body>: el <head> queda solo con meta + JSON-LD + CSS (~85 KB) y el
// navegador puede pintar antes de ejecutar el JS.
// El <style> se queda en <head> (sin CSS no hay primera pintura) y el
// JSON-LD también. Los scripts type="module" ya son diferidos por
// defecto; el script clásico necesita que exista #root, y al final
// del body ya existe. No se cambia nada del código, solo el orden.
function moveScriptsToBody() {
  return {
    name: "move-scripts-to-body",
    closeBundle() {
      const out = path.resolve(__dirname, "dist", "index.html");
      const html = fs.readFileSync(out, "utf-8");
      const headClose = html.indexOf("</head>");
      const head = html.slice(0, headClose);
      const rest = html.slice(headClose);
      // Todos los <script> del head salvo el JSON-LD (debe quedarse).
      // Vite escapa un literal </script> dentro del JS como <\/script>,
      // así que el primer </script> literal es siempre el cierre real.
      const scripts: string[] = [];
      const cleanedHead = head.replace(
        /<script(?![^>]*application\/ld\+json)[^>]*>[\s\S]*?<\/script>/g,
        (m) => {
          scripts.push(m);
          return "";
        },
      );
      if (scripts.length === 0) return;
      const newHtml =
        cleanedHead +
        // OJO: el reemplazo debe ser una función. Si se pasa el bundle como
        // string, String.replace interpreta $&, $', $$, etc. del código JS
        // minificado y lo corrompe (p. ej. "!$&&" se volvía "!</body>&").
        rest.replace("</body>", () => scripts.join("\n    ") + "\n  </body>");
      fs.writeFileSync(out, newHtml);
      console.log(
        `[move-scripts-to-body] movidos ${scripts.length} scripts del <head> al final del <body>`,
      );
    },
  };
}

// https://vite.dev/config/
export default defineConfig({
  plugins: [react(), tailwindcss(), viteSingleFile(), moveScriptsToBody()],
  resolve: {
    alias: {
      "@": path.resolve(__dirname, "src"),
    },
  },
});
