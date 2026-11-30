"""Fundamentos · Semanas 9 a 16: JavaScript, TypeScript, Node, React y Next.js desde cero."""
from helpers import fx, scenario, lesson, quiz, take

WEEKS = {}

# ═════════════════════════ SEMANA 9 · JavaScript moderno vía TypeScript ═════════════════════════
WEEKS[9] = {
    "lessons": [
        lesson("JavaScript para quien sabe Python", 40, [
            ("Mismo modelo mental, otra ortografía", """
             JavaScript y Python se parecen más de lo que parece: ambos son dinámicos, tienen funciones de primera clase, listas (arrays) y diccionarios (objetos), y un recolector de basura. Cambia la **ortografía**: bloques con `{ }` en vez de indentación, `;` al final de las sentencias (opcional, pero úsalo) y variables declaradas con `const` (no se reasigna) o `let` (sí). Nunca uses `var`.

             TypeScript es JavaScript + anotaciones de tipo (`const total: number = 0`). Todo JavaScript válido es TypeScript válido; los tipos se borran antes de ejecutar."""),
            ("Los tipos primitivos", """
             Hay un solo tipo numérico, `number` (siempre decimal de 64 bits: `7 / 2` da `3.5`, y `0.1 + 0.2` no da exacto, igual que en Python). Texto es `string`, con comillas simples, dobles o backticks; con backticks hay interpolación: `` `Total: ${total}` ``. Booleanos `true`/`false` en minúsculas.

             Y la rareza: hay **dos** "nada". `null` es "vacío a propósito" (como `None`) y `undefined` es "nunca se asignó" (lo que devuelve leer una propiedad que no existe, en vez de un `KeyError`)."""),
            ("Igualdad y verdad", """
             Usa siempre `===` y `!==`: comparan valor y tipo. `==` convierte tipos antes de comparar y produce sorpresas.

             Ojo con la "verdad": en Python una lista vacía es falsa; en JavaScript `[]` y `{}` son **verdaderos**. Los únicos falsos son `false`, `0`, `""`, `null`, `undefined` y `NaN`. Para preguntar si un array está vacío: `xs.length === 0`."""),
        ], [
            take("w09-q1"),
            fx("ts", "w09-e4", "Tus primeras líneas de TS: declara las constantes con su tipo, arma el mensaje con un template literal e imprime también typeof de cada valor.",
               """
               const tienda: string = "CUE-CENTRO";
               const unidades: number = 12;
               const activa: boolean = true;
               ⟦console.log(`${tienda} tiene ${unidades} unidades (activa: ${activa})`);
               console.log(typeof tienda, typeof unidades, typeof activa);⟧
               """,
               ["Los template literals van entre backticks (`) y usan ${...} para insertar valores.", "typeof valor devuelve el nombre del tipo como texto.", "console.log(`${tienda} tiene ${unidades} unidades (activa: ${activa})`); y luego console.log(typeof tienda, typeof unidades, typeof activa);"]),
            quiz("w09-q2", "¿Qué imprime este código?",
                 ["hay pedidos", "no hay pedidos", "Error: no se puede usar un array en un if", "undefined"], 0,
                 "En JavaScript un array vacío es verdadero (es un objeto). En Python `if []:` sería falso. La forma correcta: `if (pedidos.length > 0)`.",
                 snippet="""
                 const pedidos: string[] = [];
                 if (pedidos) {
                   console.log("hay pedidos");
                 } else {
                   console.log("no hay pedidos");
                 }
                 """, lang="typescript"),
            fx("ts", "w09-e5", "Leer una propiedad que no existe no lanza error: devuelve undefined. Usa ?? para dar un valor por defecto: imprime el stock de cada SKU o 0 si no existe.",
               """
               const stock: Record<string, number> = { "REF-01": 12, "LIC-02": 0 };
               for (const sku of ["REF-01", "LIC-02", "TV-99"]) {
                 ⟦console.log(sku, stock[sku] ?? 0);⟧
               }
               """,
               ["stock['TV-99'] es undefined (en Python sería KeyError).", "a ?? b devuelve b solo si a es null o undefined; con 0 se queda con 0 (|| no lo haría).", "console.log(sku, stock[sku] ?? 0);"]),
            take("w09-e1"),
        ], bridge=("TypeScript", [
            ("x = 5", "const x = 5; · let y = 5;", "const no se reasigna"),
            ("f'Total: {t}'", "`Total: ${t}`", "Backticks"),
            ("None", "null · undefined", "Dos formas de 'nada'"),
            ("==", "===", "Nunca uses =="),
            ("if not xs:", "if (xs.length === 0)", "[] es verdadero en JS"),
            ("d.get(k, 0)", "d[k] ?? 0", "Sin KeyError: devuelve undefined"),
            ("print(a, b)", "console.log(a, b)", ""),
        ]), example={"lang": "typescript", "code": """
            const ventas: number[] = [120.5, 80, 45];
            let total = 0;
            for (const v of ventas) {
              total += v;
            }
            console.log(`Total: ${total.toFixed(2)}`);
            """, "notes": [
            ("1", "Array de números: number[] es list[float]."),
            ("2", "let porque se reasigna; el tipo number se infiere del 0."),
            ("3", "for...of recorre valores (como for v in ventas). for...in recorre claves: evítalo con arrays."),
            ("6", "toFixed(2) devuelve un string con 2 decimales."),
        ]}),
        lesson("Arrays, objetos y funciones", 40, [
            ("Funciones flecha", """
             `const doble = (x: number): number => x * 2;` es una función, como `lambda` pero sin límites: puede tener un bloque `{ ... return ...; }`. Las funciones son valores: se pasan como argumento, igual que en Python. Los parámetros pueden tener defaults: `(precio: number, iva = 0.12) => ...`."""),
            ("map, filter y reduce", """
             No hay list comprehensions. Lo equivalente son métodos encadenados del array: `xs.map(f)` transforma cada elemento, `xs.filter(f)` se queda con los que cumplen, `xs.reduce((acc, x) => acc + x, 0)` acumula, `xs.find(f)` devuelve el primero que cumple, `xs.some(f)` / `xs.every(f)` preguntan si alguno / todos cumplen. Se leen de izquierda a derecha, como una tubería."""),
            ("Objetos, desestructuración y spread", """
             Un objeto `{ sku: "REF-01", stock: 12 }` es como un dict con claves texto, y se accede con punto: `p.stock`. **Desestructurar** saca campos en variables: `const { sku, stock } = p;`. El **spread** copia: `{ ...p, stock: 10 }` es un objeto nuevo con todo lo de `p` y `stock` cambiado; `[...xs, nuevo]` es un array nuevo. Esa forma de "actualizar copiando" es la base de React."""),
        ], [
            fx("ts", "w09-e6", "Traduce esta comprensión de Python a TS con filter + map: [round(v['monto'] * 1.12, 2) for v in ventas if v['ciudad'] == 'Cuenca']. Imprime el array y luego la suma con reduce.",
               """
               const ventas = [
                 { ciudad: "Cuenca", monto: 100 }, { ciudad: "Quito", monto: 50 }, { ciudad: "Cuenca", monto: 25.5 },
               ];
               ⟦const conIva = ventas
                 .filter(v => v.ciudad === "Cuenca")
                 .map(v => Math.round(v.monto * 1.12 * 100) / 100);
               console.log(conIva);
               console.log(conIva.reduce((acc, x) => acc + x, 0));⟧
               """,
               ["El if de la comprensión es un filter; la expresión del principio es un map.", "Redondear a 2 decimales: Math.round(x * 100) / 100 (no hay round(x, 2)).", "reduce((acc, x) => acc + x, 0): el 0 es el valor inicial del acumulador."]),
            fx("ts", "w09-e7", "Sin mutar el original: crea actualizado con el stock en 10 usando spread, saca sku y stock con desestructuración e imprime ambos objetos y las dos variables.",
               """
               const producto = { sku: "REF-01", nombre: "Refrigeradora", stock: 12 };
               ⟦const actualizado = { ...producto, stock: 10 };
               const { sku, stock } = actualizado;
               console.log(producto);
               console.log(actualizado);
               console.log(sku, stock);⟧
               """,
               ["{ ...producto, stock: 10 } copia todo y sobrescribe stock: el orden importa.", "const { sku, stock } = actualizado; crea dos variables con esos nombres.", "Imprime producto (sin cambios), actualizado y luego sku y stock."]),
            take("w09-e2"),
        ]),
        lesson("Asincronía en JavaScript", 35, [
            ("Un solo hilo y un event loop que siempre está", """
             JavaScript corre en **un solo hilo** con un event loop, igual que asyncio, pero con una diferencia: el loop **siempre está corriendo** (en el navegador y en Node). No hay `asyncio.run`: puedes usar `await` y las tareas se intercalan solas.

             Por eso un bucle infinito congela una página entera: ocupa el único hilo y el loop nunca puede atender un clic."""),
            ("Promesas", """
             Una **Promise** es un valor que estará disponible después: un pedido a la cocina con su número de turno. Puede **resolverse** (con un valor) o **rechazarse** (con un error). `await promesa` espera el valor dentro de una función `async`; un rechazo se convierte en excepción que atrapas con `try/catch`.

             Antes de async/await se usaban callbacks (funciones que se llaman al terminar). Muchas librerías viejas aún los usan; envolverlos en una Promise es una habilidad básica."""),
            ("El orden de ejecución", """
             Primero corre todo el código **síncrono**. Después, las continuaciones de promesas ya resueltas (**microtareas**: `.then`, lo que sigue a un `await`). Después, los **temporizadores** (`setTimeout`). Entender este orden explica casi todos los "¿por qué esto se imprimió antes?"."""),
        ], [
            take("w09-e3"),
            quiz("w09-q3", "¿En qué orden se imprime?",
                 ["A, D, C, B", "A, B, C, D", "A, C, B, D", "A, D, B, C"], 0,
                 "Primero lo síncrono (A, D). Luego las microtareas (el .then de la promesa ya resuelta: C). Al final los temporizadores, aunque sean de 0 ms (B).",
                 snippet="""
                 console.log("A");
                 setTimeout(() => console.log("B"), 0);
                 Promise.resolve().then(() => console.log("C"));
                 console.log("D");
                 """, lang="typescript"),
            fx("ts", "w09-e8", "Esta librería vieja usa callbacks. Envuélvela en una Promise para poder usar await: completa leerStock(sku) con new Promise((resolve, reject) => ...), resolviendo con el stock o rechazando con el error.",
               """
               // API antigua: llama a cb(error, valor) cuando termina
               function leerStockViejo(sku: string, cb: (err: Error | null, valor?: number) => void) {
                 setTimeout(() => (sku === "REF-01" ? cb(null, 12) : cb(new Error(`sin datos de ${sku}`))), 5);
               }

               function leerStock(sku: string): Promise<number> {
                 ⟦return new Promise((resolve, reject) => {
                   leerStockViejo(sku, (err, valor) => (err ? reject(err) : resolve(valor!)));
                 });⟧
               }

               console.log(await leerStock("REF-01"));
               try {
                 await leerStock("TV-99");
               } catch (e) {
                 console.log("Error:", (e as Error).message);
               }
               """,
               ["new Promise recibe una función con dos parámetros: resolve (éxito) y reject (error).", "Dentro, llama a la función vieja y en su callback decide: si hay err → reject(err), si no → resolve(valor).", "return new Promise((resolve, reject) => { leerStockViejo(sku, (err, valor) => (err ? reject(err) : resolve(valor!))); });"]),
        ]),
        lesson("Node, npm y módulos", 20, [
            ("Node: JavaScript fuera del navegador", """
             **Node** es el motor V8 de Chrome empaquetado para correr en un servidor o en tu terminal, con acceso a archivos y red. `npm` es su pip: `package.json` es su `pyproject.toml` (dependencias y **scripts** como `npm run dev`), `package-lock.json` es su `uv.lock` y `node_modules/` es su `.venv` (nunca va a git). `npx tsx archivo.ts` ejecuta TypeScript directo."""),
            ("Módulos", """
             Cada archivo es un módulo. Lo que quieres compartir se marca con `export` (`export function limpiar(...)`) y se trae con `import { limpiar } from "./limpieza"`. Un archivo puede tener un `export default`, que se importa sin llaves. Es el `from limpieza import limpiar` de Python, con la diferencia de que todo es privado salvo lo que exportas."""),
        ], [
            quiz("w09-q4", "Clonas un proyecto Node del cliente. ¿Qué haces para correrlo?",
                 ["npm install (lee package.json y package-lock.json y crea node_modules) y luego el script que indique el README, por ejemplo npm run dev",
                  "Copiar node_modules desde el computador de otro desarrollador",
                  "pip install -r package.json",
                  "Ejecutar node package.json"], 0,
                 "Igual que uv sync: el lockfile permite reconstruir exactamente las mismas dependencias. node_modules se regenera, no se comparte."),
            quiz("w09-q5", "limpieza.ts tiene `export function limpiarMonto(...)` y `export default function validar(...)`. ¿Qué import es correcto?",
                 ["import validar, { limpiarMonto } from \"./limpieza\";", "import { validar, limpiarMonto } from \"./limpieza\";", "from limpieza import validar, limpiarMonto", "const validar = require(limpieza).default.limpiarMonto;"], 0,
                 "El export default se importa sin llaves (con el nombre que quieras); los exports con nombre, entre llaves y con su nombre exacto."),
        ]),
    ],
    "scenario": scenario("ts", "w09-sc", "El resumen en la terminal",
        {"de": "Carla Vélez", "rol": "Gerente de Operaciones · ElectroAustro", "canal": "WhatsApp",
         "mensaje": "Lo de Bash me sirvió, pero quiero que Diego lo pueda correr y que salga en JSON para meterlo a otro sistema. Mismo export de siempre, con punto y coma.",
         "criterios": ["Excluir facturas ANULADA", "Por tienda: total con 2 decimales (número) y cantidad de facturas", "Ordenado por total de mayor a menor", "Imprimir con console.log(JSON.stringify(resumen))"]},
        "Escribe la herramienta en TypeScript sobre el texto del export.",
        """
        const exportSiga = `factura;fecha;tienda;estado;monto
        F-1001;2026-11-02;CUE-CENTRO;PAGADA;2699.97
        F-1002;2026-11-03;UIO-NORTE;PAGADA;795.00
        F-1003;2026-11-05;CUE-CENTRO;ANULADA;477.00
        F-1004;2026-11-09;MCH-PLAZA;PAGADA;2596.00
        F-1005;2026-11-12;UIO-NORTE;PAGADA;1799.98
        F-1008;2026-11-22;CUE-CENTRO;PAGADA;899.99`;

        type Resumen = { tienda: string; total: number; facturas: number };
        ⟦const porTienda = new Map<string, Resumen>();
        for (const linea of exportSiga.trim().split("\\n").slice(1)) {
          const [, , tienda, estado, monto] = linea.split(";");
          if (estado === "ANULADA") continue;
          const r = porTienda.get(tienda) ?? { tienda, total: 0, facturas: 0 };
          porTienda.set(tienda, { ...r, total: r.total + Number(monto), facturas: r.facturas + 1 });
        }
        const resumen = [...porTienda.values()]
          .map(r => ({ ...r, total: Math.round(r.total * 100) / 100 }))
          .sort((a, b) => b.total - a.total);
        console.log(JSON.stringify(resumen));⟧
        """,
        ["Parte por líneas, salta el encabezado con slice(1) y parte cada línea por ';' con desestructuración.", "Un Map<string, Resumen> acumula por tienda; continue salta las anuladas.", "Convierte el Map a array con [...porTienda.values()], redondea con Math.round(x * 100) / 100 y ordena con sort((a, b) => b.total - a.total)."]),
}

# ═════════════════════════ SEMANA 10 · El sistema de tipos ═════════════════════════
WEEKS[10] = {
    "lessons": [
        lesson("Qué es un tipo (y qué no)", 35, [
            ("Un tipo describe una forma", """
             En TypeScript un tipo describe la **forma** de un valor: `type Factura = { numero: string; total: number; cliente?: string }`. El `?` marca un campo opcional; `readonly` uno que no se puede reasignar. `interface` hace casi lo mismo que `type` para objetos; elige uno y sé consistente.

             El tipado es **estructural**: si un objeto tiene los campos que pide el tipo, sirve, aunque nunca lo hayas declarado como `Factura`. Es el `Protocol` de Python aplicado a todo."""),
            ("Inferencia", """
             No hace falta anotar todo: `const total = 0` ya es `number`, y `[1, 2].map(x => x * 2)` ya es `number[]`. Anota los **bordes**: parámetros de funciones, retornos públicos y datos que vienen de afuera. Lo de adentro, deja que TypeScript lo infiera."""),
            ("any y unknown", """
             `any` apaga el chequeo: con `any` TypeScript deja de ayudarte y los errores vuelven a aparecer en ejecución. `unknown` es el tipo honesto para datos externos: "no sé qué es", y TypeScript te **obliga a comprobarlo** antes de usarlo. Regla: lo que llega de `JSON.parse`, de un formulario o de una API es `unknown` hasta que lo valides."""),
        ], [
            quiz("w10-q3", "¿Compila esta llamada?",
                 ["Sí: el objeto tiene numero y total del tipo correcto; el campo extra de una variable no molesta (tipado estructural)",
                  "No: venta no fue declarada como Factura",
                  "No: falta el campo cliente",
                  "Solo si se usa `as Factura`"], 0,
                 "TypeScript compara formas, no nombres. cliente es opcional (?), y un objeto que ya existía en una variable puede tener campos extra. (Si escribes el objeto literal directo en la llamada con un campo desconocido, sí avisa: ahí suele ser un error de tipeo.)",
                 snippet="""
                 type Factura = { numero: string; total: number; cliente?: string };
                 function registrar(f: Factura) { /* ... */ }

                 const venta = { numero: "F-1001", total: 899.99, tienda: "CUE-CENTRO" };
                 registrar(venta);
                 """, lang="typescript"),
            fx("ts", "w10-e4", "Define el tipo Factura (numero: string, total: number, cliente opcional con nombre y email opcional) y escribe contacto(f: Factura): string que devuelva el email del cliente o 'sin correo'. Usa ?. y ??.",
               """
               ⟦type Factura = { numero: string; total: number; cliente?: { nombre: string; email?: string } };

               function contacto(f: Factura): string {
                 return f.cliente?.email ?? "sin correo";
               }⟧

               const facturas: Factura[] = [
                 { numero: "F-1", total: 100, cliente: { nombre: "Ana", email: "ana@mail.com" } },
                 { numero: "F-2", total: 80, cliente: { nombre: "Luis" } },
                 { numero: "F-3", total: 50 },
               ];
               for (const f of facturas) console.log(f.numero, contacto(f));
               """,
               ["Los campos opcionales llevan ? en el tipo: cliente?: { ... }.", "a?.b devuelve undefined si a no existe, en vez de lanzar error; ?? pone el valor por defecto.", "return f.cliente?.email ?? \"sin correo\";"]),
        ]),
        lesson("Uniones y narrowing", 30, [
            ("Un valor que puede ser varias cosas", """
             `type Estado = "PAGADA" | "ANULADA" | "PENDIENTE"` es una **unión de literales**: solo esos tres textos son válidos, y el editor te los autocompleta. Es el reemplazo idiomático de los enums.

             Con objetos, una unión con un campo común que distingue las variantes (`tipo`, `ok`, `kind`) es una **unión discriminada**, la forma estándar de modelar resultados y eventos."""),
            ("Narrowing: TypeScript sigue tu lógica", """
             Dentro de `if (r.ok)`, TypeScript **angosta** el tipo y sabe que `r.valor` existe. Lo mismo con `typeof x === "string"`, `"campo" in obj` o un `switch` sobre el discriminante. Y si en un `switch` asignas el caso restante a una variable de tipo `never`, TypeScript te avisa cuando alguien agrega una variante nueva y olvidaste manejarla."""),
        ], [
            take("w10-e1"),
            fx("ts", "w10-e5", "Completa etiqueta(e: Estado) con un switch que cubra los tres estados ('Pagada ✔', 'Anulada ✘', 'Pendiente …'). El default asigna a never: si mañana se agrega un estado, TypeScript marcará el error.",
               """
               type Estado = "PAGADA" | "ANULADA" | "PENDIENTE";

               function etiqueta(e: Estado): string {
                 switch (e) {
                   ⟦case "PAGADA": return "Pagada ✔";
                   case "ANULADA": return "Anulada ✘";
                   case "PENDIENTE": return "Pendiente …";⟧
                   default: {
                     const imposible: never = e;
                     return imposible;
                   }
                 }
               }

               const estados: Estado[] = ["PAGADA", "PENDIENTE", "ANULADA"];
               console.log(estados.map(etiqueta));
               """,
               ["Un case por cada literal de la unión, cada uno con su return.", "case \"PAGADA\": return \"Pagada ✔\";", "Cuando cubres todos los casos, en el default e es de tipo never."]),
        ]),
        lesson("Genéricos y tipos utilitarios", 30, [
            ("Funciones que sirven para cualquier tipo", """
             `function primero<T>(xs: T[]): T | undefined` funciona con arrays de cualquier cosa y **conserva el tipo**: `primero([1, 2])` es `number | undefined`, `primero(facturas)` es `Factura | undefined`. `T` es un parámetro de tipo, una variable que TypeScript rellena en cada llamada.

             `Array<T>`, `Promise<T>`, `Map<K, V>` y `Record<K, V>` son genéricos que ya usas."""),
            ("Transformar tipos", """
             Los tipos utilitarios crean tipos a partir de otros: `Partial<T>` (todo opcional, útil para un PATCH), `Pick<T, "a" | "b">` (solo esos campos), `Omit<T, "id">` (todos menos esos), `Readonly<T>`. Así defines un tipo una vez y derivas las variantes, en vez de copiarlo y que diverjan."""),
        ], [
            take("w10-e2"),
            take("w10-q1"),
            fx("ts", "w10-e6", "Escribe el genérico porId<T extends { id: number }>(xs: T[]): Map<number, T> que indexa una lista por su id. Úsalo con productos y con tiendas e imprime el nombre del producto 2 y de la tienda 1.",
               """
               ⟦function porId<T extends { id: number }>(xs: T[]): Map<number, T> {
                 return new Map(xs.map(x => [x.id, x]));
               }⟧

               const productos = [{ id: 1, nombre: "Refrigeradora" }, { id: 2, nombre: "Licuadora" }];
               const tiendas = [{ id: 1, nombre: "CUE-CENTRO", ciudad: "Cuenca" }];
               console.log(porId(productos).get(2)?.nombre);
               console.log(porId(tiendas).get(1)?.nombre);
               """,
               ["T extends { id: number } significa 'cualquier tipo, siempre que tenga id numérico'.", "new Map(pares) acepta un array de pares [clave, valor].", "return new Map(xs.map(x => [x.id, x]));"]),
        ]),
        lesson("Validar en ejecución y probar", 30, [
            ("Los tipos no existen en ejecución", """
             Los tipos se borran al compilar. Si el SIGA manda `"monto": "80"` (texto), TypeScript no puede saberlo: el dato llegó cuando el programa ya corría. Por eso los datos externos se **validan en ejecución**. **zod** es el Pydantic de TypeScript: defines un esquema una vez y obtienes a la vez la validación y el tipo."""),
            ("Tests con vitest", """
             vitest es el pytest de TypeScript: `test("nombre", () => { expect(resultado).toEqual(esperado); })`. `toEqual` compara contenido (como `==` entre dicts) y `toBe` identidad (como `is`). Un framework de tests no es magia: es una función que corre tus funciones, captura los errores y cuenta."""),
        ], [
            take("w10-e3"),
            take("w10-q2"),
            fx("ts", "w10-e7", "Construye un mini vitest: completa test(nombre, fn) para que ejecute fn, imprima '✓ nombre' si no lanza o '✗ nombre: mensaje' si lanza, y expectEqual(a, b) que lance Error('esperaba B, obtuve A') si JSON.stringify difiere.",
               """
               function expectEqual(obtenido: unknown, esperado: unknown) {
                 ⟦if (JSON.stringify(obtenido) !== JSON.stringify(esperado)) {
                   throw new Error(`esperaba ${JSON.stringify(esperado)}, obtuve ${JSON.stringify(obtenido)}`);
                 }⟧
               }

               function test(nombre: string, fn: () => void) {
                 ⟦try {
                   fn();
                   console.log(`✓ ${nombre}`);
                 } catch (e) {
                   console.log(`✗ ${nombre}: ${(e as Error).message}`);
                 }⟧
               }

               const limpiarMonto = (s: string) => Number(s.replace("$", "").replace(/\\./g, "").replace(",", "."));
               test("coma decimal", () => expectEqual(limpiarMonto("$1.450,75"), 1450.75));
               test("sin símbolo", () => expectEqual(limpiarMonto("12"), 12));
               test("objetos por contenido", () => expectEqual({ a: [1, 2] }, { a: [1, 2] }));
               test("detecta el error", () => expectEqual(limpiarMonto("80,5"), 80.05));
               """,
               ["expectEqual: compara las dos representaciones JSON y lanza un Error con mensaje útil si difieren.", "test: try { fn(); imprimir ✓ } catch (e) { imprimir ✗ con (e as Error).message }.", "throw new Error(`esperaba ${JSON.stringify(esperado)}, obtuve ${JSON.stringify(obtenido)}`)"]),
        ]),
    ],
    "scenario": scenario("ts", "w10-sc", "Portar el validador sin perder reglas",
        {"de": "Diego Ordóñez", "rol": "Jefe de TI · ElectroAustro", "canal": "Correo",
         "mensaje": "El equipo web es de TypeScript y quiere validar las filas en el navegador antes de enviarlas. Necesito que se comporte EXACTAMENTE igual que tu validador de Python, con los mismos mensajes.",
         "criterios": ["validarFila(x: unknown) devuelve una unión discriminada: { ok: true; fila } o { ok: false; errores: string[] }", "Errores posibles, en este orden: 'factura vacía', 'monto inválido' (no numérico o <= 0)", "Imprime, por cada entrada, 'OK F-1 120.5' o 'ERROR: <errores separados por ; >'"]},
        "Implementa validarFila e imprime el resultado de cada entrada.",
        """
        type Fila = { factura: string; monto: number };
        type Resultado = { ok: true; fila: Fila } | { ok: false; errores: string[] };

        function validarFila(x: unknown): Resultado {
          ⟦const o = (typeof x === "object" && x !== null ? x : {}) as Record<string, unknown>;
          const errores: string[] = [];
          const factura = typeof o.factura === "string" ? o.factura.trim() : "";
          if (!factura) errores.push("factura vacía");
          const monto = typeof o.monto === "number" ? o.monto : Number(o.monto);
          if (o.monto === undefined || o.monto === "" || Number.isNaN(monto) || monto <= 0) errores.push("monto inválido");
          return errores.length ? { ok: false, errores } : { ok: true, fila: { factura, monto } };⟧
        }

        const entradas: unknown[] = [{ factura: "F-1", monto: "120.5" }, { factura: " ", monto: -2 }, { factura: "F-3" }, "basura"];
        for (const e of entradas) {
          const r = validarFila(e);
          console.log(r.ok ? `OK ${r.fila.factura} ${r.fila.monto}` : `ERROR: ${r.errores.join("; ")}`);
        }
        """,
        ["Normaliza primero: si x no es un objeto, trátalo como {} y deja que las reglas fallen solas.", "El monto puede venir como texto ('120.5'): Number(...) lo convierte; NaN y <= 0 son inválidos, igual que un campo ausente.", "Al final: errores.length ? { ok: false, errores } : { ok: true, fila: { factura, monto } }."]),
}

# ═════════════════════════ SEMANA 11 · Backend en Node ═════════════════════════
WEEKS[11] = {
    "lessons": [
        lesson("Del request al response en Node", 35, [
            ("Hono, Express y el estándar web", """
             En Node, frameworks como **Hono** o **Express** hacen lo que FastAPI en Python: `app.get("/ventas", handler)` registra una ruta. Hono (y Next.js) usan las APIs **estándar** de la web: un handler recibe un `Request` y devuelve un `Response`, los mismos objetos que el navegador usa con `fetch`. Aprendes una vez y sirve en Node, en Cloudflare Workers, en Vercel y en el navegador."""),
            ("Middleware: funciones que envuelven funciones", """
             Un **middleware** es código que corre antes y/o después de tu handler: registrar la petición, revisar la autenticación, medir el tiempo, capturar errores. Es el mismo patrón que el decorador de la semana 3: una función que recibe un handler y devuelve otro handler que hace algo extra y luego delega."""),
        ], [
            take("w11-e1"),
            fx("ts", "w11-e3", "Escribe el middleware conLog(handler): ejecuta el handler, mide cuánto tardó con Date.now() e imprime 'MÉTODO ruta → estado'. Devuelve la misma respuesta. (No imprimas el tiempo: cambia en cada ejecución.)",
               """
               type Handler = (req: Request) => Promise<Response>;

               const ventas: Handler = async req => {
                 const url = new URL(req.url);
                 return url.searchParams.has("tienda")
                   ? new Response(JSON.stringify([{ total: 3599.96 }]), { status: 200 })
                   : new Response(JSON.stringify({ error: "falta tienda" }), { status: 400 });
               };

               function conLog(handler: Handler): Handler {
                 ⟦return async req => {
                   const inicio = Date.now();
                   const res = await handler(req);
                   const _ms = Date.now() - inicio;
                   console.log(`${req.method} ${new URL(req.url).pathname} → ${res.status}`);
                   return res;
                 };⟧
               }

               const app = conLog(ventas);
               await app(new Request("http://localhost/ventas?tienda=CUE-CENTRO"));
               await app(new Request("http://localhost/ventas"));
               """,
               ["conLog devuelve una función async nueva que recibe req.", "Adentro: guarda la hora, llama al handler original, imprime y devuelve la respuesta.", "console.log(`${req.method} ${new URL(req.url).pathname} → ${res.status}`)"]),
        ]),
        lesson("fetch y errores de red", 30, [
            ("fetch no lanza por un 500", """
             `fetch(url)` solo **rechaza** la promesa si no hubo respuesta (sin red, DNS, conexión cortada). Si el servidor responde 404 o 500, la promesa se **resuelve** normalmente: tienes que mirar `res.ok` (true para 2xx) o `res.status`. Olvidarlo produce errores confusos más adelante, como intentar leer JSON de una página de error."""),
            ("Reintentar solo lo que vale la pena", """
             Igual que en Python: 429 y 5xx son transitorios (reintenta con espera creciente); 4xx de validación no. En TypeScript la espera es `await new Promise(r => setTimeout(r, ms))`."""),
        ], [
            take("w11-e2"),
            take("w11-q1"),
            fx("ts", "w11-e4", "Completa conReintentos(url, fetcher, intentos): si la respuesta es 503 o 429, imprime 'intento N: estado, espero Xms' (X = 100 * 2^(N-1)) y reintenta; con cualquier otro estado, devuélvela. Si se agotan, lanza Error('sin respuesta tras N intentos'). Para no esperar de verdad, la espera usa 0 ms.",
               """
               let llamadas = 0;
               const fakeFetch = async (_url: string) => {
                 llamadas++;
                 return llamadas < 3 ? new Response("ocupado", { status: 503 }) : new Response('{"stock": 12}', { status: 200 });
               };
               const dormir = (_ms: number) => new Promise(r => setTimeout(r, 0));

               async function conReintentos(url: string, fetcher: typeof fakeFetch, intentos = 4): Promise<Response> {
                 ⟦for (let n = 1; n <= intentos; n++) {
                   const res = await fetcher(url);
                   if (res.status !== 503 && res.status !== 429) return res;
                   const espera = 100 * 2 ** (n - 1);
                   console.log(`intento ${n}: ${res.status}, espero ${espera}ms`);
                   await dormir(espera);
                 }
                 throw new Error(`sin respuesta tras ${intentos} intentos`);⟧
               }

               const res = await conReintentos("/stock/REF-01", fakeFetch);
               console.log(res.status, await res.json());
               """,
               ["Un for de 1 a intentos; si el estado no es transitorio, return res.", "La espera crece: 100 * 2 ** (n - 1) → 100, 200, 400...", "Después del for (se agotaron los intentos): throw new Error(`sin respuesta tras ${intentos} intentos`)."]),
        ]),
        lesson("Consumir la API de Python", 25, [
            ("Backend-for-frontend", """
             Tu app web no debería hablar directo con cinco sistemas. Un **BFF** (backend-for-frontend) es una capa delgada en TypeScript que llama a la API de Python, al ERP y a lo que haga falta, y le entrega a la interfaz **exactamente** la forma de datos que necesita. Ahí viven también los secretos, que nunca llegan al navegador."""),
            ("Convenciones que chocan", """
             Python usa `snake_case` (`total_ventas`) y JavaScript `camelCase` (`totalVentas`). El BFF es el lugar natural para traducir, en un solo punto, en vez de tener las dos convenciones mezcladas por toda la interfaz."""),
        ], [
            fx("ts", "w11-e5", "Completa camel(obj): convierte recursivamente las claves snake_case a camelCase en objetos y arrays anidados (los valores no se tocan). Imprime el resultado con JSON.stringify.",
               """
               const desdePython = { tienda_id: "CUE-CENTRO", total_ventas: 3599.96, ultimas_facturas: [{ numero_factura: "F-1008", monto_total: 899.99 }] };

               function camel(valor: unknown): unknown {
                 ⟦if (Array.isArray(valor)) return valor.map(camel);
                 if (valor && typeof valor === "object") {
                   return Object.fromEntries(
                     Object.entries(valor).map(([k, v]) => [k.replace(/_([a-z])/g, (_, c: string) => c.toUpperCase()), camel(v)]),
                   );
                 }
                 return valor;⟧
               }

               console.log(JSON.stringify(camel(desdePython)));
               """,
               ["Tres casos: array (convierte cada elemento), objeto (convierte claves y valores), y cualquier otra cosa (devuélvela igual).", "Object.entries(obj) da pares [clave, valor]; Object.fromEntries hace lo contrario.", "La clave: k.replace(/_([a-z])/g, (_, c) => c.toUpperCase())."]),
        ]),
    ],
    "scenario": scenario("ts", "w11-sc", "El tablero no puede caerse entero",
        {"de": "Diego Ordóñez", "rol": "Jefe de TI · ElectroAustro", "canal": "Correo",
         "mensaje": "El tablero de gerencia llama a tu BFF, que junta ventas (API de Python) y stock (SIGA). El SIGA se cae seguido en las noches por los respaldos. No quiero que el tablero muestre error completo solo porque falta el stock.",
         "criterios": ["GET /api/tablero llama a ventas y stock en paralelo (Promise.allSettled)", "Si ambos responden: 200 { ventas, stock, avisos: [] }", "Si falla uno: 200 con ese campo en null y avisos ['stock no disponible'] o ['ventas no disponible']", "Si fallan los dos: 502 { error: 'sin datos' }"]},
        "Implementa el handler del tablero con respuestas parciales.",
        """
        async function obtener(nombre: string, caido: boolean): Promise<unknown> {
          await new Promise(r => setTimeout(r, 5));
          if (caido) throw new Error(`${nombre} caído`);
          return nombre === "ventas" ? { total: 9016.95 } : { unidades: 412 };
        }

        async function tablero(caidos: string[]): Promise<Response> {
          ⟦const [v, s] = await Promise.allSettled([obtener("ventas", caidos.includes("ventas")), obtener("stock", caidos.includes("stock"))]);
          if (v.status === "rejected" && s.status === "rejected") {
            return new Response(JSON.stringify({ error: "sin datos" }), { status: 502 });
          }
          const avisos: string[] = [];
          if (v.status === "rejected") avisos.push("ventas no disponible");
          if (s.status === "rejected") avisos.push("stock no disponible");
          const cuerpo = {
            ventas: v.status === "fulfilled" ? v.value : null,
            stock: s.status === "fulfilled" ? s.value : null,
            avisos,
          };
          return new Response(JSON.stringify(cuerpo), { status: 200 });⟧
        }

        for (const caidos of [[], ["stock"], ["ventas", "stock"]]) {
          const res = await tablero(caidos);
          console.log(res.status, await res.text());
        }
        """,
        ["Promise.all fallaría entero si uno falla; Promise.allSettled te da el resultado de cada uno: { status: 'fulfilled', value } o { status: 'rejected', reason }.", "Primero el caso de los dos caídos (502); después arma avisos y el cuerpo con null donde falte.", "ventas: v.status === \"fulfilled\" ? v.value : null — y lo mismo para stock."]),
}

# ═════════════════════════ SEMANA 12 · React ═════════════════════════
WEEKS[12] = {
    "lessons": [
        lesson("UI = f(estado)", 40, [
            ("El problema que resuelve React", """
             Sin React, una interfaz se programa **imperativamente**: "cuando llegue el dato, busca el elemento, cámbiale el texto, agrega una fila, quita otra". Con veinte interacciones, eso se vuelve imposible de seguir.

             React propone lo contrario: describe **cómo debe verse la pantalla para un estado dado** y React se encarga de actualizar el navegador. La interfaz es una función del estado: `UI = f(estado)`. Cambias el estado; React vuelve a llamar la función y aplica solo las diferencias."""),
            ("Un componente es una función", """
             Un **componente** es una función que recibe **props** (sus parámetros) y devuelve la descripción de un pedazo de interfaz. `<Tarjeta tienda="CUE" total={3599} />` es solo una forma bonita de escribir `Tarjeta({ tienda: "CUE", total: 3599 })`.

             Ese HTML-dentro-de-JS se llama **JSX** y no es magia: se compila a llamadas a funciones que crean objetos ("un div con estos hijos"). En el ejercicio vas a construir esa idea a mano, con texto, para que no quede nada oscuro."""),
        ], [
            fx("ts", "w12-e3", "Construye el corazón de JSX a mano: h(tag, props, ...hijos) devuelve el HTML como texto (atributos en orden, hijos unidos). Tarjeta y Lista son componentes: funciones de props a texto. Imprime el resultado de Lista.",
               """
               type Props = Record<string, string | number>;

               function h(tag: string, props: Props, ...hijos: string[]): string {
                 ⟦const attrs = Object.entries(props).map(([k, v]) => ` ${k}="${v}"`).join("");
                 return `<${tag}${attrs}>${hijos.join("")}</${tag}>`;⟧
               }

               function Tarjeta({ tienda, total }: { tienda: string; total: number }): string {
                 return h("div", { class: "tarjeta" }, h("b", {}, tienda), ` $${total.toFixed(2)}`);
               }

               function Lista({ tiendas }: { tiendas: { tienda: string; total: number }[] }): string {
                 return h("section", { id: "ranking" }, ...tiendas.map(t => Tarjeta(t)));
               }

               console.log(Lista({ tiendas: [{ tienda: "CUE-CENTRO", total: 3599.96 }, { tienda: "MCH-PLAZA", total: 2596 }] }));
               """,
               ["Los atributos se convierten en texto ` clave=\"valor\"` y se concatenan.", "Object.entries(props).map(([k, v]) => ` ${k}=\"${v}\"`).join(\"\") arma los atributos.", "return `<${tag}${attrs}>${hijos.join(\"\")}</${tag}>`;"]),
            quiz("w12-q3", "En JSX escribes <Tarjeta tienda=\"CUE\" total={3599} />. ¿Qué recibe la función Tarjeta?",
                 ["Un objeto props: { tienda: \"CUE\", total: 3599 }", "Dos argumentos separados: \"CUE\" y 3599", "Un elemento del DOM ya creado", "Un string con el HTML"], 0,
                 "JSX se compila a una llamada que pasa todos los atributos en un solo objeto. Por eso se escribe function Tarjeta({ tienda, total }) con desestructuración."),
        ]),
        lesson("Estado e inmutabilidad", 35, [
            ("useState", """
             `const [ventas, setVentas] = useState<Venta[]>([])` crea un pedazo de estado que **sobrevive entre renders**. Para cambiarlo llamas `setVentas(nuevoValor)`: React guarda el valor y vuelve a ejecutar el componente. Asignar directamente (`ventas = ...`) o mutar (`ventas.push(...)`) no avisa a nadie."""),
            ("Por qué copiar en vez de mutar", """
             React decide si algo cambió comparando la **referencia** vieja con la nueva (¿es el mismo objeto?), porque comparar contenido completo en cada render sería lento. Si mutas el array, sigue siendo el mismo objeto y React cree que nada cambió. Por eso todo update crea una copia: `[...xs, nuevo]`, `xs.map(...)`, `xs.filter(...)`, `{...obj, campo}`.

             Cuando el estado tiene reglas, un **reducer** (estado, acción) → nuevo estado lo concentra en una función pura que se prueba sin navegador."""),
        ], [
            take("w12-q1"),
            take("w12-e2"),
            take("w12-e1"),
        ]),
        lesson("Efectos y formularios", 30, [
            ("useEffect: sincronizar con el mundo exterior", """
             Renderizar debe ser puro: calcular la interfaz, sin pedir datos ni escribir nada. Lo que toca el exterior (pedir datos a la API, suscribirse a eventos) va en `useEffect(() => { ... }, [dependencias])`, que corre **después** de renderizar y se repite cuando cambian las dependencias."""),
            ("Formularios controlados", """
             En un **input controlado**, el valor vive en el estado (`value={texto}`) y cada tecla llama `onChange` para actualizarlo. Al enviar, una función de validación pura recibe los valores y devuelve los errores por campo; la interfaz solo los muestra. Separar "validar" de "mostrar" es lo que permite probar la lógica sin un navegador."""),
        ], [
            take("w12-q2"),
            fx("ts", "w12-e4", "Validación del formulario de pedido: completa validar(f) que devuelve un objeto con un mensaje por campo inválido (vacío si todo está bien): sku obligatorio con formato AAA-00; cantidad entero entre 1 y 50; email opcional, pero si viene debe tener @.",
               """
               type Formulario = { sku: string; cantidad: string; email: string };

               function validar(f: Formulario): Record<string, string> {
                 const errores: Record<string, string> = {};
                 ⟦if (!/^[A-Z]{2,3}-\\d{2}$/.test(f.sku.trim())) errores.sku = "Usa el formato AAA-00";
                 const n = Number(f.cantidad);
                 if (!Number.isInteger(n) || n < 1 || n > 50) errores.cantidad = "Entre 1 y 50 unidades";
                 if (f.email && !f.email.includes("@")) errores.email = "Correo inválido";⟧
                 return errores;
               }

               console.log(validar({ sku: "REF-01", cantidad: "3", email: "" }));
               console.log(validar({ sku: "ref01", cantidad: "0", email: "paola" }));
               console.log(validar({ sku: "LIC-02", cantidad: "2.5", email: "paola@electroaustro.ec" }));
               """,
               ["Una regla por campo; cada una agrega su mensaje solo si falla.", "Formato con expresión regular: /^[A-Z]{2,3}-\\d{2}$/.test(...); cantidad con Number.isInteger.", "if (f.email && !f.email.includes(\"@\")) errores.email = \"Correo inválido\";"]),
        ]),
    ],
    "scenario": scenario("ts", "w12-sc", "La pantalla de inventario",
        {"de": "Paola Jara", "rol": "Jefa de tienda CUE-CENTRO · ElectroAustro", "canal": "Llamada",
         "mensaje": "En la pantalla de inventario quiero buscar por nombre, ver primero lo que tiene menos stock y que no me salgan 200 filas de golpe: de 3 en 3 está bien para probar.",
         "criterios": ["vista(estado, datos) es una función pura (no modifica datos)", "Filtra por texto en el nombre sin distinguir mayúsculas", "Ordena por stock ascendente (empate: nombre)", "Página de 3 elementos; devuelve { filas, pagina, totalPaginas }"]},
        "Escribe la función que calcula lo que se ve en pantalla.",
        """
        type Item = { nombre: string; stock: number };
        type Estado = { texto: string; pagina: number };
        const datos: Item[] = [
          { nombre: "Licuadora Oster", stock: 3 }, { nombre: "Licuadora Philips", stock: 0 }, { nombre: "Refrigeradora 420L", stock: 12 },
          { nombre: "Lavadora 18kg", stock: 3 }, { nombre: "Cocina 4Q", stock: 7 }, { nombre: "Licuadora Imaco", stock: 9 },
          { nombre: "Microondas", stock: 1 },
        ];

        function vista(estado: Estado, items: Item[]) {
          ⟦const filtrados = items
            .filter(i => i.nombre.toLowerCase().includes(estado.texto.toLowerCase()))
            .sort((a, b) => a.stock - b.stock || a.nombre.localeCompare(b.nombre));
          const totalPaginas = Math.max(1, Math.ceil(filtrados.length / 3));
          const pagina = Math.min(Math.max(1, estado.pagina), totalPaginas);
          return { filas: filtrados.slice((pagina - 1) * 3, pagina * 3).map(i => `${i.nombre} (${i.stock})`), pagina, totalPaginas };⟧
        }

        console.log(JSON.stringify(vista({ texto: "", pagina: 1 }, datos)));
        console.log(JSON.stringify(vista({ texto: "", pagina: 3 }, datos)));
        console.log(JSON.stringify(vista({ texto: "LICUA", pagina: 1 }, datos)));
        console.log(datos[0].nombre);
        """,
        ["filter devuelve un array nuevo, así que sort sobre ese resultado no toca datos.", "sort((a, b) => a.stock - b.stock || a.nombre.localeCompare(b.nombre)); totalPaginas = Math.ceil(n / 3) (mínimo 1).", "slice((pagina - 1) * 3, pagina * 3) toma la página; muestra cada fila como 'nombre (stock)'."]),
}

# ═════════════════════════ SEMANA 13 · Next.js ═════════════════════════
WEEKS[13] = {
    "lessons": [
        lesson("Servidor y cliente en la misma app", 35, [
            ("Dónde corre cada pedazo", """
             Next.js mezcla en un mismo proyecto código que corre en el **servidor** y código que corre en el **navegador**. Por defecto, los componentes del App Router son **Server Components**: se ejecutan en el servidor, pueden leer la base de datos y los secretos, y al navegador solo llega el HTML resultante (sin su código).

             Lo interactivo (estado, clics, efectos) necesita JavaScript en el navegador: esos archivos empiezan con `"use client"`. La regla práctica: servidor por defecto, cliente solo donde hay interacción, y lo más abajo posible en el árbol."""),
            ("La carpeta es la ruta", """
             En `app/`, cada carpeta es un segmento de la URL: `app/inventario/page.tsx` es la pantalla `/inventario`; `app/api/preguntar/route.ts` es el endpoint `/api/preguntar`. `[id]` en el nombre de una carpeta es un parámetro: `app/tiendas/[id]/page.tsx` atiende `/tiendas/CUE-CENTRO`."""),
        ], [
            take("w13-q1"),
            quiz("w13-q4", "¿En cuál de estos archivos puedes leer process.env.LLM_API_KEY sin exponerla?",
                 ["app/chat/page.tsx sin \"use client\" (Server Component) o en app/api/chat/route.ts",
                  "Un componente con \"use client\"",
                  "En cualquiera, Next.js oculta las variables",
                  "Solo en next.config.js"], 0,
                 "El código de servidor nunca viaja al navegador. Un Client Component sí: todo lo que use queda en el bundle. Por eso las llamadas al LLM van en route handlers, server actions o Server Components."),
            quiz("w13-q5", "¿Qué archivo atiende la URL /tiendas/CUE-CENTRO/ventas?",
                 ["app/tiendas/[id]/ventas/page.tsx", "app/tiendas/ventas/[id].tsx", "pages/tiendas-ventas.tsx", "app/[tiendas]/[id]/[ventas].tsx"], 0,
                 "Cada segmento de la URL es una carpeta; el segmento variable va entre corchetes, y la pantalla siempre se llama page.tsx."),
        ]),
        lesson("Route handlers", 25, [
            ("Endpoints dentro de la app", """
             Un `route.ts` exporta funciones con el nombre del método HTTP: `export async function GET(req: Request)`, `POST`, etc. Reciben un `Request` estándar y devuelven un `Response`: exactamente lo que practicaste en la semana 11. Son el BFF viviendo dentro de la app de Next.js."""),
        ], [
            take("w13-q2"),
            take("w13-e1"),
        ]),
        lesson("Server actions", 25, [
            ("Mutar sin escribir un endpoint", """
             Una **server action** es una función async marcada con `"use server"` que un formulario puede llamar directamente: `<form action={crearReclamo}>`. Next.js serializa el formulario, llama la función **en el servidor** y le pasa un `FormData`. Devuelve un objeto de estado (por ejemplo `{ ok, errores }`) que la interfaz muestra.

             Por dentro sigue siendo una petición HTTP; Next.js solo te ahorra la plomería. Valida igual que en cualquier endpoint: el formulario se puede manipular."""),
        ], [
            take("w13-q3"),
            fx("ts", "w13-e2", "Escribe la lógica de la server action crearReclamo(formData): lee 'factura' y 'motivo' del FormData; si la factura no empieza con 'F-' o el motivo tiene menos de 10 caracteres, devuelve { ok: false, errores: [...] }; si no, { ok: true, ticket: 'R-' + número de factura }.",
               """
               type Estado = { ok: true; ticket: string } | { ok: false; errores: string[] };

               async function crearReclamo(formData: FormData): Promise<Estado> {
                 ⟦const factura = String(formData.get("factura") ?? "").trim();
                 const motivo = String(formData.get("motivo") ?? "").trim();
                 const errores: string[] = [];
                 if (!factura.startsWith("F-")) errores.push("factura inválida");
                 if (motivo.length < 10) errores.push("describe el motivo (mínimo 10 caracteres)");
                 if (errores.length) return { ok: false, errores };
                 return { ok: true, ticket: "R-" + factura.slice(2) };⟧
               }

               for (const [factura, motivo] of [["F-1008", "Llegó con la puerta rayada"], ["1008", "rayada"]]) {
                 const fd = new FormData();
                 fd.set("factura", factura);
                 fd.set("motivo", motivo);
                 console.log(JSON.stringify(await crearReclamo(fd)));
               }
               """,
               ["formData.get(\"campo\") devuelve el valor o null: conviértelo a texto con String(... ?? \"\").", "Acumula errores; si hay alguno, devuelve { ok: false, errores }.", "El ticket: \"R-\" + factura.slice(2) (quita el 'F-')."]),
        ]),
    ],
    "scenario": scenario("ts", "w13-sc", "Preguntar al agente desde la web",
        {"de": "Andrés Calle", "rol": "Gerente General · ElectroAustro", "canal": "Correo",
         "mensaje": "Quiero que los gerentes de tienda puedan hacerle preguntas al agente desde una página web. Pero nada de que el navegador hable directo con su servidor de Python, Diego no quiere exponer esa URL.",
         "criterios": ["POST /api/preguntar valida { pregunta } (5 a 300 caracteres) → 400 si no", "Reenvía al agente con el token del servidor (header Authorization: Bearer <AGENTE_TOKEN>) y devuelve 200 { respuesta }", "Si el agente responde con error, 502 { error: 'el agente no está disponible' }", "El token no aparece en ninguna respuesta"]},
        "Implementa el route handler POST.",
        """
        const env = { AGENTE_URL: "http://agente.interno:8000", AGENTE_TOKEN: "tok_secreto" };

        // agente simulado: responde 500 si la pregunta menciona 'caída'
        async function fetchAgente(url: string, init: RequestInit): Promise<Response> {
          const auth = new Headers(init.headers).get("Authorization");
          const { pregunta } = JSON.parse(String(init.body));
          if (auth !== `Bearer ${env.AGENTE_TOKEN}`) return new Response("no autorizado", { status: 401 });
          if (pregunta.includes("caída")) return new Response("error", { status: 500 });
          return new Response(JSON.stringify({ respuesta: `(${url}) ${pregunta} → Cuenca lidera` }), { status: 200 });
        }

        async function POST(req: Request): Promise<Response> {
          ⟦const json = (data: unknown, status: number) => new Response(JSON.stringify(data), { status });
          const { pregunta } = (await req.json()) as { pregunta?: string };
          if (!pregunta || pregunta.length < 5 || pregunta.length > 300) return json({ error: "pregunta inválida" }, 400);
          const res = await fetchAgente(`${env.AGENTE_URL}/preguntar`, {
            method: "POST",
            headers: { Authorization: `Bearer ${env.AGENTE_TOKEN}`, "Content-Type": "application/json" },
            body: JSON.stringify({ pregunta }),
          });
          if (!res.ok) return json({ error: "el agente no está disponible" }, 502);
          const { respuesta } = (await res.json()) as { respuesta: string };
          return json({ respuesta }, 200);⟧
        }

        for (const pregunta of ["¿Qué tienda vende más?", "hola", "¿Hubo una caída de ventas?"]) {
          const res = await POST(new Request("http://localhost/api/preguntar", { method: "POST", body: JSON.stringify({ pregunta }) }));
          console.log(res.status, await res.text());
        }
        """,
        ["Valida primero; luego llama al agente con fetchAgente(url, { method, headers, body }).", "El token va en el header Authorization de la llamada al agente, nunca en la respuesta al navegador.", "Si !res.ok → 502; si no, saca respuesta del JSON y devuelve solo { respuesta }."]),
}

# ═════════════════════════ SEMANA 14 · Interfaces de IA ═════════════════════════
WEEKS[14] = {
    "lessons": [
        lesson("Streaming desde primeros principios", 35, [
            ("Respuestas que llegan por partes", """
             Una respuesta HTTP no tiene que llegar entera: el servidor puede enviar el cuerpo **por trozos** y el cliente leerlos a medida que llegan. Con un LLM es justo lo que quieres: mostrar las palabras mientras se generan.

             En JavaScript, un cuerpo en streaming es un `ReadableStream` de bytes. Lo lees con un **reader** en bucle (`await reader.read()` devuelve `{ done, value }`) y conviertes los bytes a texto con `TextDecoder`. Del lado del servidor, `TextEncoder` hace lo contrario."""),
            ("Generadores async", """
             `async function*` define un **generador asíncrono**: produce valores con `yield` a medida que están listos, y se consume con `for await`. Es la forma más legible de modelar "una secuencia que llega con el tiempo", sea un stream de tokens o eventos de un agente."""),
        ], [
            take("w14-e1"),
            fx("ts", "w14-e3", "Del lado del servidor y del cliente: crea un ReadableStream que emita los fragmentos como bytes (TextEncoder) y léelo con un reader y TextDecoder, imprimiendo cada trozo recibido entre corchetes y al final el texto completo.",
               """
               const fragmentos = ["Hay ", "12 ", "unidades ", "en CUE-CENTRO."];

               const stream = new ReadableStream<Uint8Array>({
                 start(controller) {
                   ⟦const enc = new TextEncoder();
                   for (const f of fragmentos) controller.enqueue(enc.encode(f));
                   controller.close();⟧
                 },
               });

               const reader = stream.getReader();
               const dec = new TextDecoder();
               let completo = "";
               ⟦while (true) {
                 const { done, value } = await reader.read();
                 if (done) break;
                 const trozo = dec.decode(value);
                 completo += trozo;
                 console.log(`[${trozo}]`);
               }⟧
               console.log(completo);
               """,
               ["El servidor: encola cada fragmento convertido a bytes con controller.enqueue(enc.encode(f)) y al final controller.close().", "El cliente: un while (true) con await reader.read(); si done, break.", "dec.decode(value) convierte los bytes de vuelta a texto."]),
        ]),
        lesson("Los eventos de un chat con herramientas", 35, [
            ("Un chat no es solo texto", """
             Un agente en streaming emite **eventos** de distintos tipos: fragmentos de texto, el inicio de una llamada a herramienta, su resultado, el fin. La interfaz mantiene una lista de mensajes y la va actualizando con cada evento: exactamente un reducer de la semana 12, alimentado por un stream.

             El **Vercel AI SDK** implementa esto (useChat en el cliente, streamText en el servidor). Entender el reducer por debajo te permite depurarlo cuando el cliente pide algo que el SDK no trae."""),
        ], [
            take("w14-e2"),
            take("w14-q1"),
            fx("ts", "w14-e4", "Completa aplicar(estado, evento), el reducer del chat: 'texto' agrega el delta al último mensaje del asistente (o crea uno si el último no es suyo); 'tool' agrega un mensaje {rol: 'herramienta', texto: '🔧 nombre…'}; 'resultado' reemplaza el '…' del último mensaje de herramienta por ' ✓'. Imprime cada mensaje al final.",
               """
               type Mensaje = { rol: "usuario" | "asistente" | "herramienta"; texto: string };
               type Evento = { tipo: "texto"; delta: string } | { tipo: "tool"; nombre: string } | { tipo: "resultado" };

               function aplicar(estado: Mensaje[], e: Evento): Mensaje[] {
                 ⟦const ultimo = estado[estado.length - 1];
                 switch (e.tipo) {
                   case "texto":
                     return ultimo?.rol === "asistente"
                       ? [...estado.slice(0, -1), { ...ultimo, texto: ultimo.texto + e.delta }]
                       : [...estado, { rol: "asistente", texto: e.delta }];
                   case "tool":
                     return [...estado, { rol: "herramienta", texto: `🔧 ${e.nombre}…` }];
                   case "resultado": {
                     const i = estado.map(m => m.rol).lastIndexOf("herramienta");
                     return estado.map((m, j) => (j === i ? { ...m, texto: m.texto.replace("…", " ✓") } : m));
                   }
                 }⟧
               }

               const eventos: Evento[] = [
                 { tipo: "texto", delta: "Déjame revisar. " }, { tipo: "tool", nombre: "stock_tienda" }, { tipo: "resultado" },
                 { tipo: "texto", delta: "Hay 3 " }, { tipo: "texto", delta: "en CUE-CENTRO." },
               ];
               const final = eventos.reduce(aplicar, [{ rol: "usuario", texto: "¿Stock de LIC-02?" } as Mensaje]);
               for (const m of final) console.log(`${m.rol}: ${m.texto}`);
               """,
               ["Es un reducer: nunca mutes estado; devuelve arrays nuevos con spread, slice y map.", "Para 'texto', mira si el último mensaje es del asistente: si sí, reemplázalo con el texto extendido; si no, agrega uno nuevo.", "Para 'resultado', ubica el último mensaje de herramienta con lastIndexOf sobre los roles y reemplaza '…' por ' ✓'."]),
        ]),
    ],
    "scenario": scenario("ts", "w14-sc", "\"No sé si está pensando o se colgó\"",
        {"de": "Paola Jara", "rol": "Jefa de tienda CUE-CENTRO · ElectroAustro", "canal": "Chat del piloto",
         "mensaje": "A veces escribo una pregunta y la pantalla se queda en blanco 10 segundos. No sé si está pensando o se colgó. ¿Puede mostrar qué está haciendo?",
         "criterios": ["Convierte el stream SSE del servidor en líneas de estado para la interfaz", "Por cada tool_start: '⏳ Consultando <descripcion>…'; por cada tool_end: '✔ <descripcion>' (usa DESCRIPCIONES)", "El texto final, unido, como 'Respuesta: ...'", "Si el stream trae un evento error: '⚠ <mensaje>' y no se imprime respuesta"]},
        "Procesa el stream de eventos y muestra el progreso.",
        """
        const DESCRIPCIONES: Record<string, string> = { stock_tienda: "stock de la tienda", en_transito: "pedidos en camino" };
        const sse = [
          'data: {"type":"tool_start","name":"stock_tienda"}',
          'data: {"type":"tool_end","name":"stock_tienda"}',
          'data: {"type":"tool_start","name":"en_transito"}',
          'data: {"type":"tool_end","name":"en_transito"}',
          'data: {"type":"text","delta":"Hay 3 en tienda "}',
          'data: {"type":"text","delta":"y llegan 20 el 9 de diciembre."}',
        ].join("\\n\\n");

        function progreso(stream: string): string[] {
          ⟦const lineas: string[] = [];
          let texto = "";
          for (const bloque of stream.split("\\n\\n")) {
            const e = JSON.parse(bloque.replace(/^data: /, ""));
            if (e.type === "tool_start") lineas.push(`⏳ Consultando ${DESCRIPCIONES[e.name] ?? e.name}…`);
            if (e.type === "tool_end") lineas.push(`✔ ${DESCRIPCIONES[e.name] ?? e.name}`);
            if (e.type === "text") texto += e.delta;
            if (e.type === "error") return [...lineas, `⚠ ${e.message}`];
          }
          return [...lineas, `Respuesta: ${texto}`];⟧
        }

        console.log(progreso(sse).join("\\n"));
        console.log("---");
        console.log(progreso(['data: {"type":"tool_start","name":"stock_tienda"}', 'data: {"type":"error","message":"El SIGA no responde"}'].join("\\n\\n")).join("\\n"));
        """,
        ["Parte por bloques (\\n\\n), quita el prefijo 'data: ' y haz JSON.parse.", "Según e.type agrega la línea correspondiente; acumula el texto de los 'text'.", "Ante un 'error', devuelve inmediatamente las líneas que llevas más '⚠ mensaje'."]),
}

# ═════════════════════════ SEMANA 15 · MCP en TypeScript ═════════════════════════
WEEKS[15] = {
    "lessons": [
        lesson("JSON-RPC desde cero", 35, [
            ("Un protocolo de mensajes", """
             MCP habla **JSON-RPC 2.0**, un protocolo mínimo: una **petición** es `{ jsonrpc: "2.0", id, method, params }` y espera una respuesta con el mismo `id` que trae `result` o `error`. Una **notificación** es igual pero **sin id**: no espera respuesta (por ejemplo, "el cliente terminó de inicializarse").

             Los errores tienen códigos estándar: `-32601` método no encontrado, `-32602` parámetros inválidos, `-32603` error interno. Con eso y dos métodos (`tools/list`, `tools/call`) ya tienes el corazón de un servidor MCP."""),
            ("Transporte", """
             Los mensajes viajan por **stdio** (el cliente lanza tu servidor como proceso y conversan por stdin/stdout, línea por línea: lo que viste en la semana 0) o por **HTTP**. El SDK oficial (`@modelcontextprotocol/sdk`) implementa ambos; tú registras herramientas con su esquema y su función."""),
        ], [
            take("w15-e1"),
            fx("ts", "w15-e3", "Un servidor stdio recibe líneas de JSON. Completa procesar(lineas): responde solo a las peticiones (con id) con { jsonrpc, id, result: 'ok:<method>' }, ignora las notificaciones (sin id) y, si una línea no es JSON válido, responde { jsonrpc, id: null, error: { code: -32700, message: 'parse error' } }.",
               """
               const entrada = [
                 '{"jsonrpc":"2.0","id":1,"method":"initialize"}',
                 '{"jsonrpc":"2.0","method":"notifications/initialized"}',
                 '{"jsonrpc":"2.0","id":2,"method":"tools/list"}',
                 '{esto no es json',
               ];

               function procesar(lineas: string[]): string[] {
                 ⟦const salida: string[] = [];
                 for (const linea of lineas) {
                   let msg: { id?: number; method: string };
                   try {
                     msg = JSON.parse(linea);
                   } catch {
                     salida.push(JSON.stringify({ jsonrpc: "2.0", id: null, error: { code: -32700, message: "parse error" } }));
                     continue;
                   }
                   if (msg.id === undefined) continue;
                   salida.push(JSON.stringify({ jsonrpc: "2.0", id: msg.id, result: `ok:${msg.method}` }));
                 }
                 return salida;⟧
               }

               for (const l of procesar(entrada)) console.log(l);
               """,
               ["Cada línea es un mensaje independiente: JSON.parse dentro de try/catch.", "Sin id → notificación → no se responde (continue).", "Las respuestas repiten el id de la petición; un error de parseo usa id: null y code -32700."]),
        ]),
        lesson("Esquemas, permisos y autenticación", 30, [
            ("Herramientas que leen y herramientas que escriben", """
             MCP permite anotar herramientas: `readOnlyHint` (solo lee), `destructiveHint` (puede borrar o sobrescribir), `idempotentHint` (repetirla da lo mismo). Los clientes usan esas pistas para decidir si piden confirmación al usuario. Tu servidor no debe confiar en que el cliente las respete: los permisos reales se aplican en el servidor."""),
        ], [
            take("w15-e2"),
            take("w15-q1"),
            fx("ts", "w15-e4", "Política de confirmación: completa decidir(h, rol) que devuelve 'ejecutar', 'confirmar' o 'denegar'. Reglas: solo lectura → ejecutar; destructiva → denegar salvo para 'supervisor', que debe confirmar; el resto (escribe pero no destruye) → confirmar.",
               """
               type Herramienta = { name: string; annotations: { readOnlyHint?: boolean; destructiveHint?: boolean } };
               const herramientas: Herramienta[] = [
                 { name: "consultar_stock", annotations: { readOnlyHint: true } },
                 { name: "reservar_unidad", annotations: {} },
                 { name: "anular_factura", annotations: { destructiveHint: true } },
               ];

               function decidir(h: Herramienta, rol: string): "ejecutar" | "confirmar" | "denegar" {
                 ⟦if (h.annotations.readOnlyHint) return "ejecutar";
                 if (h.annotations.destructiveHint) return rol === "supervisor" ? "confirmar" : "denegar";
                 return "confirmar";⟧
               }

               for (const rol of ["vendedor", "supervisor"]) {
                 console.log(rol, herramientas.map(h => `${h.name}=${decidir(h, rol)}`).join(" "));
               }
               """,
               ["Tres reglas en orden: lectura, destructiva, resto.", "Para la destructiva, el resultado depende del rol.", "if (h.annotations.readOnlyHint) return \"ejecutar\"; ..."]),
        ]),
    ],
    "scenario": scenario("ts", "w15-sc", "El catálogo como servidor MCP",
        {"de": "Diego Ordóñez", "rol": "Jefe de TI · ElectroAustro", "canal": "Correo",
         "mensaje": "Queremos que los asistentes de Claude que usan los compradores consulten el catálogo directamente. Te pido un servidor MCP con una herramienta buscar_producto. Que responda bien cuando le mandan parámetros malos: los compradores escriben cualquier cosa.",
         "criterios": ["tools/list devuelve buscar_producto con inputSchema { texto: string (requerido), maximo: number (opcional) }", "tools/call con texto vacío o no string → error -32602 'texto es obligatorio'", "Búsqueda sin distinguir mayúsculas, devuelve hasta maximo (por defecto 2) resultados como content de tipo text, una línea por producto 'SKU · nombre · $precio'", "Herramienta inexistente → error -32602 'herramienta desconocida'"]},
        "Implementa manejar(msg) del servidor MCP del catálogo.",
        """
        const CATALOGO = [
          { sku: "LIC-02", nombre: "Licuadora Oster 600W", precio: 79.5 },
          { sku: "LIC-05", nombre: "Licuadora Philips 700W", precio: 95 },
          { sku: "REF-01", nombre: "Refrigeradora Indurama 420L", precio: 899.99 },
          { sku: "LIC-09", nombre: "Licuadora Imaco 400W", precio: 45 },
        ];

        function manejar(msg: { id: number; method: string; params?: any }) {
          ⟦const base = { jsonrpc: "2.0", id: msg.id };
          const error = (message: string) => ({ ...base, error: { code: -32602, message } });
          if (msg.method === "tools/list") {
            return { ...base, result: { tools: [{ name: "buscar_producto", description: "Busca productos del catálogo por nombre",
              inputSchema: { type: "object", properties: { texto: { type: "string" }, maximo: { type: "number" } }, required: ["texto"] } }] } };
          }
          if (msg.method === "tools/call") {
            if (msg.params?.name !== "buscar_producto") return error("herramienta desconocida");
            const { texto, maximo = 2 } = msg.params.arguments ?? {};
            if (typeof texto !== "string" || !texto.trim()) return error("texto es obligatorio");
            const hallados = CATALOGO.filter(p => p.nombre.toLowerCase().includes(texto.toLowerCase())).slice(0, maximo);
            const text = hallados.map(p => `${p.sku} · ${p.nombre} · $${p.precio}`).join("\\n");
            return { ...base, result: { content: [{ type: "text", text }] } };
          }
          return { ...base, error: { code: -32601, message: "método no encontrado" } };⟧
        }

        const pruebas = [
          { id: 1, method: "tools/list" },
          { id: 2, method: "tools/call", params: { name: "buscar_producto", arguments: { texto: "licuadora" } } },
          { id: 3, method: "tools/call", params: { name: "buscar_producto", arguments: { texto: "LICUADORA", maximo: 3 } } },
          { id: 4, method: "tools/call", params: { name: "buscar_producto", arguments: { texto: "" } } },
          { id: 5, method: "tools/call", params: { name: "borrar_todo", arguments: {} } },
        ];
        for (const p of pruebas) console.log(JSON.stringify(manejar(p)));
        """,
        ["Arma una base { jsonrpc, id } y una función de ayuda para el error -32602.", "En tools/call valida en orden: nombre de la herramienta, luego texto; maximo tiene default 2 con desestructuración.", "filter por nombre en minúsculas, slice(0, maximo) y une las líneas con \\n en un solo content de tipo text."]),
}

# ═════════════════════════ SEMANA 16 · Consolidación ═════════════════════════
WEEKS[16] = {
    "lessons": [
        lesson("Autenticación desde primeros principios", 40, [
            ("Quién eres y qué puedes hacer", """
             **Autenticación** responde "¿quién eres?" (correo y contraseña, un token). **Autorización** responde "¿qué puedes hacer?" (un vendedor consulta; un gerente anula). Las dos se deciden en el **servidor**: todo lo que viene del navegador se puede manipular.

             Las contraseñas nunca se guardan: se guarda un **hash** lento con sal (bcrypt, argon2), y al iniciar sesión se compara el hash. Por eso un buen sistema no puede "recordarte" tu contraseña, solo cambiarla."""),
            ("Sesiones y tokens", """
             Después del login, el servidor entrega algo para no pedir la contraseña en cada petición: una **cookie de sesión** (un id que el servidor busca en su base) o un **token JWT**. Un JWT son tres partes en base64url separadas por puntos: `header.payload.firma`. El payload es **legible por cualquiera** (no está cifrado) y trae datos como `sub` (el usuario), `role` y `exp` (vencimiento). La firma impide modificarlo sin la clave secreta. Supabase, que usarás para guardar tu progreso en PCT, funciona exactamente así."""),
        ], [
            fx("ts", "w16-e2", "Decodifica un JWT a mano: toma la parte del medio, conviértela de base64url a base64 (cambia - por + y _ por /), decodifícala con atob y JSON.parse. Imprime sub y role, y si está vencido comparando exp (segundos) con AHORA.",
               """
               const AHORA = 1796000000; // segundos desde 1970 (fijo para el ejercicio)
               const token = "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1LTQyIiwicm9sZSI6InN1cGVydmlzb3IiLCJleHAiOjE3OTUwMDAwMDB9.firma";

               function payload(jwt: string): { sub: string; role: string; exp: number } {
                 ⟦const medio = jwt.split(".")[1].replace(/-/g, "+").replace(/_/g, "/");
                 return JSON.parse(atob(medio));⟧
               }

               const p = payload(token);
               console.log(p.sub, p.role);
               console.log(p.exp < AHORA ? "vencido: pedir login de nuevo" : "vigente");
               """,
               ["Un JWT es header.payload.firma: split('.')[1] es el payload.", "base64url usa - y _ en vez de + y /: reemplázalos antes de atob.", "return JSON.parse(atob(medio)); y compara p.exp con AHORA."]),
            take("w16-e1"),
            quiz("w16-q3", "Este payload de JWT viene del navegador: {\"sub\":\"u-42\",\"role\":\"gerente\"}. ¿Puedes confiar en el role para autorizar?",
                 ["Solo después de verificar la firma en el servidor con la clave secreta; si no, cualquiera puede escribir role: gerente",
                  "Sí: viene dentro de un token",
                  "Sí, si el sitio usa HTTPS",
                  "No: los roles nunca van en un JWT"], 0,
                 "El payload es base64, no cifrado: cualquiera puede leerlo y fabricar otro. Lo que lo hace confiable es la firma, verificada en el servidor."),
        ]),
        lesson("Errores en la interfaz y despliegue", 30, [
            ("Tres estados para cada llamada", """
             Toda llamada desde la interfaz tiene tres estados: **cargando**, **éxito** y **error**. El error se traduce a algo accionable para el usuario ("no pude conectar con el inventario, intenta de nuevo") y el detalle técnico va al log. Mapear códigos de estado a mensajes en un solo lugar evita textos inconsistentes por toda la app."""),
            ("Vercel en una frase", """
             Conectas el repositorio y cada push genera un despliegue: las ramas tienen una URL de vista previa y `main` va a producción. Las variables de entorno se definen en el panel por ambiente. Es el mismo modelo de CI/CD que construirás a mano en la semana 20."""),
        ], [
            take("w16-q1"),
            take("w16-q2"),
            fx("ts", "w16-e3", "Centraliza los mensajes de error: completa mensajeUsuario(status) con 401 → 'Tu sesión venció, vuelve a iniciar sesión', 403 → 'No tienes permiso para esta acción', 404 → 'No encontramos lo que buscas', 429 → 'Demasiadas consultas, espera un momento', cualquier 5xx → 'El servicio no está disponible, intenta en unos minutos' y el resto 'Algo salió mal'.",
               """
               function mensajeUsuario(status: number): string {
                 ⟦const fijos: Record<number, string> = {
                   401: "Tu sesión venció, vuelve a iniciar sesión",
                   403: "No tienes permiso para esta acción",
                   404: "No encontramos lo que buscas",
                   429: "Demasiadas consultas, espera un momento",
                 };
                 if (fijos[status]) return fijos[status];
                 if (status >= 500) return "El servicio no está disponible, intenta en unos minutos";
                 return "Algo salió mal";⟧
               }

               for (const s of [401, 403, 404, 429, 500, 503, 418]) console.log(s, mensajeUsuario(s));
               """,
               ["Un objeto con los casos exactos y luego reglas por rango.", "Primero busca en el objeto; si no está, revisa si es 5xx.", "if (status >= 500) return \"El servicio no está disponible, intenta en unos minutos\";"]),
        ]),
        lesson("Una pantalla nueva en una tarde", 30, [
            ("El criterio de salida de la fase", """
             Al terminar la fase deberías poder construir, sin tutorial, una pantalla que llame a un endpoint nuevo: definir el tipo de los datos, escribir el route handler con validación, consumirlo desde un componente con sus tres estados y desplegar. El ejercicio que sigue es la parte de servidor de ese encargo."""),
        ], [
            take("w16-cs"),
        ]),
    ],
    "scenario": scenario("ts", "w16-sc", "Cada rol ve lo suyo",
        {"de": "Andrés Calle", "rol": "Gerente General · ElectroAustro", "canal": "Reunión",
         "mensaje": "Antes de abrir el chat a toda la empresa: los vendedores solo deben consultar, los jefes de tienda pueden reservar unidades de SU tienda, y solo los gerentes pueden ver ventas de todas las tiendas.",
         "criterios": ["autorizar(usuario, accion, tienda) devuelve true/false según la matriz", "vendedor: solo 'consultar_stock'", "jefe_tienda: 'consultar_stock' y 'reservar' solo si la tienda es la suya", "gerente: todo, incluido 'ver_ventas' de cualquier tienda", "Rol desconocido → false"]},
        "Implementa la matriz de autorización y pruébala.",
        """
        type Usuario = { email: string; rol: string; tienda?: string };

        function autorizar(u: Usuario, accion: string, tienda: string): boolean {
          ⟦switch (u.rol) {
            case "gerente":
              return true;
            case "jefe_tienda":
              return accion === "consultar_stock" || (accion === "reservar" && u.tienda === tienda);
            case "vendedor":
              return accion === "consultar_stock";
            default:
              return false;
          }⟧
        }

        const paola: Usuario = { email: "paola@ea.ec", rol: "jefe_tienda", tienda: "CUE-CENTRO" };
        const luis: Usuario = { email: "luis@ea.ec", rol: "vendedor", tienda: "CUE-CENTRO" };
        const andres: Usuario = { email: "andres@ea.ec", rol: "gerente" };
        const casos: [Usuario, string, string][] = [
          [luis, "consultar_stock", "CUE-CENTRO"], [luis, "reservar", "CUE-CENTRO"],
          [paola, "reservar", "CUE-CENTRO"], [paola, "reservar", "UIO-NORTE"], [paola, "ver_ventas", "CUE-CENTRO"],
          [andres, "ver_ventas", "UIO-NORTE"], [{ email: "x@ea.ec", rol: "pasante" }, "consultar_stock", "CUE-CENTRO"],
        ];
        for (const [u, accion, tienda] of casos) console.log(u.email, accion, tienda, autorizar(u, accion, tienda));
        """,
        ["Un switch por rol; cada rol devuelve una condición booleana.", "Para jefe_tienda, reservar exige además que u.tienda === tienda.", "default: return false — lo que no está permitido explícitamente, está prohibido."]),
}
