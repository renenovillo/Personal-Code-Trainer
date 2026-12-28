// Verifica el contenido de una ruta (fde | ds) con los mismos motores del navegador:
//   Python → Pyodide 0.23.4 (con NumPy, pandas y scikit-learn si el ejercicio los importa) · SQL → sql.js 1.8.0 · TypeScript → sucrase + el código del Web Worker
// Para cada ejercicio: la solución debe correr sin error y producir salida, y el starter sin
// resolver NO debe pasar la validación (si no, el ejercicio se regalaría).
// Bash → just-bash · YAML → js-yaml (mismo módulo src/fde/runners.js que usa la app).
// Uso: npm run verify:fde · npm run verify:ds
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { WORKER_SRC, transpileTs } from "../src/fde/tsRunner.js";
import { runBash, runYaml } from "../src/fde/runners.js";

const require = createRequire(import.meta.url);
const ruta = process.argv[2] || "fde";
const content = JSON.parse(readFileSync(new URL(`../src/${ruta}/content.json`, import.meta.url), "utf8"));
const unidades = content.weeks || content.modules; // semanas (FDE) o módulos (DS)

// ---------- Python (misma secuencia que runPython en App.jsx) ----------
const { loadPyodide } = require("pyodide");
const pyodide = await loadPyodide();
async function runPython(code) {
  await pyodide.runPythonAsync("import sys, io\nsys.stdout = io.StringIO()\nsys.stderr = sys.stdout");
  const ns = pyodide.globals.get("dict")();
  try {
    await pyodide.loadPackagesFromImports(code, { messageCallback() {} });
    await pyodide.runPythonAsync(code, { globals: ns });
    return { ok: true, out: pyodide.runPython("sys.stdout.getvalue()") };
  } catch (e) {
    return { ok: false, out: String(e.message || e) };
  } finally {
    ns.destroy();
  }
}

// ---------- SQL ----------
const initSqlJs = require("sql.js");
const SQL = await initSqlJs();
function runSql(setup, code) {
  const db = new SQL.Database();
  try {
    if (setup) db.run(setup);
    return { ok: true, results: db.exec(code) };
  } catch (e) {
    return { ok: false, error: String(e.message || e) };
  } finally {
    db.close();
  }
}
const sqlKey = res => JSON.stringify((res || []).map(r => ({ c: r.columns, v: r.values })));

// ---------- TypeScript (el mismo WORKER_SRC, ejecutado con un self falso) ----------
async function runTs(code) {
  const t = await transpileTs(code);
  if (!t.ok) return t;
  const saved = { log: console.log, info: console.info, warn: console.warn, error: console.error };
  try {
    return await new Promise((resolve, reject) => {
      const self = { postMessage: resolve };
      new Function("self", WORKER_SRC)(self);
      self.onmessage({ data: t.js });
      setTimeout(() => reject(new Error("timeout")), 4000);
    });
  } finally {
    Object.assign(console, saved);
  }
}

// ---------- Recorrido ----------
let fails = 0, checked = 0, lessons = 0;
const fail = (id, msg) => { fails++; console.log(`✘ ${id}: ${msg}`); };
for (const w of unidades) for (const l of w.lessons || []) {
  lessons++;
  for (const c of l.concepts) if (!c.title || !c.body) fail(`${w.n}/${l.title}`, "concepto vacío");
  if (l.example && (!l.example.code || !l.example.lang)) fail(`${w.n}/${l.title}`, "ejemplo incompleto");
}

for (const week of unidades) {
  for (const it of week.items) {
    checked++;
    if (it.kind === "quiz") {
      if (!(it.answer >= 0 && it.answer < it.options.length)) fail(it.id, "respuesta fuera de rango");
      if (new Set(it.options).size !== it.options.length) fail(it.id, "opciones repetidas");
      if (!it.explain) fail(it.id, "falta explicación");
      continue;
    }
    if (!it.hints || it.hints.length !== 3) fail(it.id, "las pistas deben ser 3");
    if (it.runner === "sql") {
      const sol = runSql(it.setup, it.solution);
      if (!sol.ok) { fail(it.id, "la solución falla: " + sol.error); continue; }
      if (!sol.results.length || !sol.results[0].values.length) fail(it.id, "la solución no devuelve filas");
      const st = runSql(it.setup, it.starter);
      if (st.ok && sqlKey(st.results) === sqlKey(sol.results)) fail(it.id, "el starter ya pasa la validación");
      continue;
    }
    const run = { python: runPython, ts: runTs, bash: c => runBash(c, it), yaml: c => runYaml(c) }[it.runner];
    if (!run) { fail(it.id, "runner desconocido: " + it.runner); continue; }
    const sol = await run(it.solution);
    if (!sol.ok) { fail(it.id, "la solución falla:\n" + sol.out); continue; }
    if (!sol.out.trim()) { fail(it.id, "la solución no imprime nada"); continue; }
    const again = await run(it.solution);
    if (/Warning/.test(sol.out)) fail(it.id, "la solución imprime advertencias:\n" + sol.out);
    if (again.out.trim() !== sol.out.trim()) fail(it.id, "salida no determinista");
    const st = await run(it.starter);
    if (st.ok && st.out.trim() === sol.out.trim()) fail(it.id, "el starter ya pasa la validación");
    if (process.env.VERBOSE) console.log(`── ${it.id}\n${sol.out.trim()}`);
  }
}

console.log(fails ? `\n${fails} problema(s) en ${checked} ítems.` : `✔ ${checked} ítems en ${lessons} lecciones verificados (soluciones corren y validan; starters no se regalan).`);
process.exit(fails ? 1 : 0);
