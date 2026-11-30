// Runners de Bash y YAML para la Ruta FDE. Ambos se cargan bajo demanda.
//
// Bash: just-bash (Vercel Labs) — un Bash simulado en JavaScript con sistema de archivos
// en memoria. Soporta pipes, redirecciones, variables, comillas, funciones, bucles, heredocs,
// códigos de salida y comandos como ls, cat, grep, cut, sort, uniq, wc, head, tail, sed, awk,
// jq, mkdir, touch, cp, mv, rm, find. No hay red, ni git, ni python: es un aula, no una VM.
//
// YAML: js-yaml. Lo que importa de YAML es la estructura que produce, así que el runner
// muestra el resultado como JSON y la validación compara estructuras, no texto.

let bashMod = null;
const getBash = () => (bashMod ||= import("just-bash/browser"));

export async function runBash(code, ex = {}) {
  try {
    const { Bash } = await getBash();
    const files = {};
    for (const [path, content] of Object.entries(ex.files || {})) files[path.startsWith("/") ? path : "/home/estudiante/" + path] = content;
    const bash = new Bash({ files, cwd: "/home/estudiante" });
    const r = await bash.exec(code);
    let out = r.stdout || "";
    if (ex.after) {
      const a = await bash.exec(ex.after);
      out += a.stdout || "";
      if (a.stderr) out += a.stderr;
    }
    const err = r.stderr ? r.stderr : "";
    return { ok: true, out: out + (err ? (out && !out.endsWith("\n") ? "\n" : "") + err : ""), exitCode: r.exitCode };
  } catch (e) {
    return { ok: false, out: String(e.message || e) };
  }
}

let yamlMod = null;
const getYaml = () => (yamlMod ||= import("js-yaml"));

const canonical = v => {
  if (Array.isArray(v)) return v.map(canonical);
  if (v && typeof v === "object" && !(v instanceof Date)) {
    return Object.fromEntries(Object.keys(v).sort().map(k => [k, canonical(v[k])]));
  }
  return v instanceof Date ? v.toISOString() : v;
};

export async function runYaml(code) {
  try {
    const yaml = await getYaml();
    const data = yaml.load(code);
    return { ok: true, out: JSON.stringify(canonical(data) ?? null, null, 2), data };
  } catch (e) {
    const msg = String(e.message || e).split("\n")[0];
    return { ok: false, out: "YAML inválido: " + msg };
  }
}
