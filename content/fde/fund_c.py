"""Fundamentos · Semanas 7 y 8 (nano ruta de C).
C se lee y se razona; la memoria se SIMULA en Python para ver los punteros por dentro.
El C real se compila en tu máquina con gcc (es el entregable)."""
from helpers import fx, scenario, lesson, quiz, take

WEEKS = {}

WEEKS[7] = {
    "lessons": [
        lesson("Compilar: del texto al binario", 25, [
            ("Tres pasos antes de ejecutar", """
             `gcc main.c -o agente` hace tres cosas. El **preprocesador** resuelve las líneas con `#` (`#include <stdio.h>` pega las declaraciones de `printf`). El **compilador** traduce tu C a código máquina y revisa los tipos: un error aquí detiene todo. El **enlazador** junta tu código con las librerías y produce el ejecutable `agente`, que corres con `./agente`.

             No hay intérprete en medio: el binario es instrucciones para tu CPU. Por eso C es rápido y por eso no te protege de nada."""),
            ("Tipos con tamaño", """
             En C cada tipo ocupa un tamaño fijo en memoria: `char` 1 byte, `int` normalmente 4, `double` 8. El tipo dice **cuántos bytes leer y cómo interpretarlos**. `7 / 2` entre enteros da `3` (se trunca) y `7 / 2.0` da `3.5`. `printf` necesita que le digas el tipo de cada valor: `%d` entero, `%f` decimal (`%.2f` con 2 decimales), `%s` texto, `%c` carácter."""),
            ("main devuelve el código de salida", """
             Todo programa C empieza en `int main(void)`, y lo que retorna es el **código de salida** de la semana 0: `return 0;` es éxito. Ahora ves de dónde salió esa convención que usan Bash y el CI."""),
        ], [
            quiz("w07-q4", "¿Qué imprime este programa?",
                 ["3 3.50", "3.5 3.5", "3 3", "Error de compilación"], 0,
                 "7 / 2 es división entera porque ambos operandos son int: el resultado se trunca a 3. Con un double en la operación, el resultado es double. Es un bug clásico al calcular promedios.",
                 snippet="""
                 #include <stdio.h>

                 int main(void) {
                     int total = 7, n = 2;
                     printf("%d %.2f\\n", total / n, total / 2.0);
                     return 0;
                 }
                 """, lang="c"),
            quiz("w07-q5", "Olvidaste un punto y coma en la línea 5. ¿Cuándo te enteras?",
                 ["Al compilar: gcc muestra el error y no genera el ejecutable", "Al ejecutar, cuando el programa llega a la línea 5", "Nunca: C lo agrega solo", "Solo si activas un modo estricto"], 0,
                 "Igual que con los tipos en TypeScript: el compilador revisa todo el archivo antes de que exista un programa que ejecutar."),
        ], example={"lang": "c", "code": """
            #include <stdio.h>

            int main(void) {
                double precio = 899.99;
                int unidades = 3;
                printf("Total: %.2f\\n", precio * unidades);
                return 0;
            }
            """, "notes": [
            ("1", "Trae la declaración de printf (si falta, el compilador no sabe qué es)."),
            ("3", "Punto de entrada. Devuelve int: el código de salida."),
            ("4–5", "Cada variable declara su tipo y no puede cambiarlo."),
            ("6", "%.2f: formatea un double con 2 decimales; \\n es salto de línea."),
            ("7", "0 = terminó bien."),
        ]}),
        lesson("Memoria y punteros desde cero", 35, [
            ("La memoria es un arreglo gigante", """
             Olvida las variables un momento: la memoria es una fila enorme de casillas numeradas. El número de cada casilla es su **dirección**. Una variable es solo un **nombre** que el compilador le pone a una dirección: `double precio = 100;` significa "reserva una casilla, llámala precio y guarda 100 ahí"."""),
            ("Un puntero guarda una dirección", """
             Un **puntero** es una variable cuyo valor es una dirección. `double *p = &precio;` guarda en `p` la dirección de `precio` (`&` = "dirección de"). `*p` significa "ve a la dirección que guarda p" (`*` = desreferenciar): leer `*p` lee precio y escribir `*p = 80` cambia precio.

             Para structs, `p->precio` es atajo de `(*p).precio`. Y esto es lo que pasa cuando una función recibe un puntero: puede modificar el original. Cuando recibe el struct **por valor**, trabaja sobre una copia."""),
            ("Lo que Python te esconde", """
             En Python todas las variables son referencias a objetos: `b = a` con una lista no copia, apunta a lo mismo (el bug de mutabilidad del contenido avanzado de PCT). Python maneja las direcciones por ti y no te deja hacer aritmética con ellas. C te las entrega y te deja equivocarte."""),
        ], [
            fx("python", "w07-e3", "Simula la memoria: MEM es una lista de casillas y NOMBRES dice en qué dirección vive cada variable. Completa leer(dir), escribir(dir, valor) y direccion_de(nombre) (el & de C). Luego el código hace lo mismo que `double *p = &precio; *p = *p * 0.8;`.",
               """
               MEM = [0] * 8                         # 8 casillas de memoria
               NOMBRES = {'precio': 3, 'stock': 5}   # el compilador decidió estas direcciones
               MEM[3], MEM[5] = 100.0, 12

               def leer(dir):
                   ⟦return MEM[dir]⟧

               def escribir(dir, valor):
                   ⟦MEM[dir] = valor⟧

               def direccion_de(nombre):
                   ⟦return NOMBRES[nombre]⟧

               p = direccion_de('precio')          # double *p = &precio;
               escribir(p, leer(p) * 0.8)          # *p = *p * 0.8;
               print('p guarda la dirección', p)
               print('precio ahora vale', MEM[NOMBRES['precio']])
               print('memoria:', MEM)
               """,
               ["Un puntero no es el dato: es el número de casilla donde está el dato.", "leer y escribir son una línea cada una sobre MEM; direccion_de busca en NOMBRES.", "return MEM[dir] / MEM[dir] = valor / return NOMBRES[nombre]"]),
            take("w07-q1"),
            quiz("w07-q6", "¿Qué imprime este programa?",
                 ["100 80", "80 80", "100 100", "80 100"], 0,
                 "bajar_v recibe una COPIA del struct (paso por valor): cambia la copia y la original queda en 100. bajar_p recibe la dirección y modifica el original. Por eso en C las funciones que modifican reciben punteros.",
                 snippet="""
                 struct Producto { double precio; };

                 void bajar_v(struct Producto p)  { p.precio = 80; }
                 void bajar_p(struct Producto *p) { p->precio = 80; }

                 int main(void) {
                     struct Producto a = {100}, b = {100};
                     bajar_v(a);
                     bajar_p(&b);
                     printf("%.0f %.0f\\n", a.precio, b.precio);
                     return 0;
                 }
                 """, lang="c"),
        ]),
        lesson("El heap: malloc y free", 30, [
            ("Dos zonas de memoria", """
             Las variables locales viven en el **stack**: se crean al entrar a la función y desaparecen al salir, solas. Cuando necesitas memoria que sobreviva a la función, o cuyo tamaño no sabes de antemano (una lista de N productos leída de un archivo), la pides al **heap** con `malloc(bytes)`, que te devuelve la dirección de un bloque libre.

             Ese bloque es tuyo hasta que llames `free`. Si nunca lo haces, es una **fuga** de memoria: un servidor que corre semanas se queda sin memoria. Si lo usas después del `free`, lees memoria que ya puede ser de otro: **use-after-free**, de los errores más graves y explotables."""),
            ("El recolector de basura", """
             Python, JavaScript, Java y C# tienen un **recolector de basura**: cuenta quién apunta a cada objeto y libera los que nadie usa. Por eso nunca escribiste `free`. Ganas seguridad y productividad; pagas un poco de rendimiento y control. Para el trabajo de un FDE es casi siempre el trato correcto."""),
        ], [
            fx("python", "w07-e4", "Escribe un malloc de juguete: LIBRE marca qué casillas están libres. malloc(n) busca la primera secuencia de n casillas libres, las marca ocupadas y devuelve la dirección inicial (o None si no hay); free(dir, n) las libera.",
               """
               LIBRE = [True] * 10

               def malloc(n):
                   ⟦for inicio in range(len(LIBRE) - n + 1):
                       if all(LIBRE[inicio:inicio + n]):
                           for i in range(inicio, inicio + n):
                               LIBRE[i] = False
                           return inicio
                   return None⟧

               def free(dir, n):
                   ⟦for i in range(dir, dir + n):
                       LIBRE[i] = True⟧

               a = malloc(4)       # productos
               b = malloc(3)       # clientes
               print('a =', a, '· b =', b)
               free(a, 4)
               c = malloc(2)       # reutiliza el hueco que dejó a
               print('c =', c)
               print('d =', malloc(6))  # no hay 6 casillas seguidas libres
               print(''.join('.' if x else '#' for x in LIBRE))
               """,
               ["Recorre los posibles inicios y pregunta si las n casillas desde ahí están libres.", "all(LIBRE[inicio:inicio + n]) responde eso; si sí, márcalas False y devuelve inicio.", "free solo vuelve a poner True en las n casillas desde dir."]),
            take("w07-q2"),
        ]),
        lesson("Procedural vs encapsulación", 25, [
            ("Datos sueltos y funciones sueltas", """
             El estilo **procedural** separa datos (structs, dicts) y funciones que los reciben. Es simple y directo, ideal para transformar datos. Su debilidad: cualquiera puede tocar cualquier campo, así que las reglas ("el precio no puede ser negativo") dependen de la disciplina de todos.

             La **encapsulación** esconde el estado y obliga a pasar por funciones que validan. En C se logra con un **tipo opaco**: el `.h` declara que el tipo existe, pero solo el `.c` conoce sus campos."""),
        ], [
            take("w07-e1"),
            take("w07-q3"),
            take("w07-e2"),
        ]),
    ],
    "scenario": scenario("python", "w07-sc", "El promedio que no cuadra",
        {"de": "Diego Ordóñez", "rol": "Jefe de TI · ElectroAustro", "canal": "Correo",
         "mensaje": "El módulo de bodega es un programa en C viejo y calcula el promedio de unidades por despacho. Operaciones dice que siempre le da un poco menos que su Excel. Te paso las líneas del código y los despachos de la semana.",
         "criterios": ["Reproduce en Python lo que calcula el C (int total / int n: división entera)", "Calcula el promedio correcto", "Imprime 'C: X · correcto: Y · diferencia: Z' con Y y Z redondeados a 2", "Imprime la línea corregida: 'promedio = (double) total / n;'"]},
        "Diagnostica el bug sin compilar el C. Código del módulo: `int total = 0; for (...) total += unidades[i]; int promedio = total / n;`",
        """
        unidades = [12, 7, 9, 15, 4, 10, 8]
        ⟦total, n = sum(unidades), len(unidades)
        c = total // n               # int / int en C: se trunca
        correcto = total / n
        print(f'C: {c} · correcto: {round(correcto, 2)} · diferencia: {round(correcto - c, 2)}')
        print('promedio = (double) total / n;')⟧
        """,
        ["Con enteros positivos, la división entera de C equivale a // en Python.", "El promedio correcto es la división normal (/).", "c = total // n; correcto = total / n; imprime ambos y la línea con el cast a double."]),
}

WEEKS[8] = {
    "lessons": [
        lesson("Punteros a función y vtables", 35, [
            ("Una función también tiene dirección", """
             El código de una función vive en memoria, así que tiene dirección y se puede guardar en una variable: un **puntero a función**. `int (*ejecutar)(int)` es "una variable que apunta a una función que recibe un int y devuelve un int". Llamar `ejecutar(7)` salta a la función que esté guardada ahí **en ese momento**.

             Si cada herramienta guarda su propio puntero, el bucle del agente llama `h->ejecutar(h, x)` sin saber cuál es: eso es **polimorfismo**, construido a mano."""),
            ("La vtable: una tabla por tipo", """
             Guardar todos los punteros en cada objeto gasta memoria. La solución que usan C++, Java y Python: una **tabla de métodos por tipo** (vtable) y, en cada objeto, solo una referencia a su tabla. En Python, `obj.metodo()` busca `metodo` en `type(obj)` — su clase —, no en el objeto. Una clase es, literalmente, una vtable con nombre."""),
        ], [
            take("w08-q1"),
            take("w08-e1"),
            fx("python", "w08-e4", "Construye la vtable de verdad: los objetos solo guardan su 'tipo' y sus datos; TABLAS tiene los métodos por tipo. Completa llamar(obj, metodo, *args) para que busque el método en la tabla del tipo del objeto y lo llame pasándole el objeto como self.",
               """
               def calc_ejecutar(self, x):
                   return x * self['factor']

               def calc_describir(self):
                   return f"multiplica por {self['factor']}"

               def eco_ejecutar(self, x):
                   return f"eco: {x}"

               def eco_describir(self):
                   return 'repite la entrada'

               TABLAS = {
                   'Calculadora': {'ejecutar': calc_ejecutar, 'describir': calc_describir},
                   'Eco': {'ejecutar': eco_ejecutar, 'describir': eco_describir},
               }

               def llamar(obj, metodo, *args):
                   ⟦return TABLAS[obj['tipo']][metodo](obj, *args)⟧

               herramientas = [{'tipo': 'Calculadora', 'factor': 3}, {'tipo': 'Eco'}, {'tipo': 'Calculadora', 'factor': 10}]
               for h in herramientas:
                   print(llamar(h, 'describir'), '→', llamar(h, 'ejecutar', 7))
               """,
               ["Dos búsquedas: primero la tabla del tipo del objeto, luego el método en esa tabla.", "Luego llámalo con el objeto como primer argumento (es el self).", "return TABLAS[obj['tipo']][metodo](obj, *args)"]),
        ]),
        lesson("Lo que el lenguaje hace por ti", 30, [
            ("El mismo agente, tres veces", """
             Con clases, todo lo que escribiste a mano lo genera el lenguaje: el struct se vuelve atributos, la función con puntero se vuelve método, `self`/`this` es el puntero implícito, la vtable es la clase y la privacidad tiene sintaxis (`#campo` en TypeScript, la convención `_campo` en Python).

             Lo que **no** cambia es la idea: un bucle que trata a todas las herramientas por igual a través de una interfaz común. Esa idea es la que vas a usar en todo agente que construyas."""),
        ], [
            take("w08-e2"),
            take("w08-e3"),
            take("w08-cs"),
            take("w08-q2"),
        ]),
    ],
    "scenario": scenario("python", "w08-sc", "Una herramienta nueva sin tocar el bucle",
        {"de": "Carla Vélez", "rol": "Gerente de Operaciones · ElectroAustro", "canal": "Reunión",
         "mensaje": "Los vendedores quieren que el agente también diga el precio con descuento de temporada. Diego no quiere que se toque el bucle del agente, que ya está probado.",
         "criterios": ["Agrega la clase PrecioTemporada que cumpla el Protocol Herramienta: nombre 'precio_temporada' y ejecutar(sku) que devuelve el precio con 15% de descuento redondeado a 2, o 'sku desconocido'", "El bucle no se modifica", "Salida: una línea por llamada como 'herramienta(sku) -> resultado'"]},
        "Extiende el agente agregando solo una clase nueva.",
        """
        from typing import Protocol

        PRECIOS = {'REF-01': 899.99, 'LIC-02': 79.5}
        STOCK = {'REF-01': 12, 'LIC-02': 0}

        class Herramienta(Protocol):
            nombre: str
            def ejecutar(self, sku: str) -> str: ...

        class Stock:
            nombre = 'stock'
            def ejecutar(self, sku: str) -> str:
                return str(STOCK.get(sku, 'sku desconocido'))

        ⟦class PrecioTemporada:
            nombre = 'precio_temporada'
            def ejecutar(self, sku: str) -> str:
                if sku not in PRECIOS:
                    return 'sku desconocido'
                return str(round(PRECIOS[sku] * 0.85, 2))⟧

        # ── bucle del agente: NO se modifica ──
        herramientas: list[Herramienta] = [Stock(), PrecioTemporada()]
        for sku in ['REF-01', 'LIC-02', 'TV-99']:
            for h in herramientas:
                print(f'{h.nombre}({sku}) -> {h.ejecutar(sku)}')
        """,
        ["Mira cómo está hecha Stock: copia su forma (atributo nombre + método ejecutar).", "El descuento del 15% es precio * 0.85; maneja el sku que no existe antes de calcular.", "class PrecioTemporada: nombre = 'precio_temporada'; def ejecutar(self, sku): ... return str(round(PRECIOS[sku] * 0.85, 2))"]),
}
