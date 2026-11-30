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
