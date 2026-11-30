"""Fase 1 · Python de producción y Bash (semanas 1 a 6)."""
from helpers import py, sql, quiz, case

LESSONS = {}

# ───────────────────────── Semana 1 · Terminal y entorno ─────────────────────────
LESSONS[1] = {
    "theory": [
        "Un pipe (|) conecta la salida de un comando con la entrada del siguiente: cada comando hace una sola cosa bien.",
        "grep filtra líneas, cut extrae columnas, sort ordena, uniq -c cuenta repetidos contiguos (por eso va después de sort) y wc -l cuenta líneas.",
        "Variables: NOMBRE=valor sin espacios alrededor del =; \"$NOMBRE\" se expande, '$NOMBRE' no.",
        "set -euo pipefail al inicio de un script: falla rápido en vez de seguir con errores silenciosos.",
        "Flujo de equipo: una rama por cambio (git switch -c), commits pequeños y pull request; uv crea el entorno y el lockfile (uv init, uv add, uv run).",
    ],
    "items": [
        quiz("w01-q1", "¿Qué imprime este pipeline sobre un CSV con encabezado y 5 ventas, 3 de ellas en Cuenca?",
             ["3", "Las 3 líneas completas de Cuenca", "5", "Cuenca"], 0,
             "grep deja pasar solo las líneas que contienen 'Cuenca' y wc -l cuenta cuántas llegan: imprime un número, no las líneas.",
             snippet="cat ventas.csv | grep Cuenca | wc -l", lang="bash"),
        quiz("w01-q2", "¿Qué imprime la última línea?",
             ["proyecto-$NOMBRE", "proyecto-pct", "proyecto-", "Error: variable no definida"], 0,
             "Las comillas simples son literales: no expanden variables. Con comillas dobles (\"proyecto-$NOMBRE\") imprimiría proyecto-pct.",
             snippet="""
             NOMBRE=pct
             echo "proyecto-$NOMBRE"
             echo 'proyecto-$NOMBRE'
             """, lang="bash"),
        quiz("w01-q3", "Tu script de scaffolding empieza con esta línea. ¿Qué gana?",
             ["Se detiene ante el primer comando que falla, ante variables no definidas y ante fallas dentro de un pipe",
              "Corre más rápido porque desactiva el modo interactivo",
              "Imprime cada comando antes de ejecutarlo",
              "Permite usar sintaxis de Python dentro de Bash"], 0,
             "-e corta ante un error, -u trata las variables no definidas como error y pipefail hace que un pipe falle si falla cualquiera de sus partes. Imprimir cada comando es set -x.",
             snippet="#!/usr/bin/env bash\nset -euo pipefail", lang="bash"),
        quiz("w01-q4", "Quieres proponer un cambio al repositorio de tu equipo. ¿Cuál es el orden correcto?",
             ["git switch -c feat/validador → commits → git push -u origin feat/validador → abrir pull request",
              "git commit en main → git push → avisar por chat",
              "git push -u origin main → git switch -c feat/validador → abrir pull request",
              "Abrir pull request → git switch -c feat/validador → commits"], 0,
             "La rama nace antes del trabajo; el pull request se abre desde la rama ya publicada, para que alguien revise antes de que entre a main.",
             lang="bash"),
        py("w01-e1", "Reproduce en Python el pipeline `grep Cuenca ventas.csv | wc -l`: imprime cuántas líneas contienen 'Cuenca'.",
           """
           lineas = [
               'fecha,ciudad,monto',
               '2026-12-01,Cuenca,120.5',
               '2026-12-01,Quito,80.0',
               '2026-12-02,Cuenca,45.0',
               '2026-12-02,Guayaquil,300.0',
               '2026-12-03,Cuenca,99.9',
           ]
           """,
           """
           lineas = [
               'fecha,ciudad,monto',
               '2026-12-01,Cuenca,120.5',
               '2026-12-01,Quito,80.0',
               '2026-12-02,Cuenca,45.0',
               '2026-12-02,Guayaquil,300.0',
               '2026-12-03,Cuenca,99.9',
           ]
           print(sum(1 for l in lineas if 'Cuenca' in l))
           """,
           ["grep = filtrar; wc -l = contar lo que quedó.", "Un generador con if y sum(1 for ...) cuenta sin crear lista.", "print(sum(1 for l in lineas if 'Cuenca' in l))"]),
        py("w01-e2", "Ahora `tail -n +2 ventas.csv | cut -d, -f2 | sort | uniq -c`: salta el encabezado, toma la ciudad y cuenta cuántas veces aparece cada una. Imprime una línea por ciudad, en orden alfabético, con el formato '3 Cuenca'.",
           """
           lineas = [
               'fecha,ciudad,monto',
               '2026-12-01,Cuenca,120.5',
               '2026-12-01,Quito,80.0',
               '2026-12-02,Cuenca,45.0',
               '2026-12-02,Guayaquil,300.0',
               '2026-12-03,Cuenca,99.9',
           ]
           """,
           """
           lineas = [
               'fecha,ciudad,monto',
               '2026-12-01,Cuenca,120.5',
               '2026-12-01,Quito,80.0',
               '2026-12-02,Cuenca,45.0',
               '2026-12-02,Guayaquil,300.0',
               '2026-12-03,Cuenca,99.9',
           ]
           conteo = {}
           for l in lineas[1:]:
               ciudad = l.split(',')[1]
               conteo[ciudad] = conteo.get(ciudad, 0) + 1
           for ciudad in sorted(conteo):
               print(f'{conteo[ciudad]} {ciudad}')
           """,
           ["Cada comando del pipe es un paso: saltar, extraer, ordenar, contar.", "lineas[1:] salta el encabezado y l.split(',')[1] es el cut -f2.", "Cuenta con un dict y recorre sorted(conteo) para imprimir f'{n} {ciudad}'."]),
    ],
}

# ───────────────────────── Semana 2 · Python tipado y probado ─────────────────────────
LESSONS[2] = {
    "theory": [
        "Los type hints documentan el contrato (def f(x: int) -> str), pero Python NO los hace cumplir en ejecución: eso lo hacen mypy/pyright (estático) o Pydantic (en ejecución).",
        "@dataclass genera __init__, __repr__ y __eq__; __post_init__ es el lugar natural para validar.",
        "Excepciones propias (class VentaInvalida(ValueError)) hacen los errores precisos de capturar y fáciles de buscar en los logs.",
        "pytest descubre funciones test_* y cada assert es una afirmación: un test, un comportamiento.",
        "Pydantic es la idea de esta semana industrializada (validar y convertir tipos al construir el objeto); aquí la practicamos a mano con la librería estándar.",
    ],
    "items": [
        quiz("w02-q1", "¿Qué pasa al ejecutar esto?",
             ["Imprime abab", "TypeError: se esperaba int", "Imprime 0", "Error de sintaxis por el type hint"], 0,
             "Los type hints no se verifican en ejecución: 'ab' * 2 es 'abab'. mypy sí marcaría el error antes de correr; por eso en producción se corre mypy/pyright en CI.",
             snippet="""
             def duplicar(x: int) -> int:
                 return x * 2

             print(duplicar('ab'))
             """, lang="python"),
        py("w02-e1", "Completa __post_init__: lanza VentaInvalida('ciudad vacía') si la ciudad está vacía y VentaInvalida('monto negativo') si monto < 0.",
           """
           from dataclasses import dataclass

           class VentaInvalida(ValueError):
               pass

           @dataclass
           class Venta:
               ciudad: str
               monto: float

               def __post_init__(self):
                   pass  # valida aquí

           for ciudad, monto in [('Cuenca', 120.5), ('', 80.0), ('Quito', -5.0)]:
               try:
                   print(Venta(ciudad, monto))
               except VentaInvalida as e:
                   print('Rechazada:', e)
           """,
           """
           from dataclasses import dataclass

           class VentaInvalida(ValueError):
               pass

           @dataclass
           class Venta:
               ciudad: str
               monto: float

               def __post_init__(self):
                   if not self.ciudad:
                       raise VentaInvalida('ciudad vacía')
                   if self.monto < 0:
                       raise VentaInvalida('monto negativo')

           for ciudad, monto in [('Cuenca', 120.5), ('', 80.0), ('Quito', -5.0)]:
               try:
                   print(Venta(ciudad, monto))
               except VentaInvalida as e:
                   print('Rechazada:', e)
           """,
           ["__post_init__ corre justo después del __init__ generado: ahí ya existen self.ciudad y self.monto.", "Dos if, cada uno con su raise VentaInvalida('...').", "if not self.ciudad: raise VentaInvalida('ciudad vacía') / if self.monto < 0: raise VentaInvalida('monto negativo')"]),
        py("w02-e2", "Implementa limpiar_monto para que pasen los 3 tests (formato local: '$1.450,75' → 1450.75). El mini-pytest del final los corre.",
           """
           def limpiar_monto(texto: str) -> float:
               pass

           def test_simbolo_y_espacios():
               assert limpiar_monto('$ 99,90') == 99.9

           def test_miles():
               assert limpiar_monto('$1.450,75') == 1450.75

           def test_sin_simbolo():
               assert limpiar_monto('12') == 12.0

           tests = [test_simbolo_y_espacios, test_miles, test_sin_simbolo]
           ok = 0
           for t in tests:
               try:
                   t()
                   ok += 1
               except AssertionError:
                   print('FALLA:', t.__name__)
           print(f'{ok}/{len(tests)} tests pasan')
           """,
           """
           def limpiar_monto(texto: str) -> float:
               return float(texto.replace('$', '').strip().replace('.', '').replace(',', '.'))

           def test_simbolo_y_espacios():
               assert limpiar_monto('$ 99,90') == 99.9

           def test_miles():
               assert limpiar_monto('$1.450,75') == 1450.75

           def test_sin_simbolo():
               assert limpiar_monto('12') == 12.0

           tests = [test_simbolo_y_espacios, test_miles, test_sin_simbolo]
           ok = 0
           for t in tests:
               try:
                   t()
                   ok += 1
               except AssertionError:
                   print('FALLA:', t.__name__)
           print(f'{ok}/{len(tests)} tests pasan')
           """,
           ["Primero corre tal cual y mira qué tests fallan: así se trabaja con TDD.", "Quita '$' y espacios, luego el punto de miles, luego cambia la coma decimal por punto.", "return float(texto.replace('$', '').strip().replace('.', '').replace(',', '.'))"]),
        case("python", "w02-cs", "Validador del CSV de ventas",
             "El área comercial exporta ventas desde su ERP y el archivo siempre trae filas sucias. Tu librería debe decir qué filas rechaza y por qué, no solo descartarlas en silencio.",
             "Valida cada fila en este orden: ciudad no vacía ('ciudad vacía'), monto numérico ('monto no numérico'), monto >= 0 ('monto negativo'). Imprime 'Fila N: motivo' por cada rechazo (el encabezado es la fila 1) y al final 'Válidas: X · Total: Y' con Y redondeado a 2.",
             '''
             import csv, io

             CSV = """fecha,ciudad,monto
             2026-12-01,Cuenca,120.50
             2026-12-01,,80.00
             2026-12-02,Quito,abc
             2026-12-02,Guayaquil,300.00
             2026-12-03,Cuenca,-10
             """
             ''',
             '''
             import csv, io

             CSV = """fecha,ciudad,monto
             2026-12-01,Cuenca,120.50
             2026-12-01,,80.00
             2026-12-02,Quito,abc
             2026-12-02,Guayaquil,300.00
             2026-12-03,Cuenca,-10
             """
             validas, total = 0, 0.0
             for n, fila in enumerate(csv.DictReader(io.StringIO(CSV)), start=2):
                 if not fila['ciudad'].strip():
                     print(f'Fila {n}: ciudad vacía')
                     continue
                 try:
                     monto = float(fila['monto'])
                 except ValueError:
                     print(f'Fila {n}: monto no numérico')
                     continue
                 if monto < 0:
                     print(f'Fila {n}: monto negativo')
                     continue
                 validas += 1
                 total += monto
             print(f'Válidas: {validas} · Total: {round(total, 2)}')
             ''',
             ["csv.DictReader(io.StringIO(CSV)) te da cada fila como dict; enumerate(..., start=2) te da el número de fila.", "Tres validaciones en orden; cada rechazo imprime y hace continue.", "float() dentro de try/except ValueError; acumula validas y total solo al final del cuerpo del for."]),
    ],
}

# ───────────────────────── Semana 3 · APIs ─────────────────────────
LESSONS[3] = {
    "theory": [
        "REST: los recursos tienen URL (/ventas/42) y los verbos HTTP dicen qué hacer: GET lee, POST crea, PUT/PATCH actualiza, DELETE borra.",
        "Códigos de estado: 200 ok, 201 creado, 400/422 entrada inválida, 401 sin autenticar, 404 no existe, 500 error del servidor.",
        "FastAPI: @app.get('/ruta') mapea ruta → función, y los type hints definen la validación y la documentación automática en /docs.",
        "async/await: mientras una llamada espera la red, el event loop atiende otras; asyncio.gather lanza varias a la vez. httpx es el cliente HTTP con soporte async.",
        "Los secretos (API keys) viven en variables de entorno (os.environ, archivo .env en .gitignore), nunca en el código ni en el repositorio.",
    ],
    "items": [
        quiz("w03-q1", "Un cliente envía POST /ventas con {\"monto\": \"abc\"} a un endpoint FastAPI cuyo cuerpo es un modelo Pydantic con monto: float. ¿Qué responde FastAPI sin que escribas código extra?",
             ["422 Unprocessable Entity, con el detalle del campo inválido", "500 Internal Server Error", "201 Created con monto = 0", "200 OK con el mismo cuerpo"], 0,
             "FastAPI valida el cuerpo con Pydantic antes de llamar a tu función; si no cumple el modelo, responde 422 explicando qué campo falló. Tu función ni siquiera se ejecuta."),
        quiz("w03-q2", "¿Dónde debe vivir la API key del proveedor de LLM de tu servicio?",
             ["En una variable de entorno leída con os.environ; el archivo .env local está en .gitignore",
              "En una constante API_KEY al inicio de main.py",
              "En un archivo .env versionado para que el equipo lo tenga",
              "En el frontend, para que el navegador llame directo al proveedor"], 0,
             "Lo que entra a git o al navegador debe considerarse público. El código lee el secreto del entorno; cada ambiente (local, CI, producción) define el suyo."),
        py("w03-e1", "Completa handle (busca (metodo, ruta) en RUTAS; si no existe retorna (404, {'error': 'no encontrado'})) y crear (si faltan 'ciudad' o 'monto' retorna (422, {'error': 'faltan campos'}); si no, crea venta = {'id': len(VENTAS) + 1, **body}, guárdala y retorna (201, venta)).",
           """
           VENTAS = {1: {'id': 1, 'ciudad': 'Cuenca', 'monto': 120.5}}

           def listar(body):
               return 200, list(VENTAS.values())

           def crear(body):
               pass

           RUTAS = {('GET', '/ventas'): listar, ('POST', '/ventas'): crear}

           def handle(metodo, ruta, body=None):
               pass

           print(handle('POST', '/ventas', {'ciudad': 'Quito', 'monto': 80.0}))
           print(handle('POST', '/ventas', {'ciudad': 'Quito'}))
           print(handle('GET', '/ventas'))
           print(handle('DELETE', '/ventas'))
           """,
           """
           VENTAS = {1: {'id': 1, 'ciudad': 'Cuenca', 'monto': 120.5}}

           def listar(body):
               return 200, list(VENTAS.values())

           def crear(body):
               if 'ciudad' not in body or 'monto' not in body:
                   return 422, {'error': 'faltan campos'}
               venta = {'id': len(VENTAS) + 1, **body}
               VENTAS[venta['id']] = venta
               return 201, venta

           RUTAS = {('GET', '/ventas'): listar, ('POST', '/ventas'): crear}

           def handle(metodo, ruta, body=None):
               funcion = RUTAS.get((metodo, ruta))
               if funcion is None:
                   return 404, {'error': 'no encontrado'}
               return funcion(body)

           print(handle('POST', '/ventas', {'ciudad': 'Quito', 'monto': 80.0}))
           print(handle('POST', '/ventas', {'ciudad': 'Quito'}))
           print(handle('GET', '/ventas'))
           print(handle('DELETE', '/ventas'))
           """,
           ["Esto es lo que hace FastAPI por dentro: un diccionario de (método, ruta) → función.", "handle: RUTAS.get((metodo, ruta)) y si es None, 404. crear: valida, arma el dict y guárdalo en VENTAS.", "venta = {'id': len(VENTAS) + 1, **body}; VENTAS[venta['id']] = venta; return 201, venta"]),
        py("w03-e2", "Lanza las 3 consultas a la vez con asyncio.gather e imprime la lista de resultados y, en otra línea, su suma.",
           """
           import asyncio

           async def consultar(ciudad):
               await asyncio.sleep(0)  # simula la espera de red
               return {'Cuenca': 120.5, 'Quito': 80.0, 'Loja': 45.0}[ciudad]

           ciudades = ['Cuenca', 'Quito', 'Loja']
           # En PCT puedes usar await directamente; en un script real irías con asyncio.run(main()).
           """,
           """
           import asyncio

           async def consultar(ciudad):
               await asyncio.sleep(0)  # simula la espera de red
               return {'Cuenca': 120.5, 'Quito': 80.0, 'Loja': 45.0}[ciudad]

           ciudades = ['Cuenca', 'Quito', 'Loja']
           resultados = await asyncio.gather(*(consultar(c) for c in ciudades))
           print(resultados)
           print(sum(resultados))
           """,
           ["Llamar consultar(c) no ejecuta nada: crea una corrutina. gather las ejecuta juntas.", "await asyncio.gather(*corrutinas) devuelve los resultados en el mismo orden de entrada.", "resultados = await asyncio.gather(*(consultar(c) for c in ciudades))"]),
    ],
}

# ───────────────────────── Semana 4 · Modelos de lenguaje ─────────────────────────
LESSONS[4] = {
    "theory": [
        "Un LLM recibe una lista de mensajes (system, user, assistant) y devuelve texto; pagas por tokens de entrada y de salida, con precios distintos (la salida suele costar varias veces más).",
        "Salida estructurada: pides JSON con un esquema y lo validas SIEMPRE, porque el modelo puede romper el formato o inventar campos.",
        "Tool use: describes herramientas (nombre, descripción, esquema de entrada); el modelo responde pidiendo una llamada; tu código la ejecuta y le devuelve el resultado.",
        "Streaming: recibes los tokens a medida que se generan; mejora el tiempo hasta el primer token, no el tiempo total.",
        "Aquí el modelo es simulado (respuestas fijas) para practicar el código alrededor del modelo, que es la mayor parte del trabajo de un FDE.",
    ],
    "items": [
        py("w04-e1", "Imprime el costo de cada llamada como 'fac-01: $0.0081' (4 decimales) y al final 'Total: $X' (4 decimales). Costo = tokens de entrada × precio de entrada + tokens de salida × precio de salida, con precios por millón.",
           """
           PRECIO = {'entrada': 3.00, 'salida': 15.00}  # USD por millón de tokens
           llamadas = [
               {'id': 'fac-01', 'entrada': 1200, 'salida': 300},
               {'id': 'fac-02', 'entrada': 2500, 'salida': 420},
               {'id': 'fac-03', 'entrada': 800, 'salida': 160},
           ]
           """,
           """
           PRECIO = {'entrada': 3.00, 'salida': 15.00}  # USD por millón de tokens
           llamadas = [
               {'id': 'fac-01', 'entrada': 1200, 'salida': 300},
               {'id': 'fac-02', 'entrada': 2500, 'salida': 420},
               {'id': 'fac-03', 'entrada': 800, 'salida': 160},
           ]
           total = 0
           for ll in llamadas:
               costo = ll['entrada'] / 1e6 * PRECIO['entrada'] + ll['salida'] / 1e6 * PRECIO['salida']
               total += costo
               print(f"{ll['id']}: ${costo:.4f}")
           print(f'Total: ${total:.4f}')
           """,
           ["Los precios son por millón: divide los tokens entre 1e6.", "costo = entrada/1e6*3 + salida/1e6*15; acumula en total.", "Formato con 4 decimales: f\"{ll['id']}: ${costo:.4f}\""]),
        py("w04-e2", "Completa extraer: quita las líneas de cerca ``` que el modelo agrega, parsea con json.loads y valida que estén todos los CAMPOS con su tipo (en ese orden). Retorna el dict, o lanza ValueError('campo inválido: <campo>') ante el primer campo que falte o tenga otro tipo.",
           '''
           import json

           respuesta_modelo = """```json
           {"proveedor": "Indurama", "total": 1450.75, "fecha": "2026-11-28", "items": 3}
           ```"""

           CAMPOS = {'proveedor': str, 'total': float, 'fecha': str, 'items': int}

           def extraer(texto):
               pass

           print(extraer(respuesta_modelo))
           try:
               extraer('{"proveedor": "X", "total": "caro"}')
           except ValueError as e:
               print('Error:', e)
           ''',
           '''
           import json

           respuesta_modelo = """```json
           {"proveedor": "Indurama", "total": 1450.75, "fecha": "2026-11-28", "items": 3}
           ```"""

           CAMPOS = {'proveedor': str, 'total': float, 'fecha': str, 'items': int}

           def extraer(texto):
               lineas = [l for l in texto.strip().splitlines() if not l.startswith('```')]
               datos = json.loads('\\n'.join(lineas))
               for campo, tipo in CAMPOS.items():
                   if not isinstance(datos.get(campo), tipo):
                       raise ValueError(f'campo inválido: {campo}')
               return datos

           print(extraer(respuesta_modelo))
           try:
               extraer('{"proveedor": "X", "total": "caro"}')
           except ValueError as e:
               print('Error:', e)
           ''',
           ["Dos pasos: limpiar el texto y luego validar. Nunca confíes en el formato del modelo.", "Filtra las líneas que empiezan con ``` y une el resto; luego recorre CAMPOS.items() con isinstance.", "if not isinstance(datos.get(campo), tipo): raise ValueError(f'campo inválido: {campo}')"]),
        py("w04-e3", "El modelo pidió usar una herramienta. Ejecuta la función correcta de HERRAMIENTAS con su input y arma el mensaje de resultado: imprime el dict {'type': 'tool_result', 'tool_use_id': <id>, 'content': <resultado>}.",
           """
           def tipo_cambio(moneda):
               return {'EUR': 0.92, 'COP': 4100}.get(moneda)

           def stock(sku):
               return {'REF-01': 12, 'LIC-02': 40}.get(sku, 0)

           HERRAMIENTAS = {'tipo_cambio': tipo_cambio, 'stock': stock}

           respuesta = {
               'stop_reason': 'tool_use',
               'content': [{'type': 'tool_use', 'id': 'tu_01', 'name': 'stock', 'input': {'sku': 'REF-01'}}],
           }
           """,
           """
           def tipo_cambio(moneda):
               return {'EUR': 0.92, 'COP': 4100}.get(moneda)

           def stock(sku):
               return {'REF-01': 12, 'LIC-02': 40}.get(sku, 0)

           HERRAMIENTAS = {'tipo_cambio': tipo_cambio, 'stock': stock}

           respuesta = {
               'stop_reason': 'tool_use',
               'content': [{'type': 'tool_use', 'id': 'tu_01', 'name': 'stock', 'input': {'sku': 'REF-01'}}],
           }
           bloque = respuesta['content'][0]
           resultado = HERRAMIENTAS[bloque['name']](**bloque['input'])
           print({'type': 'tool_result', 'tool_use_id': bloque['id'], 'content': resultado})
           """,
           ["El modelo no ejecuta nada: solo dice QUÉ herramienta y con QUÉ argumentos. Tu código hace el resto.", "Busca la función por nombre en el dict y pásale el input desempacado con **.", "resultado = HERRAMIENTAS[bloque['name']](**bloque['input'])"]),
        quiz("w04-q1", "Un usuario se queja de que el chat \"tarda mucho\". Activas streaming. ¿Qué mejora realmente?",
             ["El tiempo hasta ver el primer token: la respuesta empieza a aparecer casi de inmediato",
              "El tiempo total de generación, que baja a la mitad",
              "El costo, porque se cobran menos tokens",
              "La calidad de la respuesta"], 0,
             "El modelo tarda lo mismo en generar todo; streaming solo muestra los tokens apenas existen. Es una mejora de experiencia percibida, y por eso es estándar en interfaces de chat."),
    ],
}

# ───────────────────────── Semana 5 · Agentes y MCP ─────────────────────────
S_NEGOCIO = """
CREATE TABLE ventas (id INTEGER PRIMARY KEY, fecha TEXT, ciudad TEXT, producto TEXT, unidades INTEGER, monto REAL);
INSERT INTO ventas VALUES
 (1,'2026-11-03','Cuenca','Refrigeradora',3,2699.97),(2,'2026-11-05','Quito','Licuadora',10,795.0),
 (3,'2026-11-10','Cuenca','Licuadora',6,477.0),(4,'2026-11-12','Guayaquil','Televisor 55',4,2596.0),
 (5,'2026-11-18','Quito','Refrigeradora',2,1799.98),(6,'2026-11-25','Cuenca','Televisor 55',1,649.0);
"""

LESSONS[5] = {
    "theory": [
        "Un agente es un bucle: el modelo decide → si pide una herramienta, tu código la ejecuta y devuelve el resultado → repite hasta que el modelo responde sin pedir herramientas.",
        "Siempre con un tope de pasos (max_steps): un agente sin límite puede quedar en bucle y quemar tokens.",
        "Diseño de herramientas: pocas, con nombres y descripciones claras, parámetros acotados y errores que el modelo pueda entender y corregir.",
        "Una herramienta de SQL debe ser de solo lectura y validar lo que ejecuta: el modelo escribe la consulta, tu código decide si se corre.",
        "MCP (Model Context Protocol) estandariza cómo un servidor expone herramientas, recursos y prompts a cualquier cliente compatible, por stdio o HTTP.",
    ],
    "items": [
        py("w05-e1", "Completa el bucle del agente: mientras el modelo pida herramientas (stop_reason == 'tool_use') ejecútala, imprime 'paso N: nombre(input) -> resultado' y agrega el resultado al historial; cuando responda texto, imprime 'respuesta: <texto>'. Corta con 'tope de pasos' si supera MAX_PASOS.",
           """
           GUION = [  # respuestas fijas del modelo simulado
               {'stop_reason': 'tool_use', 'tool': 'ventas_por_ciudad', 'input': {'ciudad': 'Cuenca'}},
               {'stop_reason': 'tool_use', 'tool': 'ventas_por_ciudad', 'input': {'ciudad': 'Quito'}},
               {'stop_reason': 'end_turn', 'text': 'Cuenca vendió 3826.0 y Quito 2595.0'},
           ]

           def modelo(historial):
               return GUION[len([m for m in historial if m['role'] == 'tool'])]

           def ventas_por_ciudad(ciudad):
               return {'Cuenca': 3826.0, 'Quito': 2595.0}.get(ciudad, 0.0)

           HERRAMIENTAS = {'ventas_por_ciudad': ventas_por_ciudad}
           MAX_PASOS = 5
           historial = [{'role': 'user', 'content': '¿Cuánto vendió Cuenca vs Quito?'}]
           """,
           """
           GUION = [  # respuestas fijas del modelo simulado
               {'stop_reason': 'tool_use', 'tool': 'ventas_por_ciudad', 'input': {'ciudad': 'Cuenca'}},
               {'stop_reason': 'tool_use', 'tool': 'ventas_por_ciudad', 'input': {'ciudad': 'Quito'}},
               {'stop_reason': 'end_turn', 'text': 'Cuenca vendió 3826.0 y Quito 2595.0'},
           ]

           def modelo(historial):
               return GUION[len([m for m in historial if m['role'] == 'tool'])]

           def ventas_por_ciudad(ciudad):
               return {'Cuenca': 3826.0, 'Quito': 2595.0}.get(ciudad, 0.0)

           HERRAMIENTAS = {'ventas_por_ciudad': ventas_por_ciudad}
           MAX_PASOS = 5
           historial = [{'role': 'user', 'content': '¿Cuánto vendió Cuenca vs Quito?'}]

           for paso in range(1, MAX_PASOS + 1):
               r = modelo(historial)
               if r['stop_reason'] != 'tool_use':
                   print('respuesta:', r['text'])
                   break
               resultado = HERRAMIENTAS[r['tool']](**r['input'])
               print(f"paso {paso}: {r['tool']}({r['input']}) -> {resultado}")
               historial.append({'role': 'tool', 'content': resultado})
           else:
               print('tope de pasos')
           """,
           ["for paso in range(1, MAX_PASOS + 1) con un else al final: el else del for corre solo si nunca hubo break.", "Dentro: r = modelo(historial); si no es tool_use, imprime y break; si es, ejecuta y agrega {'role': 'tool', ...} al historial.", "print(f\"paso {paso}: {r['tool']}({r['input']}) -> {resultado}\")"]),
        sql("w05-e2", "Esta es la consulta que ejecutaría la herramienta ventas_por_ciudad del agente, para todas las ciudades a la vez: monto total y unidades por ciudad (columnas: ciudad, monto_total, unidades), de mayor a menor monto.",
            "SELECT ciudad,\n",
            "SELECT ciudad, ROUND(SUM(monto), 2) AS monto_total, SUM(unidades) AS unidades FROM ventas GROUP BY ciudad ORDER BY monto_total DESC;",
            ["Es un GROUP BY por ciudad con dos agregaciones.", "ROUND(SUM(monto), 2) AS monto_total, SUM(unidades) AS unidades", "GROUP BY ciudad ORDER BY monto_total DESC"],
            S_NEGOCIO),
        py("w05-e3", "Guardarraíl de la herramienta SQL: completa es_segura(sql). Debe aceptar solo una consulta que empiece con SELECT (sin importar mayúsculas), sin ';' en medio (un ';' final está bien) y sin las palabras DROP, DELETE, UPDATE, INSERT o ALTER. Imprime el resultado para cada consulta.",
           """
           PROHIBIDAS = ('DROP', 'DELETE', 'UPDATE', 'INSERT', 'ALTER')

           def es_segura(sql):
               pass

           consultas = [
               'SELECT ciudad, SUM(monto) FROM ventas GROUP BY ciudad;',
               'select * from ventas',
               'DELETE FROM ventas',
               'SELECT * FROM ventas; DROP TABLE ventas;',
               'SELECT * FROM ventas WHERE 1=1 UPDATE',
           ]
           for c in consultas:
               print(es_segura(c), '|', c)
           """,
           """
           PROHIBIDAS = ('DROP', 'DELETE', 'UPDATE', 'INSERT', 'ALTER')

           def es_segura(sql):
               s = sql.strip().rstrip(';').upper()
               if not s.startswith('SELECT'):
                   return False
               if ';' in s:
                   return False
               return not any(p in s.split() for p in PROHIBIDAS)

           consultas = [
               'SELECT ciudad, SUM(monto) FROM ventas GROUP BY ciudad;',
               'select * from ventas',
               'DELETE FROM ventas',
               'SELECT * FROM ventas; DROP TABLE ventas;',
               'SELECT * FROM ventas WHERE 1=1 UPDATE',
           ]
           for c in consultas:
               print(es_segura(c), '|', c)
           """,
           ["Normaliza primero: strip, quita el ';' final y pasa a mayúsculas.", "Tres reglas: empieza con SELECT, no queda ningún ';', ninguna palabra prohibida aparece entre las palabras (split).", "return not any(p in s.split() for p in PROHIBIDAS)"]),
        quiz("w05-q1", "Estás diseñando la herramienta que el agente usará para consultar ventas. ¿Qué diseño le da al modelo la mejor oportunidad de usarla bien?",
             ["ventas_por_periodo(ciudad: str, desde: date, hasta: date) con una descripción que dice qué devuelve y en qué moneda",
              "ejecutar_sql(sql: str) sin descripción, para que el modelo tenga libertad total",
              "herramienta(datos: dict) que acepta cualquier cosa",
              "Una herramienta distinta por cada ciudad: ventas_cuenca, ventas_quito, …"], 0,
             "El modelo solo ve el nombre, la descripción y el esquema. Parámetros acotados y una descripción precisa reducen errores; una herramienta genérica de SQL es posible, pero exige guardarraíles y un esquema bien documentado."),
        quiz("w05-q2", "¿Qué expone un servidor MCP a un cliente como Claude?",
             ["Herramientas (tools), recursos (resources) y prompts, descritos con esquemas, por stdio o HTTP",
              "Únicamente un endpoint REST con la documentación en /docs",
              "Los pesos del modelo para ejecutarlo localmente",
              "Una base de datos vectorial"], 0,
             "MCP separa al cliente (la app con el modelo) del servidor (tus capacidades). Escribes el servidor una vez y cualquier cliente compatible puede descubrir y usar sus herramientas."),
    ],
}

# ───────────────────────── Semana 6 · Evaluación y robustez ─────────────────────────
LESSONS[6] = {
    "theory": [
        "Un eval es un conjunto de casos (pregunta, respuesta esperada) que corres contra el agente; la tasa de acierto es tu métrica de calidad y tu red de seguridad ante cambios de prompt o de modelo.",
        "Agrupa las fallas por categoría: \"falla el 20%\" no se puede accionar; \"falla en preguntas con fechas\" sí.",
        "Reintentos con backoff exponencial (1s, 2s, 4s…) solo para errores transitorios (429, 5xx, timeouts), nunca para un 400.",
        "Todo llamado externo lleva límite de tiempo: sin timeout, una dependencia lenta congela tu servicio entero.",
        "Trazas: registra cada paso (entrada, herramienta, salida, tokens, latencia) para poder reconstruir por qué el agente respondió lo que respondió.",
    ],
    "items": [
        py("w06-e1", "Corre la suite de evals: compara agente(pregunta) con lo esperado (ignorando mayúsculas y espacios), imprime 'FALLA <id>: <obtenido>' por cada caso fallido y al final 'Acierto: X/Y (Z%)' con Z sin decimales.",
           """
           CASOS = [
               {'id': 'c01', 'pregunta': 'ciudad con más ventas', 'esperado': 'Cuenca'},
               {'id': 'c02', 'pregunta': 'producto más vendido', 'esperado': 'Licuadora'},
               {'id': 'c03', 'pregunta': 'ventas de Loja', 'esperado': '0'},
               {'id': 'c04', 'pregunta': 'mes con más ventas', 'esperado': 'noviembre'},
               {'id': 'c05', 'pregunta': 'ciudad con menos ventas', 'esperado': 'Guayaquil'},
           ]

           def agente(pregunta):  # simulado
               return {'ciudad con más ventas': ' cuenca', 'producto más vendido': 'Licuadora',
                       'ventas de Loja': 'No tengo datos', 'mes con más ventas': 'Noviembre',
                       'ciudad con menos ventas': 'Quito'}[pregunta]
           """,
           """
           CASOS = [
               {'id': 'c01', 'pregunta': 'ciudad con más ventas', 'esperado': 'Cuenca'},
               {'id': 'c02', 'pregunta': 'producto más vendido', 'esperado': 'Licuadora'},
               {'id': 'c03', 'pregunta': 'ventas de Loja', 'esperado': '0'},
               {'id': 'c04', 'pregunta': 'mes con más ventas', 'esperado': 'noviembre'},
               {'id': 'c05', 'pregunta': 'ciudad con menos ventas', 'esperado': 'Guayaquil'},
           ]

           def agente(pregunta):  # simulado
               return {'ciudad con más ventas': ' cuenca', 'producto más vendido': 'Licuadora',
                       'ventas de Loja': 'No tengo datos', 'mes con más ventas': 'Noviembre',
                       'ciudad con menos ventas': 'Quito'}[pregunta]

           ok = 0
           for c in CASOS:
               obtenido = agente(c['pregunta'])
               if obtenido.strip().lower() == c['esperado'].strip().lower():
                   ok += 1
               else:
                   print(f"FALLA {c['id']}: {obtenido}")
           print(f'Acierto: {ok}/{len(CASOS)} ({ok / len(CASOS) * 100:.0f}%)')
           """,
           ["Normaliza ambos lados antes de comparar: .strip().lower().", "Cuenta los aciertos y para las fallas imprime el id y lo obtenido.", "print(f'Acierto: {ok}/{len(CASOS)} ({ok / len(CASOS) * 100:.0f}%)')"]),
        py("w06-e2", "Completa con_reintentos(fn, intentos=4, base=1.0): llama fn(); si lanza ErrorTransitorio, imprime 'intento N falló, espero Xs' con X = base * 2**(N-1) y reintenta; si lanza otro error, no reintentes (deja que suba). Si se agotan los intentos, lanza el último error. Retorna el resultado. (No hace falta dormir de verdad.)",
           """
           class ErrorTransitorio(Exception):
               pass

           llamadas = {'n': 0}

           def api_inestable():
               llamadas['n'] += 1
               if llamadas['n'] < 3:
                   raise ErrorTransitorio('429 Too Many Requests')
               return {'ok': True}

           def con_reintentos(fn, intentos=4, base=1.0):
               pass

           print(con_reintentos(api_inestable))
           """,
           """
           class ErrorTransitorio(Exception):
               pass

           llamadas = {'n': 0}

           def api_inestable():
               llamadas['n'] += 1
               if llamadas['n'] < 3:
                   raise ErrorTransitorio('429 Too Many Requests')
               return {'ok': True}

           def con_reintentos(fn, intentos=4, base=1.0):
               for n in range(1, intentos + 1):
                   try:
                       return fn()
                   except ErrorTransitorio:
                       if n == intentos:
                           raise
                       print(f'intento {n} falló, espero {base * 2 ** (n - 1)}s')

           print(con_reintentos(api_inestable))
           """,
           ["Un for sobre los intentos con try/except solo para ErrorTransitorio: el resto de errores sube solo.", "En el except: si es el último intento, raise; si no, imprime la espera base * 2 ** (n - 1).", "return fn() dentro del try termina la función apenas hay éxito."]),
        quiz("w06-q1", "Tu agente llama a una API de inventario que a veces tarda 40 s. No hay timeout. ¿Qué pasa en producción?",
             ["Las peticiones se acumulan esperando, se agotan los workers y el servicio deja de responder también a lo que no usa esa API",
              "Nada: Python cancela la llamada automáticamente a los 30 s",
              "Solo esa petición tarda; el resto del sistema no se entera",
              "El modelo detecta la lentitud y usa otra herramienta"], 0,
             "Sin timeout, una dependencia lenta contagia la lentitud a todo el servicio. Con httpx: httpx.AsyncClient(timeout=10.0), y decide qué responde el agente cuando se agota."),
        case("python", "w06-cs", "¿Por qué falla el agente?",
             "El criterio de salida de la Fase 1 no es \"el agente funciona\", sino poder explicar por qué falla en los casos que falla. El cliente te pide el desglose por tipo de pregunta.",
             "Agrupa los resultados por categoría e imprime, en orden alfabético, 'categoria: aciertos/total' y, al final, 'Peor: <categoria>' (la de menor tasa de acierto; en empate, la primera alfabéticamente).",
             """
             resultados = [
                 ('c01', 'ranking', True), ('c02', 'ranking', True), ('c03', 'fechas', False),
                 ('c04', 'fechas', False), ('c05', 'fechas', True), ('c06', 'sin datos', False),
                 ('c07', 'ranking', False), ('c08', 'sin datos', True), ('c09', 'fechas', False),
             ]
             """,
             """
             resultados = [
                 ('c01', 'ranking', True), ('c02', 'ranking', True), ('c03', 'fechas', False),
                 ('c04', 'fechas', False), ('c05', 'fechas', True), ('c06', 'sin datos', False),
                 ('c07', 'ranking', False), ('c08', 'sin datos', True), ('c09', 'fechas', False),
             ]
             por_cat = {}
             for _id, cat, ok in resultados:
                 a, t = por_cat.get(cat, (0, 0))
                 por_cat[cat] = (a + ok, t + 1)
             for cat in sorted(por_cat):
                 a, t = por_cat[cat]
                 print(f'{cat}: {a}/{t}')
             peor = min(sorted(por_cat), key=lambda c: por_cat[c][0] / por_cat[c][1])
             print(f'Peor: {peor}')
             """,
             ["Es split-apply-combine: un dict con (aciertos, total) por categoría.", "True suma 1 y False suma 0: a + ok funciona directo.", "min(sorted(por_cat), key=lambda c: por_cat[c][0] / por_cat[c][1]) desempata alfabéticamente."]),
    ],
}
