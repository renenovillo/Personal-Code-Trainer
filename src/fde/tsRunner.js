// Runner de TypeScript en el navegador.
// 1) sucrase quita los tipos (TS -> JS) — se carga bajo demanda, en su propio chunk.
// 2) El JS corre en un Web Worker aislado, con console.log capturado y límite de tiempo,
//    para que un bucle infinito no congele la página.
// Nota pedagógica: sucrase NO hace chequeo de tipos (igual que `tsx` o esbuild);
// el chequeo estático lo hace `tsc --noEmit` en tu máquina.

let sucrasePromise = null;
const getSucrase = () => (sucrasePromise ||= import("sucrase"));

// Exportado para que scripts/verify-fde.mjs ejecute exactamente el mismo código en Node.
export const WORKER_SRC = `
const fmt = (v, depth = 0) => {
  if (typeof v === "string") return depth ? JSON.stringify(v) : v;
  if (v === undefined) return "undefined";
  if (v === null || typeof v !== "object") return typeof v === "function" ? "[Function " + (v.name || "anónima") + "]" : String(v);
  if (depth > 4) return "[…]";
  if (v instanceof Error) return v.name + ": " + v.message;
  if (Array.isArray(v)) return "[" + v.map(x => fmt(x, depth + 1)).join(", ") + "]";
  if (v instanceof Map) return "Map(" + v.size + ") {" + [...v].map(([k, x]) => fmt(k, depth + 1) + " => " + fmt(x, depth + 1)).join(", ") + "}";
  if (v instanceof Set) return "Set(" + v.size + ") {" + [...v].map(x => fmt(x, depth + 1)).join(", ") + "}";
  const name = v.constructor && v.constructor.name !== "Object" ? v.constructor.name + " " : "";
  const entries = Object.entries(v).map(([k, x]) => k + ": " + fmt(x, depth + 1));
  return name + "{" + (entries.length ? " " + entries.join(", ") + " " : "") + "}";
};
const out = [];
const log = (...a) => out.push(a.map(x => fmt(x)).join(" "));
console.log = log; console.info = log; console.warn = log; console.error = log;
self.onmessage = async (e) => {
  try {
    const fn = new Function("return (async () => {\\n" + e.data + "\\n})()");
    await fn();
    self.postMessage({ ok: true, out: out.join("\\n") });
  } catch (err) {
    const msg = err && err.name ? err.name + ": " + err.message : String(err);
    self.postMessage({ ok: false, out: (out.length ? out.join("\\n") + "\\n" : "") + msg });
  }
};`;

let workerUrl = null;

export async function transpileTs(code) {
  let js;
  try {
    const { transform } = await getSucrase();
    js = transform(code, { transforms: ["typescript"], disableESTransforms: true }).code;
  } catch (e) {
    return { ok: false, out: "Error de sintaxis: " + String(e.message || e) };
  }
  if (/^\s*(import|export)\s/m.test(js)) {
    return { ok: false, out: "En este runner no hay módulos: quita import/export y escribe todo en un solo archivo." };
  }
  return { ok: true, js };
}

export async function runTs(code, timeoutMs = 4000) {
  const t = await transpileTs(code);
  if (!t.ok) return t;
  const js = t.js;
  workerUrl ||= URL.createObjectURL(new Blob([WORKER_SRC], { type: "text/javascript" }));
  return new Promise(resolve => {
    const w = new Worker(workerUrl);
    const timer = setTimeout(() => {
      w.terminate();
      resolve({ ok: false, out: `Tiempo agotado (${timeoutMs / 1000}s): ¿un bucle infinito o una promesa que nunca resuelve?` });
    }, timeoutMs);
    w.onmessage = e => { clearTimeout(timer); w.terminate(); resolve(e.data); };
    w.onerror = e => { clearTimeout(timer); w.terminate(); resolve({ ok: false, out: String(e.message || e) }); };
    w.postMessage(js);
  });
}

// Para el explorador de contexto: variables declaradas en el starter.
export function parseTsVars(starter) {
  if (!starter) return [];
  const vars = [];
  starter.split("\n").forEach(line => {
    const m = line.match(/^(?:const|let)\s+(\w+)(\s*:\s*[^=]+)?\s*=\s*(.+)$/);
    if (!m) return;
    const val = m[3].trim();
    let type = m[2] ? m[2].replace(/^\s*:\s*/, "").trim() : "valor";
    if (!m[2]) {
      if (val.startsWith("[")) type = "array";
      else if (val.startsWith("{")) type = "objeto";
      else if (val.startsWith("'") || val.startsWith('"') || val.startsWith("`")) type = "string";
      else if (/^-?\d/.test(val)) type = "number";
    }
    vars.push({ name: m[1], type, preview: val.length > 46 ? val.slice(0, 43) + "…" : val });
  });
  return vars;
}
