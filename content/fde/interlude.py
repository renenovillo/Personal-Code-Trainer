"""Interludio · Nano ruta de C (semanas 7 y 8).
C no corre en el navegador de PCT: se practica leyendo código (quizzes) y se contrasta con
Python y TypeScript, que sí se ejecutan. El código C real se compila en tu máquina con gcc."""
from helpers import py, ts, quiz, case

LESSONS = {}

LESSONS[7] = {
    "theory": [
        "gcc main.c -o agente && ./agente: compilar es un paso aparte; los errores de tipos aparecen antes de ejecutar.",
        "Un puntero guarda una dirección de memoria: p->precio es (*p).precio. Pasar un puntero a una función le permite modificar el original.",
        "malloc reserva memoria en el heap y free la devuelve. Olvidar free es una fuga; usar la memoria después de free es un error grave.",
        "Estilo procedural: datos (struct) y funciones separados; cualquier parte del programa puede tocar p->precio sin control.",
        "Tipo opaco: el .h declara typedef struct Producto Producto; y solo el .c conoce sus campos. La privacidad es una regla de módulos, no una palabra clave.",
    ],
    "items": [
        quiz("w07-q1", "¿Qué imprime este programa?",
             ["80", "100", "La dirección de memoria de p", "Error de compilación: no se puede modificar p"], 0,
             "q apunta a p, así que q->precio = 80 modifica el mismo struct. Es exactamente lo que hace self en Python: una referencia al objeto, no una copia.",
             snippet="""
             #include <stdio.h>

             typedef struct { const char *nombre; double precio; } Producto;

             int main(void) {
                 Producto p = {"Televisor", 100.0};
                 Producto *q = &p;
                 q->precio = 80.0;
                 printf("%.0f\\n", p.precio);
                 return 0;
             }
             """, lang="c"),
        quiz("w07-q2", "¿Cuál es el problema de esta función?",
             ["Devuelve un puntero a memoria ya liberada: quien lo use lee basura o rompe el programa",
              "Ninguno: free limpia y el puntero sigue sirviendo",
              "Falta un free adicional al final",
              "malloc no se puede usar con structs"], 0,
             "Después de free(p), esa memoria ya no es tuya (use-after-free). Lo correcto es que quien recibe el puntero lo libere cuando termine. En Python y TypeScript el recolector de basura resuelve esto por ti.",
             snippet="""
             Producto *crear_producto(const char *nombre, double precio) {
                 Producto *p = malloc(sizeof(Producto));
                 p->nombre = nombre;
                 p->precio = precio;
                 free(p);
                 return p;
             }
             """, lang="c"),
        quiz("w07-q3", "producto.h solo declara el tipo; el struct completo está en producto.c. ¿Qué NO puede hacer main.c?",
             ["Escribir p->precio = -5 directamente",
              "Llamar producto_precio(p)",
              "Guardar un Producto * en una variable",
              "Llamar producto_aplicar_descuento(p, 10)"], 0,
             "main.c no conoce los campos del struct (tipo incompleto), así que el compilador rechaza p->precio. Solo puede usar las funciones de acceso, que es donde vive la validación: encapsulación sin la palabra private.",
             snippet="""
             /* producto.h */
             typedef struct Producto Producto;   /* tipo opaco */
             Producto *producto_crear(const char *nombre, double precio);
             double    producto_precio(const Producto *p);
             int       producto_aplicar_descuento(Producto *p, double pct);
             void      producto_destruir(Producto *p);
             """, lang="c"),
        py("w07-e1", "Estilo procedural en Python: completa aplicar_descuento(p, pct) que modifica p['precio'] (redondeado a 2). Luego observa el problema: la última línea pone un precio negativo sin que nadie lo impida. Imprime la lista final.",
           """
           productos = [{'nombre': 'Refrigeradora', 'precio': 899.99}, {'nombre': 'Licuadora', 'precio': 79.5}]

           def aplicar_descuento(p, pct):
               pass

           for p in productos:
               aplicar_descuento(p, 10)
           productos[1]['precio'] = -5  # cualquiera puede hacer esto
           print(productos)
           """,
           """
           productos = [{'nombre': 'Refrigeradora', 'precio': 899.99}, {'nombre': 'Licuadora', 'precio': 79.5}]

           def aplicar_descuento(p, pct):
               p['precio'] = round(p['precio'] * (1 - pct / 100), 2)

           for p in productos:
               aplicar_descuento(p, 10)
           productos[1]['precio'] = -5  # cualquiera puede hacer esto
           print(productos)
           """,
           ["El dict es el struct; la función recibe la referencia (el puntero) y lo modifica.", "Nuevo precio = precio × (1 − pct/100).", "p['precio'] = round(p['precio'] * (1 - pct / 100), 2)"]),
        py("w07-e2", "Encapsulación: completa la clase para que el precio solo cambie a través de métodos que validan. aplicar_descuento debe lanzar ValueError('descuento inválido') si pct no está entre 0 y 90, y la propiedad precio es de solo lectura.",
           """
           class Producto:
               def __init__(self, nombre, precio):
                   self.nombre = nombre
                   self._precio = precio  # _ = privado por convención

               @property
               def precio(self):
                   pass

               def aplicar_descuento(self, pct):
                   pass

           p = Producto('Licuadora', 79.5)
           p.aplicar_descuento(10)
           print(p.precio)
           try:
               p.aplicar_descuento(150)
           except ValueError as e:
               print('Error:', e)
           try:
               p.precio = -5
           except AttributeError:
               print('precio es de solo lectura')
           """,
           """
           class Producto:
               def __init__(self, nombre, precio):
                   self.nombre = nombre
                   self._precio = precio  # _ = privado por convención

               @property
               def precio(self):
                   return self._precio

               def aplicar_descuento(self, pct):
                   if not 0 <= pct <= 90:
                       raise ValueError('descuento inválido')
                   self._precio = round(self._precio * (1 - pct / 100), 2)

           p = Producto('Licuadora', 79.5)
           p.aplicar_descuento(10)
           print(p.precio)
           try:
               p.aplicar_descuento(150)
           except ValueError as e:
               print('Error:', e)
           try:
               p.precio = -5
           except AttributeError:
               print('precio es de solo lectura')
           """,
           ["Es el tipo opaco de C con otra sintaxis: el estado en _precio y el acceso por funciones.", "La propiedad solo retorna self._precio; al no definir setter, asignar p.precio lanza AttributeError.", "En aplicar_descuento: if not 0 <= pct <= 90: raise ValueError('descuento inválido')"]),
    ],
}

LESSONS[8] = {
    "theory": [
        "Un puntero a función guarda QUÉ función llamar: double (*ejecutar)(Herramienta *self, const char *entrada).",
        "Si cada herramienta guarda su propio puntero ejecutar, el bucle del agente llama h->ejecutar(h, entrada) sin saber cuál es: eso es polimorfismo.",
        "Una vtable es esa tabla de punteros a función por tipo; C++ y Java la construyen por ti, en C la escribes a mano.",
        "En Python, un Protocol describe la forma (tiene ejecutar(entrada) -> str) sin herencia; en TypeScript, una interface hace lo mismo y class ... implements la cumple.",
        "self y this son ese primer argumento que en C pasabas explícitamente.",
    ],
    "items": [
        quiz("w08-q1", "En este bucle, ¿qué decide qué función se ejecuta en h->ejecutar(h, entrada)?",
             ["El puntero ejecutar guardado en cada struct, leído en tiempo de ejecución",
              "El nombre de la variable h",
              "El compilador, que elige según el tipo declarado Herramienta",
              "El orden en que se declararon las funciones en el archivo"], 0,
             "Todas las herramientas son del mismo tipo Herramienta, pero cada una guarda un puntero distinto. El bucle no sabe ni necesita saber cuál es: eso es despacho dinámico, lo mismo que hace Python con h.ejecutar(entrada).",
             snippet="""
             typedef struct Herramienta Herramienta;
             struct Herramienta {
                 const char *nombre;
                 const char *(*ejecutar)(Herramienta *self, const char *entrada);
             };

             for (int i = 0; i < n; i++) {
                 Herramienta *h = herramientas[i];
                 printf("%s -> %s\\n", h->nombre, h->ejecutar(h, entrada));
             }
             """, lang="c"),
        py("w08-e1", "vtable a mano en Python: cada herramienta es un dict con 'nombre' y 'ejecutar' (una función que recibe la propia herramienta y la entrada). Completa el bucle para imprimir 'nombre -> resultado' para cada herramienta, llamando h['ejecutar'](h, entrada).",
           """
           def mayusculas(self, entrada):
               return entrada.upper()

           def contar(self, entrada):
               return str(len(entrada.split()))

           herramientas = [
               {'nombre': 'mayusculas', 'ejecutar': mayusculas},
               {'nombre': 'contar_palabras', 'ejecutar': contar},
           ]
           entrada = 'ventas de cuenca'
           """,
           """
           def mayusculas(self, entrada):
               return entrada.upper()

           def contar(self, entrada):
               return str(len(entrada.split()))

           herramientas = [
               {'nombre': 'mayusculas', 'ejecutar': mayusculas},
               {'nombre': 'contar_palabras', 'ejecutar': contar},
           ]
           entrada = 'ventas de cuenca'
           for h in herramientas:
               print(f"{h['nombre']} -> {h['ejecutar'](h, entrada)}")
           """,
           ["Es el struct Herramienta de C: un dato (nombre) y un puntero a función (ejecutar).", "Pasa la propia herramienta como primer argumento: ese es el self de C.", "print(f\"{h['nombre']} -> {h['ejecutar'](h, entrada)}\")"]),
        py("w08-e2", "Ahora con clases: define Mayusculas y ContarPalabras con atributo nombre y método ejecutar(self, entrada) -> str, de modo que cumplan el Protocol Herramienta. El bucle ya está escrito y debe imprimir lo mismo que antes.",
           """
           from typing import Protocol

           class Herramienta(Protocol):
               nombre: str
               def ejecutar(self, entrada: str) -> str: ...

           # define aquí Mayusculas y ContarPalabras

           herramientas: list[Herramienta] = [Mayusculas(), ContarPalabras()]
           for h in herramientas:
               print(f'{h.nombre} -> {h.ejecutar("ventas de cuenca")}')
           """,
           """
           from typing import Protocol

           class Herramienta(Protocol):
               nombre: str
               def ejecutar(self, entrada: str) -> str: ...

           class Mayusculas:
               nombre = 'mayusculas'
               def ejecutar(self, entrada: str) -> str:
                   return entrada.upper()

           class ContarPalabras:
               nombre = 'contar_palabras'
               def ejecutar(self, entrada: str) -> str:
                   return str(len(entrada.split()))

           herramientas: list[Herramienta] = [Mayusculas(), ContarPalabras()]
           for h in herramientas:
               print(f'{h.nombre} -> {h.ejecutar("ventas de cuenca")}')
           """,
           ["No heredan de Herramienta: basta con tener la misma forma (tipado estructural).", "Cada clase: un atributo de clase nombre y un método ejecutar.", "class Mayusculas: con nombre = 'mayusculas' y def ejecutar(self, entrada: str) -> str que retorna entrada.upper(); ContarPalabras igual con str(len(entrada.split()))."]),
        ts("w08-e3", "El mismo agente en TypeScript: implementa las clases Mayusculas y ContarPalabras con `implements Herramienta`. El bucle ya está escrito.",
           """
           interface Herramienta {
             nombre: string;
             ejecutar(entrada: string): string;
           }

           // define aquí las clases

           const herramientas: Herramienta[] = [new Mayusculas(), new ContarPalabras()];
           for (const h of herramientas) {
             console.log(`${h.nombre} -> ${h.ejecutar("ventas de cuenca")}`);
           }
           """,
           """
           interface Herramienta {
             nombre: string;
             ejecutar(entrada: string): string;
           }

           class Mayusculas implements Herramienta {
             nombre = "mayusculas";
             ejecutar(entrada: string): string {
               return entrada.toUpperCase();
             }
           }

           class ContarPalabras implements Herramienta {
             nombre = "contar_palabras";
             ejecutar(entrada: string): string {
               return String(entrada.split(" ").length);
             }
           }

           const herramientas: Herramienta[] = [new Mayusculas(), new ContarPalabras()];
           for (const h of herramientas) {
             console.log(`${h.nombre} -> ${h.ejecutar("ventas de cuenca")}`);
           }
           """,
           ["Igual que en Python, pero la interface se cumple con implements y el compilador lo verifica.", "Cada clase: nombre = \"...\"; y ejecutar(entrada: string): string { ... }", "toUpperCase() y String(entrada.split(\" \").length)"]),
        case("ts", "w08-cs", "Campos realmente privados",
             "En Python _precio es solo una convención. TypeScript tiene dos privacidades: private (solo en tiempo de compilación) y #campo (privado de verdad en ejecución). Para el README del interludio quieres demostrarlo.",
             "Completa la clase con un campo #precio, un getter precio y aplicarDescuento(pct) que lanza Error('descuento inválido') si pct está fuera de 0–90. Luego imprime el precio tras 10% de descuento, el mensaje del error para 150 y el resultado de Object.keys(p) (el #precio no aparece).",
             """
             class Producto {
               nombre: string;
               // declara aquí #precio

               constructor(nombre: string, precio: number) {
                 this.nombre = nombre;
               }
             }

             const p = new Producto("Licuadora", 79.5);
             """,
             """
             class Producto {
               nombre: string;
               #precio: number;

               constructor(nombre: string, precio: number) {
                 this.nombre = nombre;
                 this.#precio = precio;
               }

               get precio(): number {
                 return this.#precio;
               }

               aplicarDescuento(pct: number): void {
                 if (pct < 0 || pct > 90) throw new Error("descuento inválido");
                 this.#precio = Math.round(this.#precio * (1 - pct / 100) * 100) / 100;
               }
             }

             const p = new Producto("Licuadora", 79.5);
             p.aplicarDescuento(10);
             console.log(p.precio);
             try {
               p.aplicarDescuento(150);
             } catch (e) {
               console.log((e as Error).message);
             }
             console.log(Object.keys(p));
             """,
             ["#precio se declara como campo y se asigna en el constructor con this.#precio = precio.", "get precio() { return this.#precio; } y redondea a 2 decimales con Math.round(x * 100) / 100.", "Imprime p.precio, luego (e as Error).message en el catch y finalmente Object.keys(p)."]),
        quiz("w08-q2", "Estás escribiendo la librería de limpieza de ventas del agente. ¿Dónde conviene una clase y dónde una función simple?",
             ["Funciones simples para transformar datos (limpiar_monto, parsear_fila); clases donde hay estado o varias implementaciones de una interfaz (Herramienta, ClienteAPI)",
              "Todo en clases: es la forma profesional",
              "Todo en funciones: las clases son innecesarias en Python",
              "Clases para los datos y funciones para las herramientas"], 0,
             "Es la conclusión del interludio: una función pura es más fácil de probar; una clase gana cuando hay estado que proteger o cuando el bucle del agente necesita tratar distintas herramientas por igual."),
    ],
}
