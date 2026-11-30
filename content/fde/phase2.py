"""Fase 2 · TypeScript y Next.js (semanas 9 a 16).
Los ejercicios TS corren en un Web Worker: hay fetch, Request, Response y URL (APIs web),
pero no hay React, Node ni módulos. React y Next.js se practican con su lógica pura
(reducers, route handlers como funciones Request → Response) y con preguntas de lectura."""
from helpers import ts, quiz, case

LESSONS = {}

# ───────────────────────── Semana 9 · JavaScript moderno vía TypeScript ─────────────────────────
LESSONS[9] = {
    "theory": [
        "TypeScript = JavaScript + tipos que se borran al compilar. Lo que corre siempre es JavaScript; los tipos son una revisión antes de correr.",
        "const no se puede reasignar (pero un array const sí se puede mutar); let sí se reasigna. Evita var.",
        "Usa siempre === (compara valor y tipo); == convierte tipos y produce sorpresas como \"5\" == 5.",
        "Template literals: `Total: ${monto.toFixed(2)}` es el f-string de JavaScript.",
        "Una Promise es un valor futuro; async/await funciona como en Python y Promise.all es el asyncio.gather de JavaScript. En tu máquina, tsx ejecuta un .ts directo con Node.",
    ],
    "items": [
        quiz("w09-q1", "¿Qué imprime esta línea?",
             ["true false", "true true", "false false", "Error de tipos"], 0,
             "== convierte \"5\" a número antes de comparar; === no convierte y los tipos difieren. TypeScript marcaría la comparación como sospechosa, pero el JavaScript resultante corre igual.",
             snippet='console.log("5" == 5, "5" === 5);', lang="typescript"),
        ts("w09-e1", "Escribe precioConIva(precio: number, iva = 0.12): number y muestra los dos resultados con 2 decimales: 'Con IVA: 952.00' y 'Con IVA 15%: 977.50'.",
           """
           function precioConIva(precio: number, iva = 0.12): number {
             return 0; // completa
           }
           """,
           """
           function precioConIva(precio: number, iva = 0.12): number {
             return precio * (1 + iva);
           }
           console.log(`Con IVA: ${precioConIva(850).toFixed(2)}`);
           console.log(`Con IVA 15%: ${precioConIva(850, 0.15).toFixed(2)}`);
           """,
           ["Parámetros con default igual que en Python; el tipo del retorno va después de los paréntesis.", "return precio * (1 + iva); y formatea con .toFixed(2) dentro de un template literal.", "console.log(`Con IVA: ${precioConIva(850).toFixed(2)}`) y la segunda con 0.15."]),
        ts("w09-e2", "Resume el CSV: total de monto por ciudad. Imprime una línea por ciudad en orden alfabético con el formato 'Cuenca: 265.40'.",
           """
           const csv = `fecha,ciudad,monto
           2026-12-01,Cuenca,120.50
           2026-12-01,Quito,80.00
           2026-12-02,Cuenca,45.00
           2026-12-02,Guayaquil,300.00
           2026-12-03,Cuenca,99.90`;
           """,
           """
           const csv = `fecha,ciudad,monto
           2026-12-01,Cuenca,120.50
           2026-12-01,Quito,80.00
           2026-12-02,Cuenca,45.00
           2026-12-02,Guayaquil,300.00
           2026-12-03,Cuenca,99.90`;
           const totales = new Map<string, number>();
           for (const linea of csv.split("\\n").slice(1)) {
             const [, ciudad, monto] = linea.split(",");
             totales.set(ciudad, (totales.get(ciudad) ?? 0) + Number(monto));
           }
           for (const ciudad of [...totales.keys()].sort()) {
             console.log(`${ciudad}: ${totales.get(ciudad)!.toFixed(2)}`);
           }
           """,
           ["Es el mismo split-apply-combine de Python: split por líneas, saltar el encabezado, acumular.", "Un Map<string, number> con (totales.get(ciudad) ?? 0) + Number(monto). La desestructuración [, ciudad, monto] salta la fecha.", "Recorre [...totales.keys()].sort() e imprime con toFixed(2)."]),
        ts("w09-e3", "Lanza las 3 consultas a la vez con Promise.all, imprime el array de resultados y luego la suma.",
           """
           async function consultar(ciudad: string): Promise<number> {
             await new Promise(r => setTimeout(r, 10)); // simula la red
             const datos: Record<string, number> = { Cuenca: 120.5, Quito: 80, Loja: 45 };
             return datos[ciudad];
           }

           const ciudades = ["Cuenca", "Quito", "Loja"];
           """,
           """
           async function consultar(ciudad: string): Promise<number> {
             await new Promise(r => setTimeout(r, 10)); // simula la red
             const datos: Record<string, number> = { Cuenca: 120.5, Quito: 80, Loja: 45 };
             return datos[ciudad];
           }

           const ciudades = ["Cuenca", "Quito", "Loja"];
           const resultados = await Promise.all(ciudades.map(c => consultar(c)));
           console.log(resultados);
           console.log(resultados.reduce((a, b) => a + b, 0));
           """,
           ["Promise.all recibe un array de promesas y espera a todas; es el asyncio.gather de JS.", "ciudades.map(c => consultar(c)) crea las promesas; await Promise.all(...) las resuelve en orden.", "console.log(resultados) y luego resultados.reduce((a, b) => a + b, 0)."]),
    ],
}

# ───────────────────────── Semana 10 · El sistema de tipos ─────────────────────────
LESSONS[10] = {
    "theory": [
        "Unión: type Resultado = { ok: true; valor: number } | { ok: false; error: string }. El campo ok discrimina entre las dos formas.",
        "Narrowing: después de if (r.ok), TypeScript sabe que r tiene valor; en el else, sabe que tiene error.",
        "Genéricos: function agrupar<T, K>(xs: T[], clave: (x: T) => K) funciona para cualquier T sin perder el tipo.",
        "Tipos utilitarios: Partial<T> (todo opcional), Pick<T, 'a'>, Omit<T, 'id'>, Record<K, V>.",
        "Los tipos desaparecen en ejecución: los datos que llegan de afuera (JSON, formularios) se validan con zod, el equivalente de Pydantic. vitest es el pytest de TypeScript.",
    ],
    "items": [
        ts("w10-e1", "Completa describir(r: Resultado): si ok, retorna 'valor: <valor>'; si no, 'error: <error>'. Imprime describir para cada resultado.",
           """
           type Resultado = { ok: true; valor: number } | { ok: false; error: string };

           function describir(r: Resultado): string {
             return ""; // usa narrowing con r.ok
           }

           const resultados: Resultado[] = [{ ok: true, valor: 42 }, { ok: false, error: "monto inválido" }];
           for (const r of resultados) console.log(describir(r));
           """,
           """
           type Resultado = { ok: true; valor: number } | { ok: false; error: string };

           function describir(r: Resultado): string {
             if (r.ok) return `valor: ${r.valor}`;
             return `error: ${r.error}`;
           }

           const resultados: Resultado[] = [{ ok: true, valor: 42 }, { ok: false, error: "monto inválido" }];
           for (const r of resultados) console.log(describir(r));
           """,
           ["Dentro de if (r.ok) TypeScript ya sabe cuál de las dos formas es r.", "if (r.ok) return `valor: ${r.valor}`; y fuera del if, el caso de error.", "Intenta escribir r.valor fuera del if: en tu editor verías el error de tipos."]),
        ts("w10-e2", "Escribe la función genérica agrupar<T, K>(xs, clave) que retorna un Map<K, T[]>. Úsala para agrupar las ventas por ciudad e imprime 'ciudad: N ventas' por grupo, en orden de aparición.",
           """
           type Venta = { ciudad: string; monto: number };
           const ventas: Venta[] = [
             { ciudad: "Cuenca", monto: 120.5 }, { ciudad: "Quito", monto: 80 },
             { ciudad: "Cuenca", monto: 45 }, { ciudad: "Cuenca", monto: 99.9 },
           ];

           function agrupar<T, K>(xs: T[], clave: (x: T) => K): Map<K, T[]> {
             return new Map(); // completa
           }
           """,
           """
           type Venta = { ciudad: string; monto: number };
           const ventas: Venta[] = [
             { ciudad: "Cuenca", monto: 120.5 }, { ciudad: "Quito", monto: 80 },
             { ciudad: "Cuenca", monto: 45 }, { ciudad: "Cuenca", monto: 99.9 },
           ];

           function agrupar<T, K>(xs: T[], clave: (x: T) => K): Map<K, T[]> {
             const grupos = new Map<K, T[]>();
             for (const x of xs) {
               const k = clave(x);
               grupos.set(k, [...(grupos.get(k) ?? []), x]);
             }
             return grupos;
           }

           for (const [ciudad, grupo] of agrupar(ventas, v => v.ciudad)) {
             console.log(`${ciudad}: ${grupo.length} ventas`);
           }
           """,
           ["Es el setdefault(...).append de Python, con tipos que viajan de la entrada a la salida.", "Para cada x: calcula k = clave(x) y guarda [...(grupos.get(k) ?? []), x].", "for (const [ciudad, grupo] of agrupar(ventas, v => v.ciudad)) console.log(...)"]),
        ts("w10-e3", "Validación en ejecución (lo que hace zod): completa validarVenta(x: unknown). Retorna la Venta si ciudad es un string no vacío y monto es un número >= 0; si no, retorna la lista de errores ('ciudad inválida', 'monto inválido'). Imprime el resultado de cada entrada.",
           """
           type Venta = { ciudad: string; monto: number };

           function validarVenta(x: unknown): Venta | string[] {
             const errores: string[] = [];
             // completa
             return errores;
           }

           const entradas: unknown[] = [
             { ciudad: "Cuenca", monto: 120.5 },
             { ciudad: "", monto: -3 },
             { ciudad: "Quito", monto: "80" },
             null,
           ];
           for (const e of entradas) console.log(validarVenta(e));
           """,
           """
           type Venta = { ciudad: string; monto: number };

           function validarVenta(x: unknown): Venta | string[] {
             const errores: string[] = [];
             const o = (typeof x === "object" && x !== null ? x : {}) as Record<string, unknown>;
             if (typeof o.ciudad !== "string" || o.ciudad === "") errores.push("ciudad inválida");
             if (typeof o.monto !== "number" || o.monto < 0) errores.push("monto inválido");
             if (errores.length) return errores;
             return { ciudad: o.ciudad as string, monto: o.monto as number };
           }

           const entradas: unknown[] = [
             { ciudad: "Cuenca", monto: 120.5 },
             { ciudad: "", monto: -3 },
             { ciudad: "Quito", monto: "80" },
             null,
           ];
           for (const e of entradas) console.log(validarVenta(e));
           """,
           ["unknown obliga a comprobar antes de usar: typeof x === \"object\" && x !== null.", "Trata x como Record<string, unknown> y valida cada campo con typeof.", "Si hay errores retórnalos; si no, construye { ciudad: o.ciudad as string, monto: o.monto as number }."]),
        quiz("w10-q1", "Tienes type Venta = { id: number; ciudad: string; monto: number }. ¿Qué tipo describe el cuerpo de un POST para crear una venta, donde el servidor asigna el id?",
             ["Omit<Venta, \"id\">", "Partial<Venta>", "Pick<Venta, \"id\">", "Record<string, Venta>"], 0,
             "Omit quita el campo id y deja ciudad y monto obligatorios. Partial haría todo opcional (incluido monto), que es más permisivo de lo que quieres."),
        quiz("w10-q2", "En vitest, ¿cuál de estas aserciones pasa?",
             ["expect({ monto: 1 }).toEqual({ monto: 1 })",
              "expect({ monto: 1 }).toBe({ monto: 1 })",
              "Las dos pasan",
              "Ninguna pasa"], 0,
             "toBe compara identidad (el mismo objeto en memoria, como is en Python); toEqual compara contenido (como == entre dicts). Para objetos y arrays casi siempre quieres toEqual."),
    ],
}

# ───────────────────────── Semana 11 · Backend en Node ─────────────────────────
LESSONS[11] = {
    "theory": [
        "Hono (y los route handlers de Next.js) usan las APIs web estándar: una ruta es una función async (req: Request) => Response.",
        "new URL(req.url).searchParams.get('ciudad') lee los parámetros de consulta.",
        "fetch NO lanza error con un 404 o un 500: debes revisar res.ok o res.status tú mismo.",
        "Crea clases de error propias (class HttpError extends Error) para saber qué falló y qué responder.",
        "process.env.MI_VARIABLE lee variables de entorno en el servidor; nunca deben terminar en el código que se envía al navegador.",
    ],
    "items": [
        ts("w11-e1", "Completa app(req): GET /salud → 200 {\"ok\":true}; GET /ventas?ciudad=X → 200 con las ventas de esa ciudad (todas si no hay parámetro); cualquier otra ruta → 404 {\"error\":\"no encontrado\"}. El código de prueba imprime status y cuerpo.",
           """
           const VENTAS = [
             { id: 1, ciudad: "Cuenca", monto: 120.5 },
             { id: 2, ciudad: "Quito", monto: 80 },
             { id: 3, ciudad: "Cuenca", monto: 45 },
           ];

           const json = (data: unknown, status = 200) =>
             new Response(JSON.stringify(data), { status, headers: { "content-type": "application/json" } });

           async function app(req: Request): Promise<Response> {
             const url = new URL(req.url);
             return json({ error: "no encontrado" }, 404); // completa
           }

           for (const ruta of ["/salud", "/ventas?ciudad=Cuenca", "/ventas", "/clientes"]) {
             const res = await app(new Request("http://localhost" + ruta));
             console.log(res.status, await res.text());
           }
           """,
           """
           const VENTAS = [
             { id: 1, ciudad: "Cuenca", monto: 120.5 },
             { id: 2, ciudad: "Quito", monto: 80 },
             { id: 3, ciudad: "Cuenca", monto: 45 },
           ];

           const json = (data: unknown, status = 200) =>
             new Response(JSON.stringify(data), { status, headers: { "content-type": "application/json" } });

           async function app(req: Request): Promise<Response> {
             const url = new URL(req.url);
             if (req.method === "GET" && url.pathname === "/salud") return json({ ok: true });
             if (req.method === "GET" && url.pathname === "/ventas") {
               const ciudad = url.searchParams.get("ciudad");
               return json(ciudad ? VENTAS.filter(v => v.ciudad === ciudad) : VENTAS);
             }
             return json({ error: "no encontrado" }, 404);
           }

           for (const ruta of ["/salud", "/ventas?ciudad=Cuenca", "/ventas", "/clientes"]) {
             const res = await app(new Request("http://localhost" + ruta));
             console.log(res.status, await res.text());
           }
           """,
           ["Despacha por req.method y url.pathname, igual que el router de la semana 3 en Python.", "url.searchParams.get(\"ciudad\") devuelve null si no viene: úsalo para decidir si filtras.", "if (url.pathname === \"/ventas\") return json(ciudad ? VENTAS.filter(v => v.ciudad === ciudad) : VENTAS);"]),
        ts("w11-e2", "Completa obtenerJson(url, fetcher): si la respuesta no es ok, lanza new HttpError(res.status, url). El código de prueba ya captura el error: debe imprimir los datos de /ventas y luego 'HttpError 500 en /reporte'.",
           """
           class HttpError extends Error {
             constructor(public status: number, public url: string) {
               super(`HttpError ${status} en ${url}`);
               this.name = "HttpError";
             }
           }

           // fetch simulado: así puedes probar sin red
           const fakeFetch = async (url: string) =>
             url === "/ventas"
               ? new Response(JSON.stringify([{ ciudad: "Cuenca", monto: 120.5 }]), { status: 200 })
               : new Response("boom", { status: 500 });

           async function obtenerJson(url: string, fetcher = fakeFetch): Promise<unknown> {
             const res = await fetcher(url);
             return res.json(); // completa: revisa res.ok antes
           }

           for (const url of ["/ventas", "/reporte"]) {
             try {
               console.log(await obtenerJson(url));
             } catch (e) {
               console.log(e instanceof HttpError ? e.message : "otro error");
             }
           }
           """,
           """
           class HttpError extends Error {
             constructor(public status: number, public url: string) {
               super(`HttpError ${status} en ${url}`);
               this.name = "HttpError";
             }
           }

           // fetch simulado: así puedes probar sin red
           const fakeFetch = async (url: string) =>
             url === "/ventas"
               ? new Response(JSON.stringify([{ ciudad: "Cuenca", monto: 120.5 }]), { status: 200 })
               : new Response("boom", { status: 500 });

           async function obtenerJson(url: string, fetcher = fakeFetch): Promise<unknown> {
             const res = await fetcher(url);
             if (!res.ok) throw new HttpError(res.status, url);
             return res.json();
           }

           for (const url of ["/ventas", "/reporte"]) {
             try {
               console.log(await obtenerJson(url));
             } catch (e) {
               console.log(e instanceof HttpError ? e.message : "otro error");
             }
           }
           """,
           ["Sin revisar res.ok, el 500 llega hasta res.json() y falla con un error confuso ('Unexpected token b').", "Una línea antes del return: si !res.ok, lanza el error propio.", "if (!res.ok) throw new HttpError(res.status, url);"]),
        quiz("w11-q1", "En una app Next.js defines NEXT_PUBLIC_LLM_API_KEY en el .env. ¿Qué pasa?",
             ["La key queda incrustada en el JavaScript que descarga el navegador: cualquiera puede leerla",
              "Nada: los .env nunca salen del servidor",
              "Next.js la cifra automáticamente",
              "Solo la ven los usuarios autenticados"], 0,
             "El prefijo NEXT_PUBLIC_ significa \"exponer al cliente\". Los secretos van sin ese prefijo y se usan solo en código de servidor (route handlers, server actions)."),
    ],
}

# ───────────────────────── Semana 12 · React ─────────────────────────
LESSONS[12] = {
    "theory": [
        "Un componente es una función que recibe props y devuelve UI; React lo vuelve a ejecutar cuando cambian sus props o su estado.",
        "useState devuelve [valor, setValor]; solo setValor con un valor NUEVO provoca un re-render (mutar el array en su lugar no lo hace).",
        "Inmutabilidad: actualiza con copias ([...xs, nuevo], xs.map(...), {...obj, campo}) en vez de modificar.",
        "useEffect(fn, [deps]) corre después de renderizar, y otra vez solo si cambian las dependencias; [] = una vez al montar (típico para pedir datos).",
        "useReducer centraliza la lógica de estado en una función pura (estado, acción) → nuevo estado, que se puede probar sin navegador.",
    ],
    "items": [
        quiz("w12-q1", "Este botón no actualiza la lista en pantalla. ¿Por qué?",
             ["Se mutó el mismo array: setVentas recibe la misma referencia y React no detecta cambio",
              "Falta un useEffect",
              "push no existe en arrays de estado",
              "Hay que recargar la página para ver el estado nuevo"], 0,
             "React compara la referencia anterior con la nueva. La forma correcta es setVentas([...ventas, nueva]): un array nuevo.",
             snippet="""
             const [ventas, setVentas] = useState<Venta[]>([]);

             function agregar(nueva: Venta) {
               ventas.push(nueva);
               setVentas(ventas);
             }
             """, lang="tsx"),
        quiz("w12-q2", "¿Cuándo se ejecuta este efecto?",
             ["Una vez, después del primer render del componente",
              "En cada render",
              "Antes del primer render",
              "Nunca, porque el array está vacío"], 0,
             "El array vacío dice \"no depende de nada\", así que corre al montar y no se repite. Si dependiera de un filtro, irían [ciudad] y se volvería a pedir al cambiarlo.",
             snippet="""
             useEffect(() => {
               fetch("/api/ventas").then(r => r.json()).then(setVentas);
             }, []);
             """, lang="tsx"),
        ts("w12-e1", "Escribe el reducer de los filtros de la interfaz: acciones {tipo:'ciudad', valor}, {tipo:'texto', valor} y {tipo:'limpiar'}. Aplica las acciones en orden y luego imprime los nombres de productos que pasan el filtro (ciudad exacta si no es 'Todas'; texto contenido en el nombre, sin distinguir mayúsculas).",
           """
           type Estado = { ciudad: string; texto: string };
           type Accion = { tipo: "ciudad"; valor: string } | { tipo: "texto"; valor: string } | { tipo: "limpiar" };

           const inicial: Estado = { ciudad: "Todas", texto: "" };

           function reducer(estado: Estado, accion: Accion): Estado {
             return estado; // completa: retorna un objeto NUEVO
           }

           const datos = [
             { nombre: "Refrigeradora", ciudad: "Cuenca" }, { nombre: "Licuadora", ciudad: "Quito" },
             { nombre: "Lavadora", ciudad: "Cuenca" }, { nombre: "Televisor", ciudad: "Cuenca" },
           ];
           const acciones: Accion[] = [{ tipo: "texto", valor: "x" }, { tipo: "limpiar" }, { tipo: "ciudad", valor: "Cuenca" }, { tipo: "texto", valor: "ORA" }];
           const final = acciones.reduce(reducer, inicial);
           """,
           """
           type Estado = { ciudad: string; texto: string };
           type Accion = { tipo: "ciudad"; valor: string } | { tipo: "texto"; valor: string } | { tipo: "limpiar" };

           const inicial: Estado = { ciudad: "Todas", texto: "" };

           function reducer(estado: Estado, accion: Accion): Estado {
             switch (accion.tipo) {
               case "ciudad": return { ...estado, ciudad: accion.valor };
               case "texto": return { ...estado, texto: accion.valor };
               case "limpiar": return inicial;
             }
           }

           const datos = [
             { nombre: "Refrigeradora", ciudad: "Cuenca" }, { nombre: "Licuadora", ciudad: "Quito" },
             { nombre: "Lavadora", ciudad: "Cuenca" }, { nombre: "Televisor", ciudad: "Cuenca" },
           ];
           const acciones: Accion[] = [{ tipo: "texto", valor: "x" }, { tipo: "limpiar" }, { tipo: "ciudad", valor: "Cuenca" }, { tipo: "texto", valor: "ORA" }];
           const final = acciones.reduce(reducer, inicial);
           const visibles = datos.filter(d =>
             (final.ciudad === "Todas" || d.ciudad === final.ciudad) &&
             d.nombre.toLowerCase().includes(final.texto.toLowerCase()));
           console.log(visibles.map(d => d.nombre));
           """,
           ["Un switch sobre accion.tipo; cada caso retorna {...estado, campo: valor}.", "acciones.reduce(reducer, inicial) aplica todas las acciones como lo haría React.", "Filtra con (final.ciudad === \"Todas\" || d.ciudad === final.ciudad) && d.nombre.toLowerCase().includes(final.texto.toLowerCase())."]),
        ts("w12-e2", "Actualiza el stock del producto con id 2 a 35 SIN mutar el array original. Imprime el stock del id 2 en el original y en el nuevo, y si son el mismo array (===).",
           """
           const productos = [
             { id: 1, nombre: "Refrigeradora", stock: 12 },
             { id: 2, nombre: "Licuadora", stock: 40 },
           ];
           """,
           """
           const productos = [
             { id: 1, nombre: "Refrigeradora", stock: 12 },
             { id: 2, nombre: "Licuadora", stock: 40 },
           ];
           const nuevos = productos.map(p => (p.id === 2 ? { ...p, stock: 35 } : p));
           console.log(productos[1].stock, nuevos[1].stock, productos === nuevos);
           """,
           ["map crea un array nuevo; dentro, crea un objeto nuevo solo para el que cambia.", "p.id === 2 ? { ...p, stock: 35 } : p", "console.log(productos[1].stock, nuevos[1].stock, productos === nuevos) → 40 35 false"]),
    ],
}

# ───────────────────────── Semana 13 · Next.js ─────────────────────────
LESSONS[13] = {
    "theory": [
        "App Router: cada carpeta en app/ es una ruta; page.tsx es la pantalla y route.ts es un endpoint de API.",
        "Por defecto los componentes son Server Components: corren en el servidor, pueden leer secretos y bases de datos, y no tienen estado ni eventos.",
        "\"use client\" al inicio del archivo lo vuelve Client Component: ahí van useState, useEffect y onClick.",
        "Un route handler exporta funciones con el nombre del verbo: export async function POST(req: Request) { ... }.",
        "Server actions: funciones \"use server\" que un formulario puede llamar directamente; corren en el servidor sin escribir un endpoint aparte.",
    ],
    "items": [
        quiz("w13-q1", "Este componente lanza un error en Next.js. ¿Qué falta?",
             ["\"use client\" en la primera línea: useState solo existe en Client Components",
              "Importar React al inicio",
              "Convertirlo en función async",
              "Moverlo a la carpeta pages/"], 0,
             "En el App Router todo es Server Component salvo que digas lo contrario. Lo usual: la página (servidor) obtiene datos y le pasa props a un componente cliente pequeño que maneja la interacción.",
             snippet="""
             // app/chat/page.tsx
             import { useState } from "react";

             export default function Chat() {
               const [pregunta, setPregunta] = useState("");
               return <input value={pregunta} onChange={e => setPregunta(e.target.value)} />;
             }
             """, lang="tsx"),
        quiz("w13-q2", "Quieres un endpoint POST /api/preguntar que reenvíe la pregunta al agente de Python. ¿Dónde y cómo?",
             ["app/api/preguntar/route.ts con export async function POST(req: Request)",
              "app/api/preguntar/page.tsx con export default function POST()",
              "pages/preguntar.tsx con un formulario",
              "app/preguntar.ts con export const POST = true"], 0,
             "La ruta la define la carpeta y el archivo route.ts; la función exportada con el nombre del verbo atiende ese método."),
        ts("w13-e1", "Escribe el route handler POST: lee el JSON {pregunta}; si falta o tiene menos de 5 caracteres responde 400 {\"error\":\"pregunta muy corta\"}; si no, llama a preguntarAgente y responde 200 {\"respuesta\": ...}. El código de prueba imprime status y cuerpo.",
           """
           // agente simulado (en tu app: fetch al API de Python de la semana 5)
           async function preguntarAgente(pregunta: string): Promise<string> {
             return `Respuesta a: ${pregunta}`;
           }

           async function POST(req: Request): Promise<Response> {
             return new Response("completa", { status: 500 });
           }

           for (const cuerpo of [{ pregunta: "¿Cuánto vendió Cuenca?" }, { pregunta: "hola" }, {}]) {
             const res = await POST(new Request("http://localhost/api/preguntar", { method: "POST", body: JSON.stringify(cuerpo) }));
             console.log(res.status, await res.text());
           }
           """,
           """
           // agente simulado (en tu app: fetch al API de Python de la semana 5)
           async function preguntarAgente(pregunta: string): Promise<string> {
             return `Respuesta a: ${pregunta}`;
           }

           async function POST(req: Request): Promise<Response> {
             const { pregunta } = (await req.json()) as { pregunta?: string };
             if (!pregunta || pregunta.length < 5) {
               return new Response(JSON.stringify({ error: "pregunta muy corta" }), { status: 400 });
             }
             const respuesta = await preguntarAgente(pregunta);
             return new Response(JSON.stringify({ respuesta }), { status: 200 });
           }

           for (const cuerpo of [{ pregunta: "¿Cuánto vendió Cuenca?" }, { pregunta: "hola" }, {}]) {
             const res = await POST(new Request("http://localhost/api/preguntar", { method: "POST", body: JSON.stringify(cuerpo) }));
             console.log(res.status, await res.text());
           }
           """,
           ["await req.json() te da el cuerpo; valida antes de llamar al agente.", "const { pregunta } = (await req.json()) as { pregunta?: string }; si !pregunta || pregunta.length < 5 → 400.", "return new Response(JSON.stringify({ respuesta }), { status: 200 });"]),
        quiz("w13-q3", "¿Qué hace una server action como esta cuando el usuario envía el formulario?",
             ["Se ejecuta en el servidor: Next.js serializa el formulario, llama a la función y puede leer secretos sin exponerlos",
              "Se ejecuta en el navegador y luego sincroniza con el servidor",
              "Genera un archivo estático en el build",
              "Solo funciona si además defines un route handler"], 0,
             "\"use server\" marca la función como código de servidor invocable desde el cliente. Es la forma más corta de mutar datos desde un formulario.",
             snippet="""
             async function guardarNota(formData: FormData) {
               "use server";
               await db.notas.insert({ texto: formData.get("texto") });
             }

             <form action={guardarNota}><input name="texto" /><button>Guardar</button></form>
             """, lang="tsx"),
    ],
}

# ───────────────────────── Semana 14 · Interfaces de IA ─────────────────────────
LESSONS[14] = {
    "theory": [
        "Streaming en la web: el servidor envía la respuesta por partes (Server-Sent Events: líneas 'data: ...' separadas por una línea vacía) y la interfaz la va pintando.",
        "Un generador async (async function*) produce valores con yield a medida que llegan; se consume con for await.",
        "En un chat, los eventos no son solo texto: también hay llamadas a herramientas y sus resultados. Mostrarlos genera confianza y ayuda a depurar.",
        "El Vercel AI SDK resuelve la plomería: streamText en el servidor y useChat en el cliente manejan mensajes, estado de carga y streaming.",
        "Diseña para el error: el stream puede cortarse a la mitad; la interfaz debe mostrar lo recibido y un mensaje claro.",
    ],
    "items": [
        ts("w14-e1", "Consume el stream del modelo simulado con for await: imprime cada fragmento recibido con el formato '[n] fragmento' y al final 'Texto: <texto completo>'.",
           """
           async function* streamModelo(): AsyncGenerator<string> {
             for (const f of ["Cuenca ", "vendió ", "3826 ", "dólares."]) {
               await new Promise(r => setTimeout(r, 5));
               yield f;
             }
           }
           """,
           """
           async function* streamModelo(): AsyncGenerator<string> {
             for (const f of ["Cuenca ", "vendió ", "3826 ", "dólares."]) {
               await new Promise(r => setTimeout(r, 5));
               yield f;
             }
           }

           let texto = "";
           let n = 0;
           for await (const fragmento of streamModelo()) {
             n++;
             texto += fragmento;
             console.log(`[${n}] ${fragmento}`);
           }
           console.log(`Texto: ${texto}`);
           """,
           ["for await (const x of generador()) recibe cada yield cuando llega.", "Lleva un contador y concatena en texto dentro del bucle.", "console.log(`[${n}] ${fragmento}`) dentro y console.log(`Texto: ${texto}`) al final."]),
        ts("w14-e2", "Parsea los eventos SSE: cada bloque 'data: {json}' trae {type:'text', delta} o {type:'tool', name, input}. Imprime 'herramienta: <name> <input como JSON>' por cada llamada y al final 'respuesta: <texto armado con los delta>'. Ignora la línea 'data: [DONE]'.",
           """
           const sse = `data: {"type":"tool","name":"ventas_por_ciudad","input":{"ciudad":"Cuenca"}}

           data: {"type":"text","delta":"Cuenca vendió "}

           data: {"type":"text","delta":"3826 dólares."}

           data: [DONE]

           `;
           """,
           """
           const sse = `data: {"type":"tool","name":"ventas_por_ciudad","input":{"ciudad":"Cuenca"}}

           data: {"type":"text","delta":"Cuenca vendió "}

           data: {"type":"text","delta":"3826 dólares."}

           data: [DONE]

           `;

           let texto = "";
           for (const bloque of sse.split("\\n\\n")) {
             const linea = bloque.trim();
             if (!linea.startsWith("data: ")) continue;
             const dato = linea.slice(6);
             if (dato === "[DONE]") continue;
             const evento = JSON.parse(dato);
             if (evento.type === "tool") console.log(`herramienta: ${evento.name} ${JSON.stringify(evento.input)}`);
             if (evento.type === "text") texto += evento.delta;
           }
           console.log(`respuesta: ${texto}`);
           """,
           ["Los eventos están separados por una línea en blanco: split(\"\\n\\n\").", "Quita el prefijo 'data: ' (6 caracteres), salta [DONE] y haz JSON.parse del resto.", "Según evento.type: imprime la herramienta con JSON.stringify(evento.input) o acumula evento.delta."]),
        quiz("w14-q1", "El agente llamó a ventas_por_ciudad antes de responder. ¿Por qué mostrar esa llamada en el chat del cliente?",
             ["Porque el usuario ve de dónde sale la cifra y tú detectas rápido cuándo el agente usó la herramienta equivocada",
              "Porque reduce el costo de tokens",
              "Porque el modelo responde más rápido si la interfaz lo muestra",
              "No conviene: siempre hay que ocultar las herramientas"], 0,
             "En un despliegue con cliente, la confianza se gana mostrando el razonamiento verificable: \"consulté ventas de Cuenca → 3826\". Además es tu primera herramienta de depuración en producción."),
    ],
}

# ───────────────────────── Semana 15 · MCP en TypeScript ─────────────────────────
LESSONS[15] = {
    "theory": [
        "MCP habla JSON-RPC 2.0: cada mensaje tiene jsonrpc, id, method y params; la respuesta trae result o error con el mismo id.",
        "tools/list devuelve las herramientas (name, description, inputSchema en JSON Schema); tools/call ejecuta una con sus arguments.",
        "El SDK oficial (@modelcontextprotocol/sdk) hace esta plomería; entenderla te deja depurar cuando algo falla.",
        "Valida los arguments contra el inputSchema antes de ejecutar: el cliente o el modelo pueden mandar cualquier cosa.",
        "Servidor local por stdio: corre con los permisos de tu usuario. Servidor remoto por HTTP: necesita autenticación en cada petición.",
    ],
    "items": [
        ts("w15-e1", "Completa manejar(msg): 'tools/list' → result {tools: [...]} con name y description de cada herramienta; 'tools/call' → ejecuta la herramienta y retorna result {content: [{type:'text', text}]}; cualquier otro método → error {code: -32601, message: 'método no encontrado'}. Siempre con jsonrpc '2.0' y el mismo id.",
           """
           type Herramienta = { name: string; description: string; run: (args: any) => string };
           const HERRAMIENTAS: Herramienta[] = [
             { name: "stock", description: "Stock disponible por SKU", run: a => String({ "REF-01": 12 }[a.sku as string] ?? 0) },
             { name: "precio", description: "Precio de lista por SKU", run: a => String({ "REF-01": 899.99 }[a.sku as string] ?? "sin precio") },
           ];

           function manejar(msg: { id: number; method: string; params?: any }) {
             return {}; // completa
           }

           const mensajes = [
             { id: 1, method: "tools/list" },
             { id: 2, method: "tools/call", params: { name: "stock", arguments: { sku: "REF-01" } } },
             { id: 3, method: "resources/list" },
           ];
           for (const m of mensajes) console.log(JSON.stringify(manejar(m)));
           """,
           """
           type Herramienta = { name: string; description: string; run: (args: any) => string };
           const HERRAMIENTAS: Herramienta[] = [
             { name: "stock", description: "Stock disponible por SKU", run: a => String({ "REF-01": 12 }[a.sku as string] ?? 0) },
             { name: "precio", description: "Precio de lista por SKU", run: a => String({ "REF-01": 899.99 }[a.sku as string] ?? "sin precio") },
           ];

           function manejar(msg: { id: number; method: string; params?: any }) {
             const base = { jsonrpc: "2.0", id: msg.id };
             if (msg.method === "tools/list") {
               return { ...base, result: { tools: HERRAMIENTAS.map(h => ({ name: h.name, description: h.description })) } };
             }
             if (msg.method === "tools/call") {
               const h = HERRAMIENTAS.find(x => x.name === msg.params.name)!;
               return { ...base, result: { content: [{ type: "text", text: h.run(msg.params.arguments) }] } };
             }
             return { ...base, error: { code: -32601, message: "método no encontrado" } };
           }

           const mensajes = [
             { id: 1, method: "tools/list" },
             { id: 2, method: "tools/call", params: { name: "stock", arguments: { sku: "REF-01" } } },
             { id: 3, method: "resources/list" },
           ];
           for (const m of mensajes) console.log(JSON.stringify(manejar(m)));
           """,
           ["Arma una base { jsonrpc: \"2.0\", id: msg.id } y agrégale result o error según el método.", "tools/list: HERRAMIENTAS.map(h => ({ name: h.name, description: h.description })). tools/call: busca por msg.params.name y ejecuta h.run(msg.params.arguments).", "El caso por defecto: { ...base, error: { code: -32601, message: \"método no encontrado\" } }"]),
        ts("w15-e2", "Antes de ejecutar una herramienta, valida sus argumentos contra el esquema: completa validar(args, schema) que retorna la lista de errores ('falta <campo>' si un required no viene, '<campo> debe ser <tipo>' si el typeof no coincide). Imprime los errores de cada caso.",
           """
           type Schema = { required: string[]; properties: Record<string, { type: "string" | "number" }> };
           const schema: Schema = {
             required: ["sku", "cantidad"],
             properties: { sku: { type: "string" }, cantidad: { type: "number" } },
           };

           function validar(args: Record<string, unknown>, schema: Schema): string[] {
             return []; // completa
           }

           console.log(validar({ sku: "REF-01", cantidad: 3 }, schema));
           console.log(validar({ sku: "REF-01" }, schema));
           console.log(validar({ sku: 7, cantidad: "tres" }, schema));
           """,
           """
           type Schema = { required: string[]; properties: Record<string, { type: "string" | "number" }> };
           const schema: Schema = {
             required: ["sku", "cantidad"],
             properties: { sku: { type: "string" }, cantidad: { type: "number" } },
           };

           function validar(args: Record<string, unknown>, schema: Schema): string[] {
             const errores: string[] = [];
             for (const campo of schema.required) {
               if (!(campo in args)) errores.push(`falta ${campo}`);
             }
             for (const [campo, def] of Object.entries(schema.properties)) {
               if (campo in args && typeof args[campo] !== def.type) errores.push(`${campo} debe ser ${def.type}`);
             }
             return errores;
           }

           console.log(validar({ sku: "REF-01", cantidad: 3 }, schema));
           console.log(validar({ sku: "REF-01" }, schema));
           console.log(validar({ sku: 7, cantidad: "tres" }, schema));
           """,
           ["Dos pasadas: primero los required, luego los tipos de los que sí vinieron.", "campo in args comprueba presencia; typeof args[campo] !== def.type comprueba el tipo.", "Recorre Object.entries(schema.properties) para la segunda pasada."]),
        quiz("w15-q1", "Publicas tu servidor MCP por HTTP para que el equipo del cliente lo use. ¿Dónde se valida la autenticación?",
             ["En el servidor, en cada petición (por ejemplo, un token Bearer o OAuth), antes de listar o ejecutar herramientas",
              "En el cliente, ocultando la URL del servidor",
              "En el modelo, con una instrucción en el prompt de sistema",
              "No hace falta: MCP es de solo lectura"], 0,
             "Todo lo que llega por red es no confiable hasta que el servidor lo verifique. Y las herramientas que escriben datos necesitan además permisos por usuario."),
    ],
}

# ───────────────────────── Semana 16 · Consolidación ─────────────────────────
LESSONS[16] = {
    "theory": [
        "Autenticación (¿quién eres?) ≠ autorización (¿qué puedes hacer?). Ambas se resuelven en el servidor.",
        "Un middleware revisa la petición antes de la ruta: si falta o no vale el token, responde 401 y la ruta nunca corre.",
        "En la interfaz, cada llamada tiene tres estados: cargando, éxito y error. El usuario ve un mensaje claro; el detalle técnico va al log.",
        "Vercel: cada push crea un despliegue de vista previa y main va a producción; las variables de entorno se configuran por ambiente en el panel, no en el repositorio.",
        "Criterio de salida de la fase: una pantalla nueva que llame a un endpoint nuevo, sin tutorial, en una tarde.",
    ],
    "items": [
        ts("w16-e1", "Completa conAuth(handler): si el header Authorization no es 'Bearer <token válido>', responde 401 {\"error\":\"no autorizado\"} sin llamar al handler; si es válido, delega. El código de prueba imprime status y cuerpo.",
           """
           const TOKENS_VALIDOS = new Set(["tok_rene", "tok_cliente"]);
           type Handler = (req: Request) => Promise<Response>;

           const ventas: Handler = async () => new Response(JSON.stringify({ total: 3826 }), { status: 200 });

           function conAuth(handler: Handler): Handler {
             return handler; // completa
           }

           const protegido = conAuth(ventas);
           for (const auth of ["Bearer tok_rene", "Bearer otro", ""]) {
             const res = await protegido(new Request("http://localhost/api/ventas", { headers: auth ? { Authorization: auth } : {} }));
             console.log(res.status, await res.text());
           }
           """,
           """
           const TOKENS_VALIDOS = new Set(["tok_rene", "tok_cliente"]);
           type Handler = (req: Request) => Promise<Response>;

           const ventas: Handler = async () => new Response(JSON.stringify({ total: 3826 }), { status: 200 });

           function conAuth(handler: Handler): Handler {
             return async (req: Request) => {
               const auth = req.headers.get("Authorization") ?? "";
               const token = auth.startsWith("Bearer ") ? auth.slice(7) : "";
               if (!TOKENS_VALIDOS.has(token)) {
                 return new Response(JSON.stringify({ error: "no autorizado" }), { status: 401 });
               }
               return handler(req);
             };
           }

           const protegido = conAuth(ventas);
           for (const auth of ["Bearer tok_rene", "Bearer otro", ""]) {
             const res = await protegido(new Request("http://localhost/api/ventas", { headers: auth ? { Authorization: auth } : {} }));
             console.log(res.status, await res.text());
           }
           """,
           ["conAuth recibe una función y retorna OTRA función que primero revisa y luego delega (un decorador).", "req.headers.get(\"Authorization\") ?? \"\"; si empieza con \"Bearer \", el token es lo que sigue (slice(7)).", "Si !TOKENS_VALIDOS.has(token) → 401; si no → return handler(req)."]),
        quiz("w16-q1", "La llamada al agente falla con un timeout. ¿Qué debería ver el usuario en el chat?",
             ["\"No pude obtener la respuesta, inténtalo de nuevo\" con un botón de reintento; el error técnico va al log con su traza",
              "El stack trace completo, para que pueda reportarlo",
              "Nada: la burbuja queda cargando indefinidamente",
              "Una alerta del navegador con el código de estado"], 0,
             "Mensaje claro y accionable para el usuario; detalle técnico para ti. Mostrar el stack trace confunde al usuario y puede filtrar información interna."),
        quiz("w16-q2", "Vas a publicar el chat en Vercel. ¿Dónde pones la URL y el token del agente de Python?",
             ["En las variables de entorno del proyecto en Vercel, separadas por ambiente (Preview y Production)",
              "En un archivo config.ts versionado",
              "En el README para que el equipo las encuentre",
              "En localStorage del navegador"], 0,
             "Cada ambiente tiene sus valores y ninguno vive en git. Así una vista previa no toca datos de producción."),
        case("ts", "w16-cs", "Endpoint nuevo en una tarde",
             "El cliente pide en la reunión del lunes una pantalla de \"productos más vendidos\". Tú haces la parte de servidor: GET /api/top-productos?n=3.",
             "Implementa GET(req): agrupa VENTAS por producto sumando unidades, ordena de mayor a menor (empate: nombre alfabético) y devuelve los primeros n (por defecto 3). Si n no es un entero entre 1 y 10, responde 400 {\"error\":\"n inválido\"}. El código de prueba imprime status y cuerpo.",
             """
             const VENTAS = [
               { producto: "Licuadora", unidades: 10 }, { producto: "Refrigeradora", unidades: 3 },
               { producto: "Licuadora", unidades: 6 }, { producto: "Televisor 55", unidades: 4 },
               { producto: "Refrigeradora", unidades: 2 }, { producto: "Ventilador", unidades: 5 },
             ];

             async function GET(req: Request): Promise<Response> {
               return new Response("completa", { status: 500 });
             }

             for (const q of ["", "?n=2", "?n=0", "?n=abc"]) {
               const res = await GET(new Request("http://localhost/api/top-productos" + q));
               console.log(res.status, await res.text());
             }
             """,
             """
             const VENTAS = [
               { producto: "Licuadora", unidades: 10 }, { producto: "Refrigeradora", unidades: 3 },
               { producto: "Licuadora", unidades: 6 }, { producto: "Televisor 55", unidades: 4 },
               { producto: "Refrigeradora", unidades: 2 }, { producto: "Ventilador", unidades: 5 },
             ];

             async function GET(req: Request): Promise<Response> {
               const n = Number(new URL(req.url).searchParams.get("n") ?? 3);
               if (!Number.isInteger(n) || n < 1 || n > 10) {
                 return new Response(JSON.stringify({ error: "n inválido" }), { status: 400 });
               }
               const totales = new Map<string, number>();
               for (const v of VENTAS) totales.set(v.producto, (totales.get(v.producto) ?? 0) + v.unidades);
               const top = [...totales]
                 .map(([producto, unidades]) => ({ producto, unidades }))
                 .sort((a, b) => b.unidades - a.unidades || a.producto.localeCompare(b.producto))
                 .slice(0, n);
               return new Response(JSON.stringify(top), { status: 200 });
             }

             for (const q of ["", "?n=2", "?n=0", "?n=abc"]) {
               const res = await GET(new Request("http://localhost/api/top-productos" + q));
               console.log(res.status, await res.text());
             }
             """,
             ["Tres pasos: validar n, agrupar con un Map y ordenar.", "Number(searchParams.get(\"n\") ?? 3) y Number.isInteger(n) para validar; Number(\"abc\") es NaN.", "sort((a, b) => b.unidades - a.unidades || a.producto.localeCompare(b.producto)).slice(0, n)"]),
    ],
}
