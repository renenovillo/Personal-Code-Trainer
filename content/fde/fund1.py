"""Fundamentos · Semanas 2 a 6: del Python de notebooks al Python de servicios."""
from helpers import fx, scenario, lesson, quiz, take

WEEKS = {}

# ═════════════════════════ SEMANA 2 · Python tipado y probado ═════════════════════════
WEEKS[2] = {
    "lessons": [
        lesson("Del notebook al módulo", 25, [
            ("El notebook esconde estado", """
             En un notebook puedes ejecutar la celda 7 antes que la 3, y las variables quedan vivas en memoria aunque borres la celda que las creó. Funciona en tu máquina, hoy. En un servicio, el código se ejecuta **de arriba abajo, siempre igual**, en un servidor que no tiene tu memoria.

             Por eso el primer paso de producción es convertir celdas en **funciones**: reciben todo lo que necesitan como parámetros y devuelven un resultado, sin depender de variables sueltas. Una función así se puede probar, reutilizar y llamar desde una API."""),
            ("Módulos, paquetes e imports", """
             Un archivo `.py` es un **módulo**; una carpeta con `__init__.py` es un **paquete**. `from ventas.limpieza import limpiar_monto` busca el paquete `ventas`, el módulo `limpieza` y la función adentro.

             Al importar un módulo, Python **ejecuta todo su código de nivel superior**. Por eso existe `if __name__ == "__main__":` — ese bloque solo corre cuando ejecutas el archivo directamente (`python limpieza.py`), no cuando otro módulo lo importa."""),
            ("Type hints: el contrato escrito", """
             `def resumen(filas: list[dict]) -> dict[str, float]:` dice qué entra y qué sale. Python no lo hace cumplir, pero tu editor, **mypy** y los compañeros sí lo leen. Es documentación que una herramienta puede verificar, y es el puente directo a TypeScript, donde los tipos sí son obligatorios."""),
        ], [
            take("w02-q1"),
            quiz("w02-q2", "limpieza.py tiene print('cargando reglas') al nivel superior y una función limpiar(). Desde app.py haces from limpieza import limpiar dos veces en archivos distintos. ¿Cuántas veces se imprime 'cargando reglas'?",
                 ["Una vez: Python ejecuta el módulo la primera vez que se importa y luego lo reutiliza", "Dos veces, una por cada import", "Ninguna: los imports no ejecutan código", "Una vez por cada llamada a limpiar()"], 0,
                 "Los módulos se ejecutan una sola vez por proceso y quedan en caché (sys.modules). Aun así, nada con efectos (conectar a una base, llamar una API) debería ir al nivel superior: va dentro de funciones o del bloque __main__."),
            fx("python", "w02-e3", "Convierte este código de notebook en una función pura con type hints: resumen_por_ciudad(filas: list[dict]) -> dict[str, float], que devuelva el total por ciudad redondeado a 2. No debe leer variables globales.",
               """
               ventas = [
                   {'ciudad': 'Cuenca', 'monto': 120.5}, {'ciudad': 'Quito', 'monto': 80.0},
                   {'ciudad': 'Cuenca', 'monto': 45.25},
               ]

               def resumen_por_ciudad(filas: list[dict]) -> dict[str, float]:
                   ⟦totales: dict[str, float] = {}
                   for f in filas:
                       totales[f['ciudad']] = totales.get(f['ciudad'], 0) + f['monto']
                   return {c: round(t, 2) for c, t in totales.items()}⟧

               print(resumen_por_ciudad(ventas))
               print(resumen_por_ciudad([]))
               """,
               ["Todo lo que la función necesita llega por el parámetro filas.", "Acumula en un dict local y devuélvelo; con una lista vacía debe devolver {}.", "Al final: return {c: round(t, 2) for c, t in totales.items()}"]),
        ]),
        lesson("Clases desde primeros principios", 30, [
            ("Una clase es un molde de datos + funciones", """
             Ya lo viste en C: un `struct` agrupa datos y las funciones reciben un puntero a él. Una **clase** junta ambas cosas en un solo lugar. `class Inventario:` define el molde; `inv = Inventario()` crea una **instancia** (un objeto concreto con sus propios datos).

             `self` es exactamente el puntero de C: la instancia sobre la que se llama el método. `inv.agregar('REF-01', 5)` es azúcar para `Inventario.agregar(inv, 'REF-01', 5)`. `__init__` es la función que prepara los datos al crear la instancia."""),
            ("Por qué no basta un dict", """
             Un dict acepta cualquier clave, cualquier valor y cualquier cambio. Una clase te deja poner **reglas**: un stock no puede quedar negativo, un SKU no puede estar vacío. La validación vive en un solo lugar (el método) en vez de repetirse en cada parte del código que toca el dict.

             `@dataclass` es para el caso común "objeto que principalmente guarda datos": escribe por ti `__init__`, `__repr__` (cómo se imprime) y `__eq__` (comparar por contenido)."""),
        ], [
            fx("python", "w02-e4", "Completa la clase Inventario: agregar(sku, n) suma unidades; retirar(sku, n) resta, pero lanza ValueError('stock insuficiente: <sku>') si no alcanza; la propiedad total devuelve la suma de todas las unidades.",
               """
               class Inventario:
                   def __init__(self):
                       self.stock: dict[str, int] = {}

                   def agregar(self, sku: str, n: int) -> None:
                       ⟦self.stock[sku] = self.stock.get(sku, 0) + n⟧

                   def retirar(self, sku: str, n: int) -> None:
                       ⟦if self.stock.get(sku, 0) < n:
                           raise ValueError(f'stock insuficiente: {sku}')
                       self.stock[sku] -= n⟧

                   @property
                   def total(self) -> int:
                       ⟦return sum(self.stock.values())⟧

               inv = Inventario()
               inv.agregar('REF-01', 5)
               inv.agregar('LIC-02', 3)
               inv.retirar('REF-01', 2)
               print(inv.stock, inv.total)
               try:
                   inv.retirar('LIC-02', 10)
               except ValueError as e:
                   print('Error:', e)
               """,
               ["self.stock es el dict de ESTA instancia; cada método lo lee o modifica.", "En retirar, valida primero y modifica después: si la regla falla, nada cambia.", "total: return sum(self.stock.values())"]),
            take("w02-e1"),
        ], bridge=("Python con clases", [
            ("inv = {'REF-01': 5}", "inv = Inventario()", "Crear"),
            ("inv['REF-01'] -= 2", "inv.retirar('REF-01', 2)", "La regla vive en el método"),
            ("def retirar(inv, sku, n)", "def retirar(self, sku, n)", "self = el primer argumento de C"),
            ("print(inv)", "@dataclass → __repr__ automático", "Cómo se imprime"),
        ], ), example={"lang": "python", "code": """
            from dataclasses import dataclass

            @dataclass
            class Factura:
                numero: str
                total: float
                anulada: bool = False

                def __post_init__(self):
                    if self.total < 0:
                        raise ValueError('total negativo')
            """, "notes": [
            ("@dataclass", "Genera __init__(numero, total, anulada=False), __repr__ y __eq__."),
            ("numero: str", "Cada atributo con su tipo: es a la vez documentación y la firma del __init__."),
            ("anulada: bool = False", "Valor por defecto: los campos con default van al final."),
            ("__post_init__", "Corre justo después del __init__ generado: el lugar para validar."),
        ]}),
        lesson("Errores, logging y tests", 35, [
            ("Las excepciones suben por la pila", """
             Cuando algo lanza una excepción, Python abandona la función actual y la que la llamó, y la siguiente... hasta encontrar un `try/except` que la atrape. Si nadie la atrapa, el programa termina con un **traceback**: la pila de llamadas, de la más externa a la más interna.

             `finally` corre **siempre**, haya error o no: ahí se cierran archivos y conexiones. Captura errores **específicos** (`except ValueError`), nunca `except: pass`, que esconde los bugs justo cuando más necesitas verlos."""),
            ("logging en vez de print", """
             `print` escribe y ya. `logging` escribe con **nivel** (DEBUG, INFO, WARNING, ERROR), hora y origen, y en producción se filtra y se envía a un sistema central. Regla: INFO para lo que pasó normalmente ("validadas 120 filas"), WARNING para lo raro pero manejado ("fila 7 descartada") y ERROR para lo que falló."""),
            ("Un test es una afirmación ejecutable", """
             Un test sigue tres pasos: **preparar** datos, **actuar** (llamar la función) y **afirmar** el resultado con `assert`. pytest busca funciones `test_*` y las corre todas. Un buen test prueba **un** comportamiento y su nombre lo dice: `test_monto_con_coma_decimal`. Con `@pytest.mark.parametrize` corres el mismo test con muchos casos: es la tabla de casos de la semana 6 en miniatura."""),
        ], [
            fx("python", "w02-e5", "Predice y luego confirma el orden: completa las tres funciones para que se imprima exactamente 'B empieza', 'C empieza', 'B finally', 'A atrapó: monto inválido'. C lanza ValueError('monto inválido'). Antes de ejecutar, predice por qué 'B finally' sale antes que el mensaje de A.",
               """
               def c():
                   print('C empieza')
                   ⟦raise ValueError('monto inválido')⟧

               def b():
                   print('B empieza')
                   try:
                       c()
                   finally:
                       ⟦print('B finally')⟧

               def a():
                   try:
                       b()
                   except ValueError as e:
                       ⟦print('A atrapó:', e)⟧

               a()
               """,
               ["La excepción nace en c, cruza b (que no la atrapa, pero ejecuta su finally) y la atrapa a.", "c lanza con raise; b imprime en el finally; a imprime en el except.", "raise ValueError('monto inválido') / print('B finally') / print('A atrapó:', e)"]),
            fx("python", "w02-e6", "Configura logging para que escriba en stdout con el formato 'NIVEL | mensaje', registra un INFO con cuántas filas se validaron y un WARNING por cada fila descartada.",
               """
               import logging, sys

               logging.basicConfig(stream=sys.stdout, level=logging.INFO, format=⟦'%(levelname)s | %(message)s'⟧, force=True)
               log = logging.getLogger('validador')

               filas = [{'monto': '120.5'}, {'monto': 'abc'}, {'monto': '80'}]
               validas = 0
               for i, f in enumerate(filas, 1):
                   try:
                       float(f['monto'])
                       validas += 1
                   except ValueError:
                       ⟦log.warning('fila %d descartada: monto %r', i, f['monto'])⟧
               ⟦log.info('validadas %d de %d filas', validas, len(filas))⟧
               """,
               ["El formato usa marcadores: %(levelname)s y %(message)s.", "log.warning(...) y log.info(...) aceptan el mensaje con %d / %r y los valores aparte (así no se arma el texto si el nivel está filtrado).", "format='%(levelname)s | %(message)s'; log.warning('fila %d descartada: monto %r', i, f['monto'])"]),
            take("w02-e2"),
            take("w02-cs"),
        ]),
    ],
    "scenario": scenario("python", "w02-sc", "El archivo que rompe la librería",
        {"de": "Paola Jara", "rol": "Jefa de tienda CUE-CENTRO · ElectroAustro", "canal": "Correo",
         "mensaje": "Probé tu validador con el archivo que bajo del SIGA en la tienda y se cae. Creo que es porque lo abro en Excel antes de mandarlo. También hay facturas repetidas porque a veces exporto dos veces. Te adjunto el archivo tal cual.",
         "criterios": ["Quitar el BOM (\\ufeff) que Excel agrega al inicio", "Detectar el separador: ; si el encabezado lo contiene, si no ,", "Montos con coma decimal (1.450,75) convertidos bien", "Facturas duplicadas: contar una sola vez (la primera aparición)", "Imprimir 'Facturas: N · Duplicadas: D · Total: T' con T redondeado a 2"]},
        "Escribe procesar(texto) para que cumpla todos los criterios del ticket e imprime su resultado.",
        """
        crudo = '\\ufefffactura;tienda;monto\\nF-1001;CUE-CENTRO;1.450,75\\nF-1002;CUE-CENTRO;80,00\\nF-1001;CUE-CENTRO;1.450,75\\nF-1003;CUE-CENTRO;2.699,97\\n'

        def a_numero(texto: str) -> float:
            return float(texto.replace('.', '').replace(',', '.'))

        def procesar(texto: str) -> str:
            ⟦texto = texto.lstrip('\\ufeff')
            lineas = [l for l in texto.splitlines() if l.strip()]
            sep = ';' if ';' in lineas[0] else ','
            vistas, duplicadas, total = set(), 0, 0.0
            for linea in lineas[1:]:
                factura, _tienda, monto = linea.split(sep)
                if factura in vistas:
                    duplicadas += 1
                    continue
                vistas.add(factura)
                total += a_numero(monto)
            return f'Facturas: {len(vistas)} · Duplicadas: {duplicadas} · Total: {round(total, 2)}'⟧

        print(procesar(crudo))
        """,
        ["Primero normaliza el texto (BOM y líneas vacías), luego decide el separador mirando solo el encabezado.", "Un set con las facturas vistas resuelve los duplicados en una pasada.", "texto.lstrip('\\ufeff'); sep = ';' if ';' in lineas[0] else ','; y acumula con a_numero(monto)."]),
}

# ═════════════════════════ SEMANA 3 · APIs ═════════════════════════
WEEKS[3] = {
    "lessons": [
        lesson("Una API por dentro", 35, [
            ("El ciclo de un servidor", """
             Un servidor web hace siempre lo mismo, en bucle: **escucha** en un puerto, **recibe** el texto HTTP, lo **parsea** (método, ruta, headers, cuerpo), busca qué función atiende esa ruta (**routing**), la ejecuta y **responde** con un estado y un cuerpo. FastAPI, Express o Spring hacen esos pasos por ti; tú escribes las funciones del medio."""),
            ("Decoradores: el truco detrás de @app.get", """
             Un **decorador** es una función que recibe una función y devuelve otra (o la misma). `@app.get('/ventas')` sobre `def listar()` equivale a `listar = app.get('/ventas')(listar)`: FastAPI anota en su tabla de rutas que `GET /ventas` lo atiende `listar`, y te devuelve la función intacta.

             Entender esto quita la magia: el framework es un diccionario de rutas más un bucle."""),
            ("Parámetros de ruta y de consulta", """
             En `/ventas/42` el `42` es un **parámetro de ruta**: identifica un recurso. En `/ventas?ciudad=Cuenca` el filtro va en la **query**. FastAPI los saca de la firma de tu función: `def obtener(id: int)` y `def listar(ciudad: str | None = None)`, y convierte y valida los tipos solo."""),
        ], [
            fx("python", "w03-e3", "Construye tu propio @app.get: completa el decorador ruta(metodo, patron) para que registre la función en RUTAS y la devuelva intacta. Luego handle ya funciona solo.",
               """
               RUTAS = {}

               def ruta(metodo, patron):
                   def registrar(funcion):
                       ⟦RUTAS[(metodo, patron)] = funcion
                       return funcion⟧
                   return registrar

               @ruta('GET', '/salud')
               def salud():
                   return 200, {'ok': True}

               @ruta('GET', '/tiendas')
               def tiendas():
                   return 200, ['CUE-CENTRO', 'UIO-NORTE']

               def handle(metodo, path):
                   f = RUTAS.get((metodo, path))
                   return f() if f else (404, {'error': 'no encontrado'})

               print(sorted(RUTAS))
               print(handle('GET', '/tiendas'))
               print(handle('POST', '/tiendas'))
               """,
               ["ruta(...) se llama primero con los argumentos y devuelve registrar; Python luego llama registrar(funcion).", "registrar debe guardar la función en el dict y devolverla (si no, salud quedaría como None).", "RUTAS[(metodo, patron)] = funcion; return funcion"]),
            take("w03-e1"),
            fx("python", "w03-e4", "Rutas con parámetros: completa coincide(patron, path) que devuelve un dict con los parámetros si el path calza con el patrón ('/ventas/{id}' con '/ventas/42' → {'id': '42'}) o None si no calza.",
               """
               def coincide(patron: str, path: str) -> dict | None:
                   ⟦partes_p, partes = patron.strip('/').split('/'), path.strip('/').split('/')
                   if len(partes_p) != len(partes):
                       return None
                   params = {}
                   for p, valor in zip(partes_p, partes):
                       if p.startswith('{') and p.endswith('}'):
                           params[p[1:-1]] = valor
                       elif p != valor:
                           return None
                   return params⟧

               print(coincide('/ventas/{id}', '/ventas/42'))
               print(coincide('/tiendas/{tienda}/ventas/{id}', '/tiendas/CUE/ventas/7'))
               print(coincide('/ventas/{id}', '/clientes/42'))
               print(coincide('/ventas/{id}', '/ventas/42/items'))
               """,
               ["Compara segmento por segmento: parte ambos por '/'.", "Si tienen distinta cantidad de segmentos, no calza. Un segmento {nombre} captura el valor; uno fijo debe ser igual.", "for p, valor in zip(partes_p, partes): si p empieza con '{' guarda params[p[1:-1]] = valor; si no y p != valor → None."]),
        ]),
        lesson("async desde primeros principios", 30, [
            ("Esperar no es trabajar", """
             Un servidor pasa la mayor parte del tiempo **esperando**: la base de datos, el LLM, el ERP del cliente. Con código normal, mientras espera una respuesta no hace nada más.

             Piensa en un mesero: el malo toma un pedido, va a la cocina y se queda parado hasta que sale el plato. El bueno toma el pedido, lo deja en cocina y atiende otra mesa mientras tanto. El **event loop** de `asyncio` es ese mesero: un solo hilo que salta entre tareas cada vez que una tiene que esperar."""),
            ("Corrutinas y await", """
             `async def` define una **corrutina**: llamarla no la ejecuta, crea una tarea pendiente. `await` dice "aquí voy a esperar; mientras tanto, atiende otra cosa". `asyncio.gather` lanza varias y espera a todas.

             async ayuda cuando el tiempo se va **esperando E/S** (red, disco). No acelera cálculos de CPU: sumar un millón de números tarda lo mismo con o sin async."""),
        ], [
            take("w03-e2"),
            fx("python", "w03-e5", "Mira el event loop en acción: completa tarea para que imprima '<nombre>: paso <i>' y ceda el control con await asyncio.sleep(0) en cada paso. Al correr las dos con gather, los pasos se intercalan.",
               """
               import asyncio

               async def tarea(nombre, pasos):
                   for i in range(1, pasos + 1):
                       ⟦print(f'{nombre}: paso {i}')
                       await asyncio.sleep(0)⟧

               await asyncio.gather(tarea('consulta ERP', 3), tarea('llamada LLM', 2))
               print('las dos terminaron')
               """,
               ["Cada await asyncio.sleep(0) le dice al event loop: 'puedes atender otra tarea'.", "Dentro del for: un print y luego el await.", "Sin el await, cada tarea correría completa antes que la otra."]),
            quiz("w03-q3", "¿En cuál caso async/await te da un beneficio real?",
                 ["Consultar el stock de 40 tiendas en la API del ERP, cada consulta tarda 300 ms en responder",
                  "Calcular el promedio de 10 millones de montos ya cargados en memoria",
                  "Ordenar una lista grande",
                  "Convertir un CSV a JSON en memoria"], 0,
                 "Las 40 consultas pasan casi todo su tiempo esperando la red: con gather se esperan a la vez (~300 ms en vez de 12 s). Los otros casos son CPU pura: async no los acelera."),
        ]),
        lesson("Configuración y secretos", 20, [
            ("La configuración vive afuera del código", """
             El mismo código corre en tu máquina, en CI y en el servidor del cliente, con distintas URLs, claves y bases. Esos valores **no** van en el código: van en **variables de entorno** que cada ambiente define. Python las lee con `os.environ`.

             Localmente se guardan en un archivo `.env` (en `.gitignore`) que una librería carga al arrancar. En producción las inyecta la plataforma (Vercel, Railway, el servidor del cliente)."""),
            ("Fallar al arrancar, no a las 3 a. m.", """
             Si falta la clave del LLM, es mejor que el servicio **no arranque** con un mensaje claro que descubrirlo cuando el primer usuario hace una pregunta. Por eso la configuración se lee y valida **una vez, al inicio**, y se reporta todo lo que falta de una sola vez."""),
        ], [
            take("w03-q1"),
            take("w03-q2"),
            fx("python", "w03-e6", "Completa cargar_config(env): exige LLM_API_KEY y ERP_URL (si faltan, lanza ValueError('faltan: A, B') con todas las que falten, en orden alfabético), toma TIMEOUT_S como float con default 10.0 y devuelve un dict. Recibe el entorno como parámetro para poder probarla.",
               """
               def cargar_config(env: dict) -> dict:
                   ⟦faltan = sorted(k for k in ('LLM_API_KEY', 'ERP_URL') if not env.get(k))
                   if faltan:
                       raise ValueError('faltan: ' + ', '.join(faltan))
                   return {'llm_api_key': env['LLM_API_KEY'], 'erp_url': env['ERP_URL'],
                           'timeout_s': float(env.get('TIMEOUT_S', 10.0))}⟧

               print(cargar_config({'LLM_API_KEY': 'sk-x', 'ERP_URL': 'http://siga.local', 'TIMEOUT_S': '5'}))
               print(cargar_config({'LLM_API_KEY': 'sk-x', 'ERP_URL': 'http://siga.local'}))
               try:
                   cargar_config({'TIMEOUT_S': '5'})
               except ValueError as e:
                   print('No arranca:', e)
               """,
               ["Junta primero TODAS las variables que faltan y recién después decide.", "env.get(k) devuelve None si falta: úsalo con sorted(... if not env.get(k)).", "Las variables de entorno siempre llegan como texto: float(env.get('TIMEOUT_S', 10.0))."]),
        ]),
    ],
    "scenario": scenario("python", "w03-sc", "El contrato con el SIGA",
        {"de": "Diego Ordóñez", "rol": "Jefe de TI · ElectroAustro", "canal": "Reunión (acta)",
         "mensaje": "Acordamos que el SIGA llamará a tu validador por API cada noche. El contrato: POST /validar recibe {\"filas\": [...]} con factura y monto. Si todas las filas son válidas, responde 200 con el total. Si alguna falla, 422 con la lista de errores por factura, para que el SIGA las marque.",
         "criterios": ["Fila válida: factura no vacía y monto numérico > 0", "200 → {'filas': N, 'total': T} (T redondeado a 2)", "422 → {'errores': [{'factura': F, 'motivo': M}, ...]} con motivo 'factura vacía' o 'monto inválido'", "Método distinto de POST → 405 {'error': 'método no permitido'}"]},
        "Implementa validar(metodo, cuerpo) según el contrato.",
        """
        def validar(metodo: str, cuerpo: dict) -> tuple[int, dict]:
            ⟦if metodo != 'POST':
                return 405, {'error': 'método no permitido'}
            errores, total = [], 0.0
            for fila in cuerpo.get('filas', []):
                factura = fila.get('factura', '')
                if not factura:
                    errores.append({'factura': factura, 'motivo': 'factura vacía'})
                    continue
                try:
                    monto = float(fila.get('monto'))
                    if monto <= 0:
                        raise ValueError
                except (TypeError, ValueError):
                    errores.append({'factura': factura, 'motivo': 'monto inválido'})
                    continue
                total += monto
            if errores:
                return 422, {'errores': errores}
            return 200, {'filas': len(cuerpo['filas']), 'total': round(total, 2)}⟧

        print(validar('POST', {'filas': [{'factura': 'F-1', 'monto': '120.50'}, {'factura': 'F-2', 'monto': 80}]}))
        print(validar('POST', {'filas': [{'factura': 'F-1', 'monto': 'abc'}, {'factura': '', 'monto': 10}, {'factura': 'F-3', 'monto': -5}]}))
        print(validar('GET', {}))
        """,
        ["Primero el método, después cada fila; acumula errores en vez de detenerte en el primero.", "float(None) lanza TypeError y float('abc') ValueError: captura ambos; un monto <= 0 también es inválido.", "Al final: si hay errores → 422 con la lista; si no → 200 con filas y total redondeado."]),
}

# ═════════════════════════ SEMANA 4 · Modelos de lenguaje ═════════════════════════
WEEKS[4] = {
    "lessons": [
        lesson("Qué es un LLM (lo justo para trabajar con uno)", 30, [
            ("Predice el siguiente token", """
             Un LLM hace una sola cosa: dado un texto, predice el siguiente **token** (un trozo de palabra), lo agrega y repite. Todo lo demás —responder preguntas, escribir JSON, llamar herramientas— sale de esa predicción repetida. Por eso puede equivocarse con total seguridad: no consulta datos, genera texto probable.

             Un token es aproximadamente ¾ de una palabra en inglés; en español suele haber algo más de tokens por palabra. Se paga por token de entrada y de salida."""),
            ("No tiene memoria entre llamadas", """
             La API es **sin estado**: cada llamada envía la conversación completa (el system prompt, los mensajes anteriores y el nuevo). El "recuerdo" del chat es tu código reenviando el historial.

             Dos consecuencias prácticas: el costo crece con cada turno, y existe un límite, la **ventana de contexto**. Cuando la conversación no cabe, tu código decide qué recortar, y normalmente conserva el system prompt y los mensajes más recientes."""),
            ("Temperatura y system prompt", """
             La **temperatura** controla cuánto azar hay al elegir tokens: baja (0–0,3) para extraer datos y clasificar, más alta para redactar. El **system prompt** fija el rol, las reglas y el formato. Para un FDE, el prompt es código: se versiona, se prueba con evals y se cambia con cuidado."""),
        ], [
            quiz("w04-q2", "El chat del piloto 'olvida' lo que el usuario dijo hace dos mensajes. ¿Dónde está el bug más probable?",
                 ["En tu código: no se está reenviando el historial completo en cada llamada", "En el modelo, que tiene mala memoria", "En la temperatura, que está muy alta", "En el streaming"], 0,
                 "La API no guarda nada entre llamadas. Si el modelo no ve un mensaje, es porque tu código no lo envió."),
            fx("python", "w04-e4", "La conversación ya no cabe en la ventana. Completa recortar(mensajes, limite): conserva siempre el primero (system) y agrega los más recientes hacia atrás mientras la suma de tokens estimados (len(texto) // 4) no pase el límite. Devuelve los mensajes en orden original.",
               """
               def tokens(m):
                   return len(m['content']) // 4

               def recortar(mensajes, limite):
                   ⟦system, resto = mensajes[0], mensajes[1:]
                   usados = tokens(system)
                   elegidos = []
                   for m in reversed(resto):
                       if usados + tokens(m) > limite:
                           break
                       elegidos.append(m)
                       usados += tokens(m)
                   return [system] + list(reversed(elegidos))⟧

               conversacion = [
                   {'role': 'system', 'content': 'Eres el asistente de inventario de ElectroAustro.' * 2},
                   {'role': 'user', 'content': 'Stock de licuadoras en Cuenca' * 3},
                   {'role': 'assistant', 'content': 'Hay 12 en CUE-CENTRO y 4 en CUE-MALL.' * 3},
                   {'role': 'user', 'content': '¿Y en Loja?' * 2},
                   {'role': 'assistant', 'content': 'En LOJ-CENTRO hay 3.' * 2},
                   {'role': 'user', 'content': '¿Cuándo llega más?'},
               ]
               for m in recortar(conversacion, 70):
                   print(m['role'], tokens(m))
               """,
               ["El system prompt va siempre; el resto se elige desde el final hacia atrás.", "Recorre reversed(resto) y detente en cuanto el siguiente mensaje no quepa.", "Devuelve [system] + list(reversed(elegidos)) para recuperar el orden original."]),
            take("w04-q1"),
        ]),
        lesson("Pedir datos, no prosa", 30, [
            ("Salida estructurada", """
             Para que el código pueda usar la respuesta, le pides al modelo **JSON con un esquema** (qué campos, de qué tipo). Los SDK modernos lo facilitan, pero la regla de oro no cambia: **valida siempre**. El modelo puede omitir un campo, inventar otro o poner un número como texto."""),
            ("Validar y reintentar con el error", """
             Cuando la validación falla, el patrón profesional no es reintentar a ciegas: es **devolverle el error al modelo** ("el campo total debe ser número") y pedirle que corrija. Con un tope de intentos; si se agota, el caso va a revisión humana. Así un 95% se resuelve solo y el 5% llega a una persona con contexto."""),
        ], [
            take("w04-e2"),
            fx("python", "w04-e5", "Completa extraer_con_reintentos: llama al modelo, valida con validar(); si falla, agrega al historial un mensaje user con 'Corrige: <error>' y reintenta, hasta MAX intentos. Imprime 'intento N: <ok|error>' en cada vuelta y devuelve los datos o None.",
               """
               import json

               RESPUESTAS = ['{"proveedor": "Indurama", "total": "1.450,75"}', '{"proveedor": "Indurama", "total": 1450.75}']
               MAX = 3

               def modelo(historial):  # simulado: mejora cuando recibe la corrección
                   return RESPUESTAS[min(sum(1 for m in historial if m['content'].startswith('Corrige')), 1)]

               def validar(texto):
                   datos = json.loads(texto)
                   if not isinstance(datos.get('total'), (int, float)):
                       raise ValueError('total debe ser número, sin separadores de miles')
                   return datos

               def extraer_con_reintentos(pedido):
                   historial = [{'role': 'user', 'content': pedido}]
                   ⟦for n in range(1, MAX + 1):
                       texto = modelo(historial)
                       try:
                           datos = validar(texto)
                           print(f'intento {n}: ok')
                           return datos
                       except ValueError as e:
                           print(f'intento {n}: {e}')
                           historial.append({'role': 'assistant', 'content': texto})
                           historial.append({'role': 'user', 'content': f'Corrige: {e}'})
                   return None⟧

               print(extraer_con_reintentos('Extrae proveedor y total de la factura adjunta.'))
               """,
               ["Un for de 1 a MAX con try/except ValueError dentro.", "Si falla: agrega la respuesta del modelo como 'assistant' y la corrección como 'user' antes de reintentar.", "Si valida: imprime 'intento N: ok' y return datos; tras el for, return None."]),
        ]),
        lesson("Herramientas y costos", 25, [
            ("El modelo pide, tu código ejecuta", """
             En **tool use** describes herramientas (nombre, descripción, esquema JSON de sus parámetros). Cuando el modelo necesita un dato, en vez de inventarlo responde con un bloque `tool_use`: "llama a `stock` con `{\"sku\": \"REF-01\"}`". Tu código la ejecuta y devuelve un `tool_result`. El modelo nunca toca tus sistemas: tú decides qué se ejecuta."""),
            ("El costo es aritmética", """
             Costo = tokens de entrada × precio de entrada + tokens de salida × precio de salida. En un agente, cada vuelta del bucle reenvía el historial, así que una pregunta puede costar 5 llamadas. Medir el costo por consulta desde el primer día evita la sorpresa en la factura del mes."""),
        ], [
            take("w04-e3"),
            take("w04-e1"),
        ]),
    ],
    "scenario": scenario("python", "w04-sc", "Correos de proveedores",
        {"de": "Carla Vélez", "rol": "Gerente de Operaciones · ElectroAustro", "canal": "Correo",
         "mensaje": "Cada semana recibimos decenas de correos de proveedores con facturas en el cuerpo del mensaje y alguien las pasa a mano al SIGA. ¿Tu sistema puede sacar proveedor, número y total, y avisarnos cuáles necesitan revisión?",
         "criterios": ["Para cada correo, valida la salida del modelo: proveedor (texto), numero (texto), total (número > 0)", "Las válidas suman por proveedor: 'Proveedor: total' en orden alfabético", "Las inválidas: 'Revisar: <id> (<motivo>)' con el primer campo que falla", "Al final: 'Automáticas: X/Y'"]},
        "Procesa las salidas del modelo para los correos de la semana.",
        """
        import json

        salidas_modelo = {
            'correo-01': '{"proveedor": "Indurama", "numero": "001-245", "total": 1450.75}',
            'correo-02': '{"proveedor": "Mabe", "numero": "F-88", "total": 899.0}',
            'correo-03': '{"proveedor": "Indurama", "numero": "001-246", "total": "pendiente"}',
            'correo-04': 'No encontré una factura en este correo.',
            'correo-05': '{"proveedor": "Mabe", "numero": "F-91", "total": 320.5}',
        }
        ⟦def validar(texto):
            try:
                d = json.loads(texto)
            except json.JSONDecodeError:
                return None, 'no es JSON'
            for campo in ('proveedor', 'numero'):
                if not isinstance(d.get(campo), str) or not d[campo]:
                    return None, f'{campo} inválido'
            if not isinstance(d.get('total'), (int, float)) or d['total'] <= 0:
                return None, 'total inválido'
            return d, None

        totales, revisar = {}, []
        for cid, texto in salidas_modelo.items():
            d, motivo = validar(texto)
            if motivo:
                revisar.append(f'Revisar: {cid} ({motivo})')
            else:
                totales[d['proveedor']] = totales.get(d['proveedor'], 0) + d['total']
        for p in sorted(totales):
            print(f'{p}: {round(totales[p], 2)}')
        for r in revisar:
            print(r)
        print(f'Automáticas: {len(salidas_modelo) - len(revisar)}/{len(salidas_modelo)}')⟧
        """,
        ["Una función validar que devuelva (datos, None) o (None, motivo) te deja tratar cada correo igual.", "json.loads falla con texto que no es JSON (json.JSONDecodeError): ese también es un motivo de revisión.", "Acumula totales por proveedor solo con las válidas; imprime totales ordenados, luego los 'Revisar', luego el conteo."]),
}

# ═════════════════════════ SEMANA 5 · Agentes y MCP ═════════════════════════
WEEKS[5] = {
    "lessons": [
        lesson("El bucle del agente", 30, [
            ("Un agente es un while con un LLM adentro", """
             Quita la palabra de moda y queda esto: **mientras** el modelo pida herramientas, ejecútalas y devuélvele los resultados; cuando responda con texto, termina. El "razonamiento" ocurre en el modelo; la **seguridad, los límites y los datos** viven en tu bucle.

             El historial crece en cada vuelta (pregunta, pedido de herramienta, resultado, nuevo pedido...). Por eso un agente con muchas vueltas es más caro y más lento, y por eso siempre lleva un **tope de pasos**."""),
            ("Errores de herramienta: devuélvelos, no explotes", """
             Si una herramienta falla (el ERP no responde, el SKU no existe), lo profesional es devolverle al modelo un resultado con el error en lenguaje claro: "no existe el SKU REF-99". Muchas veces el modelo corrige solo (pregunta por otro SKU o avisa al usuario). Si tu bucle explota con la excepción, el usuario solo ve un 500."""),
        ], [
            take("w05-e1"),
            quiz("w05-q3", "Tu agente a veces da 15 vueltas pidiendo la misma herramienta. ¿Qué cambio es el más importante primero?",
                 ["Un tope de pasos en el bucle y registrar la traza para ver por qué repite", "Subir la temperatura", "Quitar el system prompt", "Pasar a un modelo más grande sin investigar"], 0,
                 "El tope evita el daño (costo y espera) mientras investigas. La traza normalmente muestra la causa: un resultado de herramienta que el modelo no entiende, o una descripción ambigua."),
        ]),
        lesson("Herramientas bien diseñadas y seguras", 35, [
            ("El modelo solo ve nombre, descripción y esquema", """
             El modelo no lee tu código: decide qué herramienta usar a partir de su **nombre**, su **descripción** y el **esquema JSON** de sus parámetros. Una descripción que dice qué devuelve, en qué unidades y cuándo usarla vale más que cualquier truco de prompt.

             Los SDK generan ese esquema a partir de tu función (nombres de parámetros y type hints). Es lo mismo que hace FastAPI con tus endpoints."""),
            ("Mínimo privilegio", """
             Una herramienta de lectura sobre una vista acotada es de bajo riesgo. Una herramienta que escribe, o que ejecuta SQL libre, necesita guardarraíles en **tu** código: validar la entrada, usar un usuario de base de solo lectura, limitar filas. El prompt no es un control de seguridad."""),
        ], [
            take("w05-q1"),
            fx("python", "w05-e4", "Así arman los SDK el esquema de una herramienta: completa esquema(funcion) usando inspect para producir {'name', 'description', 'input_schema': {'type': 'object', 'properties': {...}, 'required': [...]}}. Mapea str→'string', int→'integer', float→'number'; un parámetro sin default es requerido.",
               """
               import inspect, json

               TIPOS = {str: 'string', int: 'integer', float: 'number'}

               def ventas_por_periodo(ciudad: str, desde: str, hasta: str, top: int = 5):
                   \"\"\"Monto vendido (USD) por tienda de una ciudad entre dos fechas ISO.\"\"\"

               def esquema(funcion):
                   ⟦firma = inspect.signature(funcion)
                   props, requeridos = {}, []
                   for nombre, p in firma.parameters.items():
                       props[nombre] = {'type': TIPOS[p.annotation]}
                       if p.default is inspect.Parameter.empty:
                           requeridos.append(nombre)
                   return {'name': funcion.__name__, 'description': inspect.getdoc(funcion),
                           'input_schema': {'type': 'object', 'properties': props, 'required': requeridos}}⟧

               print(json.dumps(esquema(ventas_por_periodo), ensure_ascii=False, indent=1))
               """,
               ["inspect.signature(f).parameters te da cada parámetro con su .annotation y su .default.", "Si p.default is inspect.Parameter.empty, el parámetro es obligatorio.", "La descripción sale del docstring: inspect.getdoc(funcion); el nombre de funcion.__name__."]),
            take("w05-e3"),
            take("w05-e2"),
        ]),
        lesson("MCP: herramientas para cualquier cliente", 20, [
            ("Un enchufe estándar", """
             Sin un estándar, cada app de IA integra cada herramienta a su manera. **MCP** (Model Context Protocol) separa los roles: un **servidor MCP** expone herramientas, recursos y prompts; cualquier **cliente MCP** (Claude, un IDE, tu propia app) los descubre y los usa. Escribes la integración con el ERP una vez y sirve en todos lados.

             Por debajo es JSON-RPC: mensajes `tools/list` y `tools/call`. En la semana 15 lo construyes a mano en TypeScript."""),
        ], [
            take("w05-q2"),
        ]),
    ],
    "scenario": scenario("python", "w05-sc", "La pregunta de la jefa de tienda",
        {"de": "Paola Jara", "rol": "Jefa de tienda CUE-CENTRO · ElectroAustro", "canal": "Chat del piloto",
         "mensaje": "¿Cuántas licuadoras LIC-02 tengo en Cuenca y cuándo me llegan más? Un cliente está esperando.",
         "criterios": ["Ejecuta las herramientas que pide el modelo simulado; si una herramienta lanza KeyError, devuelve al modelo {'error': 'no existe <valor>'} en vez de cortar", "Imprime cada paso como 'paso N: herramienta(input) -> resultado'", "Imprime la respuesta final con 'respuesta: ...'", "Tope de 6 pasos"]},
        "Completa el bucle del agente para responder a Paola.",
        """
        STOCK = {('LIC-02', 'CUE-CENTRO'): 3, ('LIC-02', 'CUE-MALL'): 0}
        TRANSITO = {'LIC-02': {'cantidad': 20, 'llega': '2026-12-09'}}

        def stock_tienda(sku, tienda):
            return STOCK[(sku, tienda)]

        def en_transito(sku):
            return TRANSITO[sku]

        HERRAMIENTAS = {'stock_tienda': stock_tienda, 'en_transito': en_transito}
        GUION = [
            {'tool': 'stock_tienda', 'input': {'sku': 'LIC-02', 'tienda': 'CUE-CENTRO'}},
            {'tool': 'stock_tienda', 'input': {'sku': 'LIC-02', 'tienda': 'CUE-NORTE'}},
            {'tool': 'en_transito', 'input': {'sku': 'LIC-02'}},
            {'text': 'Tienes 3 LIC-02 en CUE-CENTRO. Llegan 20 más el 9 de diciembre.'},
        ]

        def modelo(historial):
            return GUION[sum(1 for m in historial if m['role'] == 'tool')]

        historial = [{'role': 'user', 'content': '¿Cuántas LIC-02 tengo en Cuenca y cuándo llegan más?'}]
        ⟦for paso in range(1, 7):
            r = modelo(historial)
            if 'text' in r:
                print('respuesta:', r['text'])
                break
            try:
                resultado = HERRAMIENTAS[r['tool']](**r['input'])
            except KeyError as e:
                resultado = {'error': f'no existe {e.args[0]}'}
            print(f"paso {paso}: {r['tool']}({r['input']}) -> {resultado}")
            historial.append({'role': 'tool', 'content': resultado})
        else:
            print('tope de pasos')⟧
        """,
        ["Es el bucle de la lección 1 con un try/except alrededor de la ejecución de la herramienta.", "STOCK[('LIC-02', 'CUE-NORTE')] lanza KeyError; e.args[0] es la clave que faltó.", "En el except: resultado = {'error': f'no existe {e.args[0]}'}; luego imprime y agrega al historial igual que un resultado normal."]),
}

# ═════════════════════════ SEMANA 6 · Evaluación y robustez ═════════════════════════
WEEKS[6] = {
    "lessons": [
        lesson("Evals: medir antes de opinar", 30, [
            ("Un eval es un test para algo que no es determinista", """
             Con una función normal, `assert f(2) == 4` basta. Un agente puede responder "3.826 USD", "USD 3826" o "Cuenca vendió 3826 dólares" y las tres están bien. Un **eval** es un conjunto de casos (entrada, expectativa) más un **calificador** que decide si la salida cumple. La métrica es la tasa de acierto, y lo que la hace útil es correrla **antes y después de cada cambio**."""),
            ("Calificadores", """
             Del más estricto al más flexible: **igualdad exacta** (códigos, SKUs), **normalizada** (minúsculas, sin espacios), **contiene** (la respuesta menciona el dato clave), **numérica con tolerancia** (extraer el número y comparar con un margen) y, para texto libre, **LLM como juez** con una rúbrica. Elige el más estricto que no castigue respuestas correctas."""),
        ], [
            take("w06-e1"),
            fx("python", "w06-e3", "Implementa tres calificadores y aplícalos a cada caso. numerico extrae el primer número del texto (admite punto de miles: '3.826' → 3826) y acepta un error de hasta 1%. Imprime 'id: exacto/contiene/numerico' con True/False.",
               """
               import re

               def exacto(salida, esperado):
                   ⟦return salida.strip().lower() == esperado.strip().lower()⟧

               def contiene(salida, esperado):
                   ⟦return esperado.lower() in salida.lower()⟧

               def numerico(salida, esperado, tol=0.01):
                   ⟦m = re.search(r'\\d[\\d.]*', salida)
                   if not m:
                       return False
                   valor = float(m.group().replace('.', ''))
                   return abs(valor - float(esperado)) <= tol * float(esperado)⟧

               casos = [
                   ('c1', 'Cuenca vendió 3.826 dólares', '3826'),
                   ('c2', 'cuenca', 'Cuenca'),
                   ('c3', 'Alrededor de 3.800', '3826'),
                   ('c4', 'No tengo ese dato', '3826'),
               ]
               for cid, salida, esperado in casos:
                   print(f'{cid}: {exacto(salida, esperado)}/{contiene(salida, esperado)}/{numerico(salida, esperado)}')
               """,
               ["exacto y contiene son de una línea cada uno, normalizando mayúsculas.", "Para numerico: re.search(r'\\d[\\d.]*', salida) encuentra '3.826'; quita los puntos de miles antes de float().", "La tolerancia es relativa: abs(valor - esperado) <= tol * esperado."]),
        ]),
        lesson("Robustez: reintentos y límites de tiempo", 30, [
            ("Fallar es normal; fallar mal no", """
             En producción, las dependencias fallan: el LLM devuelve 429 o 529 por saturación, el ERP tarda, la red corta. Hay errores **transitorios** (reintentar ayuda) y **permanentes** (un 400: reintentar es repetir el error). Los reintentos llevan **backoff exponencial**, para no empeorar una saturación, y todo llamado externo lleva **timeout**."""),
        ], [
            take("w06-e2"),
            take("w06-q1"),
            fx("python", "w06-e4", "Ponle límite de tiempo a una consulta lenta con asyncio.wait_for. Si se agota, imprime 'timeout en <nombre>: uso el último valor conocido (<valor>)'; si no, imprime el resultado.",
               """
               import asyncio

               CACHE = {'stock_cuenca': 15}

               async def consultar(nombre, demora):
                   await asyncio.sleep(demora)
                   return {'stock_cuenca': 12, 'stock_quito': 30}[nombre]

               async def con_limite(nombre, demora, limite=0.05):
                   ⟦try:
                       valor = await asyncio.wait_for(consultar(nombre, demora), timeout=limite)
                       print(f'{nombre}: {valor}')
                   except asyncio.TimeoutError:
                       print(f'timeout en {nombre}: uso el último valor conocido ({CACHE[nombre]})')⟧

               await con_limite('stock_quito', 0)
               await con_limite('stock_cuenca', 0.5)
               """,
               ["asyncio.wait_for(corrutina, timeout=segundos) lanza asyncio.TimeoutError si se pasa.", "Envuelve el await en try/except asyncio.TimeoutError.", "En el except usa CACHE[nombre] como respaldo; decidir el respaldo es una decisión de producto, no técnica."]),
        ]),
        lesson("Trazas: reconstruir lo que pasó", 30, [
            ("Si no está en la traza, no pasó", """
             Cuando el cliente dice "el agente respondió mal el martes", necesitas reconstruir esa conversación: qué preguntó, qué herramientas se llamaron, qué devolvieron, cuántos tokens y cuánto tardó cada paso. Una **traza** es esa secuencia de eventos, normalmente como **JSON por línea** (JSON Lines) con un identificador común por conversación."""),
        ], [
            fx("python", "w06-e5", "Analiza la traza en JSON Lines: imprime la duración de cada paso como 'tipo nombre: N ms', luego 'Total: X ms · Tokens: Y' y 'Más lento: <nombre>'.",
               '''
               import json

               traza = """{"conv": "c-77", "tipo": "llm", "nombre": "planificar", "ms": 820, "tokens": 1450}
               {"conv": "c-77", "tipo": "tool", "nombre": "stock_tienda", "ms": 2310, "tokens": 0}
               {"conv": "c-77", "tipo": "llm", "nombre": "responder", "ms": 640, "tokens": 1890}"""

               eventos = [json.loads(l) for l in traza.splitlines()]
               ⟦for e in eventos:
                   print(f"{e['tipo']} {e['nombre']}: {e['ms']} ms")
               print(f"Total: {sum(e['ms'] for e in eventos)} ms · Tokens: {sum(e['tokens'] for e in eventos)}")
               print(f"Más lento: {max(eventos, key=lambda e: e['ms'])['nombre']}")⟧
               ''',
               ["Cada línea es un JSON independiente: por eso se parsea línea por línea.", "sum(...) para total y tokens; max(eventos, key=...) para el más lento.", "print(f\"Más lento: {max(eventos, key=lambda e: e['ms'])['nombre']}\")"]),
            take("w06-cs"),
        ]),
    ],
    "scenario": scenario("python", "w06-sc", "\"El agente dijo que había stock\"",
        {"de": "Carla Vélez", "rol": "Gerente de Operaciones · ElectroAustro", "canal": "Llamada",
         "mensaje": "Ayer el agente le dijo a un vendedor de Machala que había 5 televisores en bodega. Fueron y no había ninguno. Necesito saber qué pasó antes de que la gerencia apague el piloto.",
         "criterios": ["Encuentra en la traza la llamada de herramienta cuyo dato tenía más de 24 horas de antigüedad al momento de la pregunta", "Imprime 'Causa: <herramienta> devolvió datos de hace N horas (<fecha_dato>)'", "Imprime 'Mitigación: rechazar datos con más de 24 h y avisar al usuario'"]},
        "Analiza la traza de la conversación problemática.",
        """
        from datetime import datetime

        pregunta_en = datetime.fromisoformat('2026-12-15T16:20:00')
        traza = [
            {'paso': 1, 'herramienta': 'buscar_sku', 'resultado': {'sku': 'TV-55'}, 'actualizado': '2026-12-15T16:19:58'},
            {'paso': 2, 'herramienta': 'stock_bodega', 'resultado': {'MCH': 5}, 'actualizado': '2026-12-13T07:05:00'},
            {'paso': 3, 'herramienta': 'precio', 'resultado': {'pvp': 649.0}, 'actualizado': '2026-12-15T06:00:00'},
        ]
        ⟦for paso in traza:
            actualizado = datetime.fromisoformat(paso['actualizado'])
            horas = (pregunta_en - actualizado).total_seconds() / 3600
            if horas > 24:
                print(f"Causa: {paso['herramienta']} devolvió datos de hace {horas:.0f} horas ({paso['actualizado']})")
        print('Mitigación: rechazar datos con más de 24 h y avisar al usuario')⟧
        """,
        ["La antigüedad es la diferencia entre la hora de la pregunta y la de actualización del dato.", "(pregunta_en - actualizado) es un timedelta; .total_seconds() / 3600 lo pasa a horas.", "Imprime solo los pasos con más de 24 h y después la mitigación."]),
}
