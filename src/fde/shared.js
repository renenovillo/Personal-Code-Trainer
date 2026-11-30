// Piezas pequeñas de la Ruta FDE que el App necesita siempre (el contenido completo
// y la UI de la ruta viven en FdeRoute.jsx y se cargan bajo demanda).
export const emptyFde = () => ({ shift: 0, deliverables: {}, reviews: {}, xpGiven: {}, langs: {} });

export const TS_LANG = {
  id: "typescript", name: "TypeScript", runner: "ts", color: "#B8860B",
  cheatsheet: [
    { title: "Básico", items: [["const x: number = 1", "constante tipada"], ["let s = 'a'", "reasignable (tipo inferido)"], ["`Total: ${x}`", "template literal"], ["x.toFixed(2)", "2 decimales"], ["a === b", "igualdad estricta (usa siempre esta)"], ["a ?? b", "b si a es null/undefined"]] },
    { title: "Tipos", items: [["type V = { id: number; ciudad?: string }", "objeto (? = opcional)"], ["A | B", "unión"], ["function f<T>(x: T): T", "genérico"], ["Partial<T>, Pick<T,'a'>, Omit<T,'id'>", "utilitarios"], ["Record<string, number>", "diccionario"], ["x as Tipo", "aserción (sin validar)"]] },
    { title: "Arrays y Map", items: [["xs.map(f) / xs.filter(f)", "transformar / filtrar"], ["xs.reduce((a, x) => a + x, 0)", "acumular"], ["[...xs].sort((a, b) => a - b)", "ordenar copia"], ["new Map<K, V>()", "dict con claves de cualquier tipo"], ["m.get(k) ?? 0", "leer con default"], ["const [a, b] = xs", "desestructurar"]] },
    { title: "Async", items: [["async function f(): Promise<T>", "función asíncrona"], ["await Promise.all(ps)", "esperar varias (gather)"], ["for await (const x of gen())", "consumir stream"], ["async function* gen() { yield x }", "generador async"]] },
    { title: "Clases", items: [["class A implements I { }", "cumplir una interface"], ["#campo", "privado real en ejecución"], ["get precio() { }", "getter"], ["class E extends Error", "error propio"]] },
    { title: "Web", items: [["new Request(url, { method, body })", "petición"], ["new Response(JSON.stringify(d), { status })", "respuesta"], ["await req.json()", "leer cuerpo"], ["new URL(req.url).searchParams.get('n')", "query string"], ["req.headers.get('Authorization')", "header"]] },
  ],
};

export const BASH_LANG = {
  id: "bash", name: "Bash", runner: "bash", color: "#3B4A5A",
  cheatsheet: [
    { title: "Moverse", items: [["pwd", "dónde estoy"], ["ls -la", "listar (con ocultos)"], ["cd carpeta / cd ..", "entrar / subir"], ["mkdir -p a/b", "crear carpetas"], ["touch f", "crear archivo vacío"], ["cat f / head -n 3 f / tail -n 3 f", "ver archivo"]] },
    { title: "Texto y pipes", items: [["a | b", "salida de a → entrada de b"], ["grep -c patrón f", "contar líneas que coinciden"], ["cut -d, -f2", "columna 2 separada por coma"], ["sort | uniq -c", "contar repetidos"], ["sort -t, -k4 -n -r", "ordenar por columna 4, numérico, desc"], ["awk -F, '{s+=$4} END {print s}'", "sumar columna 4"], ["wc -l", "contar líneas"]] },
    { title: "Redirecciones", items: [["> f", "escribir (sobrescribe)"], [">> f", "agregar al final"], ["2> f", "errores a un archivo"], ["tail -n +2", "saltar encabezado"]] },
    { title: "Variables y scripts", items: [["X=valor", "sin espacios alrededor del ="], ["\"$X\"", "expande; '$X' no"], ["$(comando)", "insertar salida"], ["$1 $2 $#", "argumentos y cantidad"], ["$?", "código de salida del último comando"], ["a && b / a || b", "si a salió bien / mal"], ["set -euo pipefail", "fallar rápido"]] },
  ],
};

export const YAML_LANG = {
  id: "yaml", name: "YAML", runner: "yaml", color: "#8A5A00",
  cheatsheet: [
    { title: "Estructura", items: [["clave: valor", "entrada de un objeto"], ["- elemento", "elemento de una lista"], ["indentación", "solo espacios; define quién contiene a quién"], ["[a, b]", "lista en una línea"], ["{a: 1}", "objeto en una línea"]] },
    { title: "Tipos y trampas", items: [["8000 · 3.10", "números (3.10 → 3.1)"], ["true / false", "booleanos"], ["\"3.10\" · \"NO\"", "fuerza texto"], ["null o ~", "vacío"], ["clave: |", "texto multilínea (conserva saltos)"], ["# comentario", "se ignora"]] },
    { title: "Compose y Actions", items: [["services: → nombre:", "un servicio por clave"], ["ports: [\"8000:8000\"]", "host:contenedor"], ["depends_on: [db]", "orden de arranque"], ["on: push: branches: [main]", "cuándo corre"], ["needs: job", "esperar a otro job"], ["${{ secrets.X }}", "secreto del repo"]] },
  ],
};
