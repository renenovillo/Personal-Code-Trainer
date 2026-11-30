"""Fundamentos · Semana 0 (preparación) y Semana 1 (terminal, Bash y Git).
El cliente ficticio de toda la ruta es ElectroAustro (ver route.py → CLIENT)."""
from helpers import fx, scenario, lesson, quiz, take

WEEKS = {}

# ═════════════════════════ SEMANA 0 · El mapa antes del viaje ═════════════════════════
WEEKS[0] = {
    "summary": [
        "Un programa es texto; para ejecutarlo hay que traducirlo a instrucciones de la CPU: compilando antes (C), interpretando (Python) o compilando a una máquina virtual (Java, C#). TypeScript se traduce a JavaScript.",
        "Un programa en ejecución es un proceso: tiene entrada (stdin), salida (stdout), errores (stderr) y un código de salida (0 = todo bien).",
        "HTTP es una conversación de texto: el cliente pide (método, ruta, headers, cuerpo) y el servidor responde (estado, headers, cuerpo).",
        "JSON es el formato con el que hablan casi todos los sistemas; se parece a un dict de Python, pero no es lo mismo.",
    ],
    "lessons": [
        lesson("Qué pasa cuando ejecutas un programa", 25, [
            ("Un programa es solo texto", """
             La CPU no entiende Python ni TypeScript: solo entiende **código máquina**, instrucciones muy simples como "suma estos dos números" o "salta a esta dirección". Todo lenguaje necesita a alguien que traduzca el texto que escribes a esas instrucciones.

             Hay tres estrategias. **Compilar antes**: `gcc` traduce un archivo C a un binario que la CPU ejecuta directo; rápido, pero hay que recompilar para cada sistema. **Interpretar**: `python ventas.py` lee tu archivo, lo traduce a un código intermedio (bytecode) y lo ejecuta en ese momento. **Máquina virtual**: Java y C# se compilan a un bytecode que corre en la JVM o en .NET.

             TypeScript es un caso aparte: se **transpila** a JavaScript (se le quitan los tipos) y el JavaScript lo ejecuta un motor como V8, el de Chrome y Node."""),
            ("¿Cuándo se revisan los tipos?", """
             En Python el error `TypeError: can only concatenate str (not "int") to str` aparece **cuando se ejecuta esa línea**, aunque el archivo tenga mil líneas antes. Eso es tipado **dinámico**: el tipo vive en el valor y se revisa en ejecución.

             En TypeScript, Java, C# y C el compilador revisa los tipos **antes** de ejecutar: si una función espera `number` y le pasas un texto, ni siquiera corre. Eso es tipado **estático**. A cambio de escribir más, atrapas errores antes de que lleguen al cliente.

             Esta diferencia explica media ruta: por qué en Python usarás mypy y Pydantic, y por qué TypeScript se siente "quisquilloso" al principio."""),
            ("Un proceso: entrada, salida y código de salida", """
             Cuando un programa corre se vuelve un **proceso**: tiene su memoria y tres canales de texto. **stdin** (lo que recibe), **stdout** (lo que imprime con `print`) y **stderr** (mensajes de error, separados para no mezclarse con los datos).

             Al terminar, todo proceso devuelve un **código de salida**: `0` significa éxito y cualquier otro número, falla. Nadie lo ve en pantalla, pero todo depende de él: un pipeline de CI decide si tu código pasa mirando ese número, y en Bash `&&` solo continúa si el anterior devolvió 0."""),
        ], [
            quiz("w00-q1", "Un archivo tiene un error de tipos en la línea 300 y un print en la línea 1. ¿Qué pasa al ejecutarlo?",
                 ["En Python se imprime la línea 1 y falla al llegar a la 300; en TypeScript no se ejecuta nada hasta corregir el error",
                  "Los dos lenguajes fallan antes de imprimir nada",
                  "Los dos imprimen la línea 1 y luego fallan",
                  "Ninguno falla: los tipos son solo documentación"], 0,
                 "Python revisa tipos en ejecución, línea por línea. TypeScript los revisa al compilar (tsc), antes de que exista el JavaScript que se ejecuta. Con herramientas como tsx se puede ejecutar TS sin chequear, pero el error seguiría ahí.",
                 snippet="""
                 # línea 1
                 print("inicio")
                 # ... 298 líneas ...
                 total = "Ventas: " + 1200   # línea 300
                 """, lang="python"),
            quiz("w00-q2", "En un pipeline de CI corres `pytest`. Fallan 2 de 40 tests. ¿Cómo se entera el pipeline de que debe detenerse?",
                 ["pytest termina con un código de salida distinto de 0 y el pipeline se detiene ante cualquier código no cero",
                  "El pipeline lee el texto 'FAILED' en la pantalla",
                  "GitHub cuenta los tests con una inteligencia artificial",
                  "No se entera: hay que revisarlo a mano"], 0,
                 "El código de salida es el contrato universal entre procesos. Toda herramienta seria (pytest, tsc, docker build) devuelve 0 si salió bien y otro número si no."),
            fx("bash", "w00-e1", "Primer contacto con la terminal. grep -q busca sin imprimir nada y solo deja su código de salida en $?. Completa para imprimir 'Cuenca: 0' y 'Loja: 1' (0 = la encontró, 1 = no).",
               """
               grep -q Cuenca ventas.csv
               echo "Cuenca: $?"
               ⟦grep -q Loja ventas.csv
               echo "Loja: $?"⟧
               """,
               ["$? guarda el código de salida del ÚLTIMO comando ejecutado.", "Repite el mismo patrón de dos líneas cambiando Cuenca por Loja.", "grep -q Loja ventas.csv y luego echo \"Loja: $?\""],
               files={"ventas.csv": "fecha,ciudad,monto\n2026-12-01,Cuenca,120.5\n2026-12-01,Quito,80\n"}),
            fx("python", "w00-e2", "En Python el tipo vive en el valor. Imprime, para cada valor, su tipo con type(v).__name__ en el formato 'valor → tipo'.",
               """
               valores = [1200, 1200.5, '1200', True, None, [1, 2], {'ciudad': 'Cuenca'}]
               for v in valores:
                   ⟦print(f'{v!r} → {type(v).__name__}')⟧
               """,
               ["type(v) devuelve la clase del valor; .__name__ su nombre como texto.", "!r dentro del f-string muestra la representación (con comillas si es texto).", "print(f'{v!r} → {type(v).__name__}')"]),
        ], bridge=("TypeScript · C · Java", [
            ("python ventas.py", "npx tsx ventas.ts · gcc ventas.c -o ventas && ./ventas · java Ventas.java", "Cómo se ejecuta"),
            ("En ejecución (dinámico)", "Antes de ejecutar (estático), en los tres", "Cuándo se revisan los tipos"),
            ("Recolector de basura", "Recolector (TS, Java) · manual con malloc/free (C)", "Quién libera la memoria"),
            ("Semanas 1–6", "TS: 9–16 · C: 7–8 · Java: 21", "Dónde lo verás en la ruta"),
        ])),
        lesson("Cliente, servidor y HTTP desde cero", 30, [
            ("Una conversación de texto", """
             Cada vez que abres una página o una app consulta datos, hay dos programas conversando. El **cliente** pide y el **servidor** responde. La conversación sigue un protocolo, HTTP, y lo sorprendente es lo simple que es: **texto plano** con un formato fijo.

             Una URL como `https://api.electroaustro.ec:443/inventario/REF-01?bodega=CUE` tiene partes con significado: el esquema (`https`), el host (quién), el puerto (por qué puerta), la ruta (qué recurso) y la query (filtros después del `?`)."""),
            ("La petición y la respuesta", """
             La **petición** dice qué quieres hacer (el **método**: GET leer, POST crear, PUT/PATCH actualizar, DELETE borrar), sobre qué recurso (la ruta), con metadatos (**headers**, como `Authorization` o `Content-Type`) y a veces un **cuerpo** (los datos que envías, casi siempre JSON).

             La **respuesta** trae un **código de estado** (200 bien, 201 creado, 400 pediste mal, 401 no te identificaste, 404 no existe, 500 el servidor falló), sus headers y su cuerpo. La primera cifra resume todo: 2xx éxito, 4xx culpa del cliente, 5xx culpa del servidor."""),
            ("Los roles cambian", """
             Tu API de FastAPI es **servidor** para la app web. Pero cuando esa misma API llama al proveedor de LLM, en ese momento es **cliente**. El trabajo de un FDE es, en buena parte, encadenar estas conversaciones: navegador → tu app → tu API → LLM → sistema heredado del cliente. Cuando algo falla, la pregunta siempre es: ¿en qué tramo de la cadena y con qué código de estado?"""),
        ], [
            fx("python", "w00-e3", "Este es el texto exacto que viaja por la red en una petición HTTP. Sepáralo: imprime el método, la ruta sin query, el dict de la query, el header Authorization y el cuerpo ya convertido a dict.",
               '''
               import json
               from urllib.parse import parse_qs

               crudo = """POST /pedidos?bodega=CUE&urgente=si HTTP/1.1
               Host: api.electroaustro.ec
               Authorization: Bearer tok_123
               Content-Type: application/json

               {"sku": "REF-01", "cantidad": 2}"""

               cabecera, cuerpo = crudo.split('\\n\\n', 1)
               lineas = cabecera.split('\\n')
               metodo, url, _version = lineas[0].split(' ')
               ruta, _, query = url.partition('?')
               headers = dict(l.split(': ', 1) for l in lineas[1:])
               ⟦print(metodo)
               print(ruta)
               print({k: v[0] for k, v in parse_qs(query).items()})
               print(headers['Authorization'])
               print(json.loads(cuerpo))⟧
               ''',
               ["La primera línea trae método, URL y versión; después vienen los headers; una línea en blanco separa el cuerpo.", "Ya está todo separado: solo falta imprimir. parse_qs devuelve listas, por eso v[0].", "print(metodo), print(ruta), print({k: v[0] ...}), print(headers['Authorization']), print(json.loads(cuerpo))"]),
            fx("python", "w00-e4", "Ahora el lado del servidor: completa responder(estado, datos) para que arme el texto de una respuesta HTTP: línea de estado 'HTTP/1.1 <código> <frase>', un header Content-Type: application/json, una línea en blanco y el cuerpo en JSON. Usa FRASES.",
               """
               import json

               FRASES = {200: 'OK', 201: 'Created', 404: 'Not Found', 422: 'Unprocessable Entity'}

               def responder(estado, datos):
                   cuerpo = json.dumps(datos, ensure_ascii=False)
                   ⟦return f'HTTP/1.1 {estado} {FRASES[estado]}\\nContent-Type: application/json\\n\\n{cuerpo}'⟧

               print(responder(201, {'id': 7, 'sku': 'REF-01'}))
               print('---')
               print(responder(404, {'error': 'pedido no encontrado'}))
               """,
               ["Es texto: tres partes unidas por saltos de línea, y una línea vacía antes del cuerpo.", "Línea de estado con f-string: f'HTTP/1.1 {estado} {FRASES[estado]}'.", "return f'HTTP/1.1 {estado} {FRASES[estado]}\\nContent-Type: application/json\\n\\n{cuerpo}'"]),
            quiz("w00-q3", "El chat del cliente muestra un error. En la consola ves que tu API recibió 200 del navegador... pero el LLM respondió 429 a tu API. ¿Quién debe cambiar algo?",
                 ["Tu API, que en ese tramo es cliente del LLM: debe reintentar con espera o bajar el ritmo de llamadas",
                  "El navegador del usuario",
                  "El proveedor del LLM, porque es un error 4xx",
                  "Nadie: 429 significa éxito parcial"], 0,
                 "429 Too Many Requests es un 4xx: culpa del cliente, y en ese tramo el cliente es tu API. Ubicar el tramo y el código es el primer paso de todo diagnóstico."),
        ], example={"lang": "http", "code": """
            GET /inventario/REF-01?bodega=CUE HTTP/1.1
            Host: api.electroaustro.ec
            Authorization: Bearer tok_123
            Accept: application/json

            HTTP/1.1 200 OK
            Content-Type: application/json

            {"sku": "REF-01", "bodega": "CUE", "stock": 8}
            """, "notes": [
            ("1", "Línea de petición: método GET, ruta con query y versión del protocolo."),
            ("2–4", "Headers: a qué host va, quién eres (Authorization) y qué formato aceptas."),
            ("5", "Línea vacía: fin de headers. Un GET no lleva cuerpo."),
            ("6", "Línea de estado de la respuesta: 200 OK."),
            ("9", "El cuerpo: JSON con los datos pedidos."),
        ]}),
        lesson("JSON, el idioma común", 20, [
            ("Seis tipos y nada más", """
             JSON solo tiene seis tipos: **objeto** `{}`, **arreglo** `[]`, **texto** `"..."`, **número**, `true`/`false` y `null`. Con eso se describe casi cualquier dato, y por eso lo hablan Python, JavaScript, Java, C#, Postgres y los LLM.

             Se parece mucho a un dict de Python, pero hay diferencias que muerden: `true` y `null` en minúsculas (Python: `True`, `None`), las claves **siempre** son texto, no existen fechas (viajan como texto, normalmente ISO `2026-12-07`) y tampoco tuplas ni sets."""),
            ("Serializar y deserializar", """
             **Serializar** es convertir un objeto en memoria a texto JSON (`json.dumps`) para enviarlo o guardarlo. **Deserializar** es lo contrario (`json.loads`). Lo que sale de `json.loads` son solo dicts, listas, textos, números, bools y None: si necesitas una fecha o un Decimal, conviértelo tú.

             Todo dato que cruza una frontera (de tu API al navegador, del LLM a tu código, del ERP a tu herramienta) pasa por este ciclo. Por eso la validación (semana 2) vive justo después de `json.loads`."""),
        ], [
            fx("python", "w00-e5", "Imprime json.dumps(pedido) y luego lo que vuelve con json.loads(json.dumps(pedido)). Observa qué cambió en el viaje de ida y vuelta (claves numéricas, True, None, la tupla).",
               """
               import json

               pedido = {1: 'REF-01', 'urgente': True, 'nota': None, 'dimensiones': (60, 70)}
               ⟦texto = json.dumps(pedido)
               print(texto)
               print(json.loads(texto))⟧
               """,
               ["dumps produce texto; loads lo vuelve a convertir en objetos de Python.", "Guarda el texto en una variable e imprímelo; luego imprime json.loads(texto).", "La clave 1 vuelve como '1' y la tupla como lista: JSON no tiene esos tipos."]),
            fx("python", "w00-e6", "El ERP envía las fechas como texto. Suma el total de los pedidos de diciembre: convierte cada fecha con date.fromisoformat y suma 'total' solo si el mes es 12. Imprime el total redondeado a 2.",
               '''
               import json
               from datetime import date

               payload = """[
                 {"id": 1, "fecha": "2026-11-28", "total": 899.99},
                 {"id": 2, "fecha": "2026-12-01", "total": 79.50},
                 {"id": 3, "fecha": "2026-12-03", "total": 649.00}
               ]"""
               pedidos = json.loads(payload)
               ⟦total = sum(p['total'] for p in pedidos if date.fromisoformat(p['fecha']).month == 12)
               print(round(total, 2))⟧
               ''',
               ["json.loads no sabe de fechas: 'fecha' llega como str.", "date.fromisoformat(p['fecha']).month te da el mes como número.", "sum(p['total'] for p in pedidos if date.fromisoformat(p['fecha']).month == 12)"]),
            quiz("w00-q4", "¿Qué imprime este código?",
                 ["{'1': True, 'x': None}", "{1: True, 'x': None}", "{'1': 'true', 'x': 'null'}", "Error: JSON no admite claves numéricas"], 0,
                 "La clave ya viene como texto en el JSON (\"1\"), y true/null se convierten a True/None de Python.",
                 snippet="""
                 import json
                 print(json.loads('{"1": true, "x": null}'))
                 """, lang="python"),
        ], bridge=("JSON · JavaScript", [
            ("dict", "objeto {} · objeto o Map", "Claves de un objeto JSON: siempre texto"),
            ("list / tuple", "arreglo [] · Array", "La tupla se vuelve lista"),
            ("True / False / None", "true / false / null", "En JS también existe undefined, que JSON no tiene"),
            ("datetime", "(no existe) → texto ISO", "Convierte tú al leer"),
        ])),
    ],
    "scenario": scenario("python", "w00-cs", "El log de la API de inventario",
        {"de": "Diego Ordóñez", "rol": "Jefe de TI · ElectroAustro", "canal": "Correo",
         "mensaje": "Hola, bienvenido al proyecto. Ayer los jefes de tienda se quejaron de que 'el sistema de inventario se cae'. Te paso las líneas del log de nuestra API de ayer. Antes de la reunión de mañana necesito saber qué endpoint falla y cuánto.",
         "criterios": ["Una línea por ruta (sin la query), en orden alfabético: 'ruta: errores/total'", "Errores = respuestas 5xx (las 4xx son culpa del cliente, no del sistema)", "Al final: 'Peor: <ruta> (<porcentaje>% de errores)' sin decimales"]},
        "Procesa el log según los criterios del ticket.",
        """
        log = [
            '10.0.0.4 [02/Dic 08:01] "GET /inventario/REF-01?bodega=CUE HTTP/1.1" 200 41ms',
            '10.0.0.7 [02/Dic 08:02] "GET /inventario/LIC-02?bodega=UIO HTTP/1.1" 200 38ms',
            '10.0.0.4 [02/Dic 08:05] "POST /pedidos HTTP/1.1" 201 120ms',
            '10.0.0.9 [02/Dic 08:07] "POST /pedidos HTTP/1.1" 500 3002ms',
            '10.0.0.2 [02/Dic 08:09] "GET /inventario/TV-55?bodega=LOJ HTTP/1.1" 404 12ms',
            '10.0.0.9 [02/Dic 08:11] "POST /pedidos HTTP/1.1" 503 3001ms',
            '10.0.0.4 [02/Dic 08:15] "GET /reportes/diario HTTP/1.1" 500 5000ms',
            '10.0.0.7 [02/Dic 08:16] "POST /pedidos HTTP/1.1" 201 98ms',
        ]
        ⟦stats = {}
        for linea in log:
            peticion = linea.split('"')[1]
            estado = int(linea.split('"')[2].split()[0])
            metodo, url, _ = peticion.split(' ')
            ruta = url.split('?')[0]
            if ruta.startswith('/inventario/'):
                ruta = '/inventario/{sku}'
            err, tot = stats.get(ruta, (0, 0))
            stats[ruta] = (err + (estado >= 500), tot + 1)
        for ruta in sorted(stats):
            err, tot = stats[ruta]
            print(f'{ruta}: {err}/{tot}')
        peor = max(sorted(stats), key=lambda r: stats[r][0] / stats[r][1])
        print(f'Peor: {peor} ({stats[peor][0] / stats[peor][1] * 100:.0f}% de errores)')⟧
        """,
        ["Cada línea tiene la petición entre comillas y, justo después, el estado: linea.split('\"') te da [antes, petición, después].", "Agrupa /inventario/REF-01 y /inventario/LIC-02 en una sola ruta '/inventario/{sku}': así se lee un endpoint, no un recurso.", "Acumula (errores, total) por ruta con estado >= 500, imprime ordenado y usa max(sorted(stats), key=tasa) para el peor."]),
}

# ═════════════════════════ SEMANA 1 · Terminal, Bash y Git ═════════════════════════
VENTAS_CSV = """fecha,tienda,ciudad,monto
2026-11-03,CUE-CENTRO,Cuenca,2699.97
2026-11-05,UIO-NORTE,Quito,795.00
2026-11-10,CUE-CENTRO,Cuenca,477.00
2026-11-12,MCH-PLAZA,Machala,2596.00
2026-11-18,UIO-NORTE,Quito,1799.98
2026-11-25,CUE-MALL,Cuenca,649.00
"""

WEEKS[1] = {
    "lessons": [
        lesson("La terminal y el sistema de archivos", 25, [
            ("La terminal es un programa que ejecuta programas", """
             La **terminal** es una ventana; adentro corre un **shell** (Bash o zsh), un programa que lee lo que escribes y lo ejecuta. Cada "comando" (`ls`, `grep`, `python`) es en realidad otro programa. El patrón siempre es: `comando opciones argumentos`, por ejemplo `ls -l reportes/`.

             Cuando no sabes qué hace algo: `comando --help` o `man comando`. Nadie memoriza todas las opciones; se aprende a buscarlas."""),
            ("Rutas: dónde estás y a dónde vas", """
             Los archivos forman un **árbol** que empieza en `/`. Tu carpeta personal es `~`. En todo momento el shell tiene un **directorio actual** (`pwd` te lo dice; `cd` lo cambia).

             Una ruta **absoluta** empieza en `/` y funciona desde cualquier lugar (`/home/rene/pct/README.md`). Una ruta **relativa** se resuelve desde donde estás: `datos/ventas.csv`, `../otro-proyecto`. `.` es "aquí" y `..` es "la carpeta de arriba". La mitad de los errores de "archivo no encontrado" es una ruta relativa resuelta desde el lugar equivocado."""),
            ("Crear, mirar y mover", """
             `mkdir -p a/b/c` crea carpetas (con `-p`, también las intermedias). `touch archivo` crea un archivo vacío. `cat` muestra un archivo, `head -n 3`/`tail -n 3` sus primeras o últimas líneas, `ls -la` lista con detalles y archivos ocultos (los que empiezan con punto, como `.gitignore` o `.env`). `cp`, `mv` y `rm` copian, mueven y borran; `rm` no tiene papelera."""),
        ], [
            fx("bash", "w01-e3", "Crea la estructura de un proyecto Python: carpetas agente/src/agente y agente/tests, y archivos vacíos agente/README.md, agente/src/agente/__init__.py y agente/tests/test_basico.py. Al validar se lista el árbol con find.",
               """
               ⟦mkdir -p agente/src/agente agente/tests
               touch agente/README.md agente/src/agente/__init__.py agente/tests/test_basico.py⟧
               """,
               ["mkdir con -p crea carpetas anidadas de una vez.", "Puedes pasar varias rutas a mkdir y a touch en el mismo comando.", "mkdir -p agente/src/agente agente/tests y luego touch con los tres archivos."],
               after="find agente | sort"),
            fx("bash", "w01-e4", "Estás en tu carpeta personal. Muestra las 3 primeras líneas de datos/ventas.csv (encabezado incluido) y luego cuántas líneas tiene el archivo en total, con wc -l.",
               """
               ⟦head -n 3 datos/ventas.csv
               wc -l datos/ventas.csv⟧
               """,
               ["La ruta es relativa a donde estás: datos/ventas.csv.", "head -n N muestra las primeras N líneas.", "head -n 3 datos/ventas.csv y luego wc -l datos/ventas.csv"],
               files={"datos/ventas.csv": VENTAS_CSV}),
            quiz("w01-q5", "Estás en /home/rene/pct/api. ¿A qué archivo apunta ../datos/ventas.csv?",
                 ["/home/rene/pct/datos/ventas.csv", "/home/rene/pct/api/datos/ventas.csv", "/datos/ventas.csv", "/home/rene/datos/ventas.csv"], 0,
                 ".. sube un nivel desde el directorio actual (de api a pct) y desde ahí entra a datos."),
        ], bridge=("Bash", [
            ("os.getcwd()", "pwd", "Dónde estoy"),
            ("os.chdir('datos')", "cd datos", "Moverme"),
            ("Path('a/b').mkdir(parents=True)", "mkdir -p a/b", "Crear carpetas"),
            ("open('f').read()", "cat f", "Ver un archivo"),
            ("os.listdir('.')", "ls -la", "Listar (con ocultos)"),
        ])),
        lesson("Pipes: la filosofía Unix", 30, [
            ("Tres canales y una tubería", """
             Cada programa lee de **stdin** y escribe en **stdout** (y los errores en **stderr**). El **pipe** `|` conecta el stdout de un comando con el stdin del siguiente: `cat ventas.csv | grep Cuenca` le pasa el archivo a grep, que deja pasar solo las líneas con "Cuenca".

             La filosofía Unix: programas pequeños que hacen una sola cosa y se combinan. Es exactamente lo que haces en pandas encadenando `.query().groupby().sum()`, pero con texto."""),
            ("Las herramientas de texto", """
             `grep patrón` filtra líneas (`-c` cuenta, `-v` invierte, `-i` ignora mayúsculas). `cut -d, -f2` extrae la columna 2 separando por coma. `sort` ordena (`-n` numérico, `-r` al revés, `-t, -k4` por la columna 4). `uniq -c` cuenta repetidos **contiguos**, por eso casi siempre va después de `sort`. `head`/`tail` recortan y `wc -l` cuenta líneas. `awk -F, '{s+=$4} END {print s}'` suma una columna: es la navaja suiza."""),
            ("Redirecciones", """
             `>` manda el stdout a un archivo (lo **sobrescribe**), `>>` **agrega** al final y `2>` redirige los errores. `comando > reporte.txt 2> errores.log` separa datos de errores. Con `tail -n +2` saltas el encabezado de un CSV (empieza en la línea 2)."""),
        ], [
            take("w01-q1"),
            take("w01-e1"),
            fx("bash", "w01-e5", "Lo mismo que antes, ahora en Bash de verdad: cuenta cuántas ventas hay en Cuenca con un solo comando de grep.",
               "⟦grep -c Cuenca ventas.csv⟧",
               ["grep tiene una opción para contar coincidencias en vez de mostrarlas.", "-c cuenta las líneas que coinciden.", "grep -c Cuenca ventas.csv"],
               files={"ventas.csv": VENTAS_CSV}),
            take("w01-e2"),
            fx("bash", "w01-e6", "Ventas por ciudad como en `uniq -c`: salta el encabezado, toma la columna ciudad (3), ordena y cuenta.",
               "⟦tail -n +2 ventas.csv | cut -d, -f3 | sort | uniq -c⟧",
               ["Cuatro pasos en una tubería: saltar encabezado, extraer columna, ordenar, contar.", "tail -n +2 | cut -d, -f3 | sort | uniq -c", "La columna 3 es ciudad: fecha(1), tienda(2), ciudad(3), monto(4)."],
               files={"ventas.csv": VENTAS_CSV}),
            fx("bash", "w01-e7", "Las 2 ventas más grandes: ordena las filas de datos por monto (columna 4) de mayor a menor y muestra solo 2. Luego guarda la suma total de montos en total.txt con awk y muéstralo con cat.",
               """
               ⟦tail -n +2 ventas.csv | sort -t, -k4 -n -r | head -n 2
               tail -n +2 ventas.csv | awk -F, '{s += $4} END {print s}' > total.txt⟧
               cat total.txt
               """,
               ["sort necesita saber el separador (-t,), la columna (-k4) y que es numérico (-n) y al revés (-r).", "awk -F, '{s += $4} END {print s}' suma la columna 4 y la imprime al final; > la manda al archivo.", "tail -n +2 ventas.csv | sort -t, -k4 -n -r | head -n 2"],
               files={"ventas.csv": VENTAS_CSV}),
        ], example={"lang": "bash", "code": """
            tail -n +2 ventas.csv | cut -d, -f3 | sort | uniq -c | sort -n -r
            """, "notes": [
            ("tail -n +2", "Desde la línea 2: salta el encabezado."),
            ("cut -d, -f3", "Separa por coma y deja la columna 3 (ciudad)."),
            ("sort", "Agrupa las ciudades iguales una junto a otra."),
            ("uniq -c", "Cuenta los repetidos contiguos: '3 Cuenca'."),
            ("sort -n -r", "Ordena por ese conteo, de mayor a menor: es un GROUP BY + ORDER BY."),
        ]}),
        lesson("Variables, comillas y scripts", 30, [
            ("Variables y comillas", """
             `TIENDA=CUE-CENTRO` crea una variable (**sin espacios** alrededor del `=`; con espacios, Bash cree que `TIENDA` es un comando). Se usa con `$TIENDA` o `${TIENDA}`.

             Las comillas cambian todo: entre **dobles** las variables se expanden (`"Tienda: $TIENDA"`), entre **simples** no (`'$TIENDA'` queda literal). `$(comando)` inserta la salida de un comando: `TOTAL=$(wc -l < ventas.csv)`. Regla práctica: pon siempre las variables entre comillas dobles para que un nombre con espacios no se parta."""),
            ("Decisiones con códigos de salida", """
             `&&` ejecuta lo siguiente solo si lo anterior salió bien (código 0); `||` solo si falló. `mkdir reportes && cd reportes` no entra a una carpeta que no se creó. `if [ -f ventas.csv ]; then ...; fi` pregunta si existe un archivo; `[ "$n" -gt 5 ]` compara números."""),
            ("Scripts: comandos guardados", """
             Un script es un archivo con comandos. La primera línea `#!/usr/bin/env bash` dice qué intérprete usar, y `set -euo pipefail` lo hace fallar rápido ante errores en vez de seguir con datos malos. Recibe argumentos en `$1`, `$2`... y `$#` dice cuántos llegaron. Las funciones se declaran con `nombre() { ...; }` y reciben sus argumentos igual."""),
        ], [
            take("w01-q2"),
            take("w01-q3"),
            fx("bash", "w01-e8", "Recorre las ciudades con un for e imprime 'Ciudad: N ventas' usando grep -c dentro de $( ).",
               """
               for c in Cuenca Quito Machala; do
                 ⟦echo "$c: $(grep -c "$c" ventas.csv) ventas"⟧
               done
               """,
               ["$( ) ejecuta un comando y pone su salida en el texto.", "Dentro de comillas dobles, $c se expande al nombre de la ciudad.", "echo \"$c: $(grep -c \"$c\" ventas.csv) ventas\""],
               files={"ventas.csv": VENTAS_CSV}),
            fx("bash", "w01-e9", "Escribe el script nuevo-proyecto.sh: recibe el nombre como $1; si no llega, imprime 'uso: nuevo-proyecto.sh NOMBRE' y termina con código 1; si llega, crea NOMBRE/src y NOMBRE/tests e imprime 'Proyecto NOMBRE listo'. Al validar se ejecuta sin argumento y con 'facturas'.",
               """
               cat > nuevo-proyecto.sh <<'FIN'
               #!/usr/bin/env bash
               set -euo pipefail
               ⟦if [ $# -lt 1 ]; then
                 echo "uso: nuevo-proyecto.sh NOMBRE"
                 exit 1
               fi
               mkdir -p "$1/src" "$1/tests"
               echo "Proyecto $1 listo"⟧
               FIN
               """,
               ["$# es la cantidad de argumentos; [ $# -lt 1 ] pregunta si es menor que 1.", "exit 1 termina el script con código de error; \"$1\" es el primer argumento, entre comillas.", "if [ $# -lt 1 ]; then echo \"uso: ...\"; exit 1; fi y luego mkdir -p \"$1/src\" \"$1/tests\""],
               after='bash nuevo-proyecto.sh; echo "código: $?"; bash nuevo-proyecto.sh facturas; echo "código: $?"; find facturas | sort'),
        ], bridge=("Bash", [
            ("tienda = 'CUE'", "TIENDA=CUE", "Sin espacios alrededor del ="),
            ("f'Tienda: {tienda}'", "\"Tienda: $TIENDA\"", "Comillas dobles expanden; simples no"),
            ("sys.argv[1]", "$1", "Primer argumento"),
            ("if os.path.exists(f):", "if [ -f \"$f\" ]; then ... fi", "Condiciones"),
            ("sys.exit(1)", "exit 1", "Terminar con error"),
        ])),
        lesson("Git y uv: el flujo de trabajo", 30, [
            ("Git guarda fotos, no diferencias", """
             Un **commit** es una foto completa del proyecto en un momento, con autor, fecha, mensaje y un puntero a la foto anterior. Una **rama** no es una copia: es solo un **puntero** con nombre a un commit; crear ramas es instantáneo.

             El ciclo diario: editas → `git add` elige qué cambios entran a la próxima foto (el *staging area*) → `git commit -m "mensaje"` la toma → `git push` la sube al **remoto** (`origin`, en GitHub). Un **pull request** es pedir que tu rama se fusione con `main`, con revisión de por medio."""),
            ("Lo que nunca va a git", """
             `.gitignore` lista lo que git debe ignorar: `.env` (secretos), `.venv/` y `node_modules/` (se regeneran), `__pycache__/` y datos pesados. Un secreto que entra a un commit queda en la historia aunque lo borres después: hay que rotarlo."""),
            ("uv: entornos reproducibles", """
             Un **entorno virtual** aísla las librerías de cada proyecto. `uv` lo resuelve todo: `uv init` crea el proyecto y `pyproject.toml`, `uv add httpx` agrega una dependencia y fija versiones exactas en `uv.lock`, y `uv run pytest` ejecuta dentro del entorno. El lockfile va a git: así tu compañero, el CI y el servidor del cliente instalan exactamente lo mismo que tú."""),
        ], [
            take("w01-q4"),
            quiz("w01-q6", "Esto muestra git status. ¿Qué entra si ahora haces git commit -m \"valida montos\"?",
                 ["Solo src/validador.py: es lo único en el staging area", "Los tres archivos", "src/validador.py y tests/test_validador.py", "Nada, falta git push"], 0,
                 "git commit toma la foto de lo que está en staging (\"Changes to be committed\"). Lo modificado sin add y lo no rastreado quedan fuera hasta que los agregues.",
                 snippet="""
                 On branch feat/validador
                 Changes to be committed:
                         modified:   src/validador.py

                 Changes not staged for commit:
                         modified:   tests/test_validador.py

                 Untracked files:
                         .env
                 """, lang="texto"),
            quiz("w01-q7", "Hiciste commit de .env con la API key del LLM y lo subiste. Luego lo borraste en otro commit. ¿Estás a salvo?",
                 ["No: la key sigue en la historia del repositorio. Hay que revocarla y crear otra, y agregar .env a .gitignore",
                  "Sí: el último commit ya no tiene el archivo",
                  "Sí, si el repositorio es privado",
                  "Basta con hacer git push --force"], 0,
                 "Git guarda todas las fotos. Cualquiera con acceso a la historia (o a un fork) la puede leer. Lo único seguro es rotar el secreto."),
            quiz("w01-q8", "Tu compañero clona el repo y le falla un import que a ti te funciona. ¿Qué archivo faltó versionar?",
                 ["uv.lock (junto con pyproject.toml)", ".venv/", "__pycache__/", ".env"], 0,
                 "El lockfile fija la versión exacta de cada dependencia. .venv se regenera con uv sync a partir de él; nunca se versiona."),
        ]),
    ],
    "scenario": scenario("bash", "w01-cs", "El export del ERP",
        {"de": "Carla Vélez", "rol": "Gerente de Operaciones · ElectroAustro", "canal": "WhatsApp",
         "mensaje": "Te mandé el export de ventas de noviembre que sale del SIGA. Viene separado por punto y coma, como siempre. ¿Me puedes decir rápido cuáles son las 3 tiendas que más vendieron y cuántas facturas se anularon? Es para la reunión de las 10.",
         "criterios": ["Las 3 tiendas con mayor monto total, de mayor a menor, formato 'TIENDA MONTO' con 2 decimales", "Excluir las facturas con estado ANULADA del total", "Última línea: 'Anuladas: N'"]},
        "Responde a Carla con una tubería de Bash sobre ventas_nov.csv (columnas: factura;fecha;tienda;estado;monto).",
        """
        ⟦tail -n +2 ventas_nov.csv | awk -F';' '$4 != "ANULADA" {t[$3] += $5} END {for (k in t) printf "%s %.2f\\n", k, t[k]}' | sort -k2 -n -r | head -n 3
        echo "Anuladas: $(grep -c ';ANULADA;' ventas_nov.csv)"⟧
        """,
        ["El separador es ; (en awk: -F';'). awk puede acumular por clave con un arreglo: t[$3] += $5.", "Filtra con la condición $4 != \"ANULADA\" antes de acumular; en END recorre el arreglo con for (k in t) y printf \"%s %.2f\\n\".", "Ordena con sort -k2 -n -r, recorta con head -n 3 y cuenta anuladas con grep -c ';ANULADA;'."],
        files={"ventas_nov.csv": """factura;fecha;tienda;estado;monto
F-1001;2026-11-02;CUE-CENTRO;PAGADA;2699.97
F-1002;2026-11-03;UIO-NORTE;PAGADA;795.00
F-1003;2026-11-05;CUE-CENTRO;ANULADA;477.00
F-1004;2026-11-09;MCH-PLAZA;PAGADA;2596.00
F-1005;2026-11-12;UIO-NORTE;PAGADA;1799.98
F-1006;2026-11-15;CUE-MALL;PAGADA;649.00
F-1007;2026-11-20;LOJ-CENTRO;PAGADA;1250.00
F-1008;2026-11-22;CUE-CENTRO;PAGADA;899.99
F-1009;2026-11-28;MCH-PLAZA;ANULADA;3200.00
"""}),
}
