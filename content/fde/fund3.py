"""Fundamentos · Semanas 17 a 20: RAG, SQL ajeno, contenedores, YAML y CI/CD."""
from helpers import fx, scenario, lesson, quiz, take
from phase3 import S_ERP

WEEKS = {}

# ═════════════════════════ SEMANA 17 · Postgres y RAG ═════════════════════════
WEEKS[17] = {
    "lessons": [
        lesson("Embeddings desde cero", 35, [
            ("Convertir texto en números", """
             Para buscar "por significado" necesitas comparar textos, y las computadoras comparan números. Un **embedding** convierte un texto en un **vector**: una lista de números. La versión más simple es contar palabras: con el vocabulario [garantía, devolución, voltaje], el texto "garantía por voltaje" es [1, 0, 1].

             Los embeddings de un modelo hacen lo mismo con cientos de dimensiones aprendidas, donde "garantía" y "cobertura" quedan cerca aunque sean palabras distintas. La idea de fondo no cambia: texto → vector."""),
            ("Cerca = parecido", """
             Dos vectores que apuntan en la misma dirección representan textos parecidos. La **similitud coseno** mide el ángulo entre ellos: 1 es idéntico, 0 sin relación. Buscar es calcular la similitud de la pregunta contra todos los fragmentos y quedarse con los más altos. pgvector hace exactamente eso dentro de Postgres, con un índice para no comparar contra millones uno por uno."""),
        ], [
            fx("python", "w17-e4", "Embeddings de juguete: arma el vector de conteo de cada texto sobre VOCAB (cuántas veces aparece cada palabra), calcula la similitud coseno con la pregunta e imprime 'doc: similitud' (3 decimales) de mayor a menor.",
               """
               import math

               VOCAB = ['garantía', 'devolución', 'voltaje', 'días', 'factura', 'daños']
               docs = {
                   'garantia': 'la garantía no cubre daños por voltaje ni golpes',
                   'devoluciones': 'devolución dentro de 30 días con factura',
                   'envios': 'los envíos a provincia tardan 3 días',
               }
               pregunta = '¿la garantía cubre daños por voltaje?'

               def vector(texto):
                   ⟦palabras = texto.lower().replace('¿', '').replace('?', '').split()
                   return [palabras.count(v) for v in VOCAB]⟧

               def coseno(a, b):
                   ⟦punto = sum(x * y for x, y in zip(a, b))
                   na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(y * y for y in b))
                   return punto / (na * nb) if na and nb else 0.0⟧

               q = vector(pregunta)
               for d in sorted(docs, key=lambda d: coseno(vector(docs[d]), q), reverse=True):
                   print(f'{d}: {coseno(vector(docs[d]), q):.3f}')
               """,
               ["vector: limpia los signos, separa en palabras y cuenta cada palabra del vocabulario con .count.", "coseno: producto punto dividido por el producto de las normas; si una norma es 0, devuelve 0.", "return punto / (na * nb) if na and nb else 0.0"]),
            take("w17-e2"),
            take("w17-q1"),
        ]),
        lesson("Fragmentar y buscar", 30, [
            ("Por qué fragmentar", """
             No se compara la pregunta con un manual de 40 páginas: se parte en **fragmentos** (chunks) y se compara con cada uno. Muy grandes, y el fragmento mezcla temas y diluye la similitud; muy pequeños, y pierden el contexto. El **solapamiento** evita cortar una idea justo en el borde."""),
            ("Búsqueda híbrida", """
             Los embeddings captan significado pero son malos con lo exacto: códigos de producto, números de factura, nombres propios. La búsqueda por palabras es lo contrario. La **búsqueda híbrida** combina ambos puntajes, y en catálogos con SKUs casi siempre gana."""),
        ], [
            take("w17-e1"),
            take("w17-e3"),
        ]),
        lesson("Responder citando (o decir que no sabe)", 30, [
            ("El prompt de RAG", """
             Con los fragmentos elegidos, armas el prompt: las instrucciones, los fragmentos **numerados con su fuente** y la pregunta. La instrucción clave: "responde solo con esta información y cita el fragmento; si no está, dilo". Así cada respuesta es verificable."""),
            ("El umbral es una decisión de producto", """
             Si el mejor fragmento tiene una similitud baja, lo correcto es **no responder**. Un sistema que dice "no encontré eso en las políticas" genera confianza; uno que inventa con seguridad la destruye en una semana. El umbral se ajusta con evals."""),
        ], [
            fx("python", "w17-e5", "Arma el prompt de RAG: si la mejor similitud es menor que UMBRAL, imprime solo 'Sin contexto suficiente: no responder'. Si no, imprime las instrucciones, los fragmentos con puntaje >= UMBRAL numerados como '[1] (fuente) texto' en orden de puntaje, y la pregunta.",
               """
               UMBRAL = 0.5
               INSTRUCCIONES = 'Responde solo con los fragmentos y cita su número. Si no está, di que no lo sabes.'
               recuperados = [
                   ('politica-garantia#1', 'No cubre daños por variaciones de voltaje.', 0.81),
                   ('politica-garantia#0', 'La garantía cubre defectos de fábrica por 12 meses.', 0.64),
                   ('envios#0', 'Los envíos a provincia tardan 72 horas.', 0.12),
               ]

               def armar_prompt(pregunta, frags):
                   ⟦utiles = sorted([f for f in frags if f[2] >= UMBRAL], key=lambda f: f[2], reverse=True)
                   if not utiles:
                       return 'Sin contexto suficiente: no responder'
                   lineas = [INSTRUCCIONES, '']
                   for i, (fuente, texto, _p) in enumerate(utiles, 1):
                       lineas.append(f'[{i}] ({fuente}) {texto}')
                   lineas += ['', f'Pregunta: {pregunta}']
                   return '\\n'.join(lineas)⟧

               print(armar_prompt('¿La garantía cubre una subida de voltaje?', recuperados))
               print('---')
               print(armar_prompt('¿Abren los domingos?', [('envios#0', 'Los envíos a provincia tardan 72 horas.', 0.18)]))
               """,
               ["Filtra por el umbral y ordena por puntaje antes de decidir.", "Si no queda ninguno, devuelve el aviso; si quedan, arma las líneas numeradas con enumerate(utiles, 1).", "'\\n'.join(lineas) con: instrucciones, línea vacía, fragmentos, línea vacía y 'Pregunta: ...'."]),
            take("w17-cs"),
        ]),
    ],
    "scenario": scenario("python", "w17-sc", "Las políticas, sin inventar",
        {"de": "Carla Vélez", "rol": "Gerente de Operaciones · ElectroAustro", "canal": "Correo",
         "mensaje": "Los vendedores responden mal sobre garantías y devoluciones y eso nos cuesta reclamos. Si el asistente responde, que diga de qué política lo sacó. Y si no está en las políticas, que diga que no sabe: prefiero eso a que invente.",
         "criterios": ["Fragmenta cada política por oraciones ('. ')", "Puntaje = cantidad de palabras de la pregunta (sin signos, minúsculas, de 4 letras o más) presentes en el fragmento", "Si el mejor puntaje es menor a 2: 'No está en las políticas. Consulta con tu jefe de tienda.'", "Si no: 'Según <política>#<n>: <fragmento>'"]},
        "Responde las preguntas de los vendedores con la fuente citada.",
        """
        politicas = {
            'garantia': 'La garantía cubre defectos de fábrica por 12 meses. No cubre daños por variaciones de voltaje ni golpes. La garantía extendida se compra hasta 30 días después de la factura',
            'devoluciones': 'Las devoluciones se aceptan dentro de 30 días con factura. Los productos de línea blanca requieren inspección técnica antes del reembolso',
        }
        preguntas = ['¿La garantía cubre variaciones de voltaje?', '¿Puedo devolver una lavadora de línea blanca?', '¿Hacen envíos a Galápagos?']
        ⟦def palabras(t):
            for s in '¿?.,':
                t = t.replace(s, '')
            return {p for p in t.lower().split() if len(p) >= 4}

        for pregunta in preguntas:
            q = palabras(pregunta)
            mejor = max(((len(q & palabras(f)), pol, n, f) for pol, texto in politicas.items() for n, f in enumerate(texto.split('. '))),
                        key=lambda c: c[0])
            if mejor[0] < 2:
                print('No está en las políticas. Consulta con tu jefe de tienda.')
            else:
                print(f'Según {mejor[1]}#{mejor[2]}: {mejor[3]}')⟧
        """,
        ["Una función que convierta un texto en el set de palabras útiles (sin signos, minúsculas, 4+ letras).", "Para cada pregunta, puntúa todos los fragmentos de todas las políticas y quédate con el máximo.", "Si mejor[0] < 2 → no sabe; si no, cita política y número de fragmento."]),
}

# ═════════════════════════ SEMANA 18 · SQL ajeno y multidialecto ═════════════════════════
WEEKS[18] = {
    "lessons": [
        lesson("Explorar una base que no diseñaste", 30, [
            ("El catálogo es tu mapa", """
             Toda base de datos se describe a sí misma. En Postgres, `information_schema.tables` y `information_schema.columns`; en SQLite, `sqlite_master` y `pragma_table_info('tabla')`; en Snowflake y BigQuery, sus propias vistas `INFORMATION_SCHEMA`. El primer día en un cliente: listar tablas, ver columnas y tipos, y mirar 5 filas de cada tabla importante."""),
            ("Los nombres mienten (o callan)", """
             `est_fac = 'N'`, `val_tot`, `cod_zon`... los sistemas heredados están llenos de códigos. No adivines: **pregunta** qué significa cada código y anótalo en un diccionario de datos. Un total que incluye facturas anuladas es el error más caro y más común del primer mes."""),
        ], [
            take("w18-e1"),
            fx("sql", "w18-e5", "Mira la estructura de tb_fac: nombre y tipo de cada columna (columnas: name, type), en el orden en que fueron definidas.",
               "SELECT name, type\nFROM ⟦pragma_table_info('tb_fac')\nORDER BY cid⟧;",
               ["En SQLite, pragma_table_info('tabla') se consulta como si fuera una tabla.", "Trae una columna cid con la posición de cada columna.", "SELECT name, type FROM pragma_table_info('tb_fac') ORDER BY cid;"],
               setup=S_ERP),
            fx("sql", "w18-e6", "¿Qué valores distintos tiene est_fac y cuántas facturas hay de cada uno? (columnas: est_fac, n). Es lo primero que preguntarías antes de sumar.",
               "SELECT est_fac, ⟦COUNT(*) AS n\nFROM tb_fac\nGROUP BY est_fac\nORDER BY est_fac⟧;",
               ["Un GROUP BY sobre el código te muestra todos sus valores.", "COUNT(*) AS n por cada valor.", "SELECT est_fac, COUNT(*) AS n FROM tb_fac GROUP BY est_fac ORDER BY est_fac;"],
               setup=S_ERP),
        ]),
        lesson("Consultas sobre esquemas crípticos", 30, [
            ("Seguir las llaves", """
             En un esquema ajeno las relaciones casi nunca están declaradas: se deducen de los nombres (`cod_cli` en `tb_fac` y en `tb_cli`). Sigue las llaves, une de a una tabla y verifica los conteos en cada paso: si después de un JOIN tienes más filas que antes, unes por algo que no es único."""),
        ], [
            take("w18-e2"),
            take("w18-e3"),
            fx("sql", "w18-e7", "Clientes sin facturas válidas en noviembre 2026 (columna: nom_cli), en orden alfabético. Ojo: el filtro de fecha y estado va en el ON del LEFT JOIN, no en el WHERE.",
               "SELECT c.nom_cli\nFROM tb_cli c\nLEFT JOIN tb_fac f\n  ON ⟦f.cod_cli = c.cod_cli AND f.est_fac <> 'N' AND f.fec_emi BETWEEN '2026-11-01' AND '2026-11-30'\nWHERE f.num_fac IS NULL\nORDER BY c.nom_cli⟧;",
               ["Si filtras la fecha en el WHERE, el LEFT JOIN se convierte en INNER y pierdes justo a los que buscas.", "Pon en el ON la llave y además las condiciones de estado y fecha.", "ON f.cod_cli = c.cod_cli AND f.est_fac <> 'N' AND f.fec_emi BETWEEN '2026-11-01' AND '2026-11-30' WHERE f.num_fac IS NULL"],
               setup=S_ERP),
        ]),
        lesson("Mismo SQL, distintos dialectos", 25, [
            ("Lo común y lo que cambia", """
             SELECT, JOIN, GROUP BY y las window functions funcionan casi igual en todas partes. Lo que cambia: **fechas** (`date_trunc('month', f)` en Postgres y Snowflake, `DATE_TRUNC(f, MONTH)` en BigQuery), **limitar filas** (`LIMIT 10`, `TOP 10` en SQL Server, `FETCH FIRST 10 ROWS ONLY` en Oracle), **comillas de identificadores** (`"tabla"` en Postgres, `` `proyecto.dataset.tabla` `` en BigQuery, `[tabla]` en SQL Server) y la concatenación (`||` o `CONCAT`)."""),
        ], [
            take("w18-q1"),
            quiz("w18-q2", "El ERP del cliente corre sobre SQL Server. ¿Cómo pides las 10 facturas más recientes?",
                 ["SELECT TOP 10 * FROM tb_fac ORDER BY fec_emi DESC;", "SELECT * FROM tb_fac ORDER BY fec_emi DESC LIMIT 10;", "SELECT * FROM tb_fac LIMIT 10 ORDER BY fec_emi DESC;", "SELECT FIRST(10) * FROM tb_fac;"], 0,
                 "SQL Server usa TOP n justo después de SELECT (o OFFSET ... FETCH NEXT). LIMIT es de Postgres, MySQL, SQLite, Snowflake y BigQuery."),
            quiz("w18-q3", "En BigQuery, ¿cómo se referencia la tabla de ventas del proyecto electroaustro, dataset siga?",
                 ["`electroaustro.siga.ventas`", "\"electroaustro\".\"siga\".\"ventas\"", "[electroaustro].[siga].[ventas]", "electroaustro:siga:ventas"], 0,
                 "BigQuery usa backticks y la ruta proyecto.dataset.tabla. Las comillas dobles son de Postgres/Snowflake y los corchetes de SQL Server."),
        ]),
        lesson("Texto a SQL, con guardarraíles", 20, [
            ("El modelo escribe, tu código decide", """
             Un LLM puede traducir "¿qué zona vendió más en noviembre?" a SQL si le das el esquema y el diccionario de datos (qué significa `est_fac`). Pero lo que el modelo escribe es una **propuesta**: tu código valida que solo lea tablas permitidas, agrega un LIMIT, lo ejecuta con un usuario de solo lectura y con timeout. Y lo evalúas con preguntas cuyas respuestas conoces."""),
        ], [
            take("w18-e4"),
        ]),
    ],
    "scenario": scenario("sql", "w18-sc", "¿Qué zona creció más?",
        {"de": "Andrés Calle", "rol": "Gerente General · ElectroAustro", "canal": "Correo",
         "mensaje": "Para el directorio del viernes: ¿cuánto vendió cada zona en octubre y en noviembre, y cuánto creció en porcentaje? Ojo con las anuladas, que la vez pasada alguien las sumó.",
         "criterios": ["Columnas: zona, octubre, noviembre, crecimiento_pct", "Solo facturas válidas (est_fac <> 'N')", "crecimiento_pct = (noviembre - octubre) / octubre * 100, redondeado a 1", "Ordenado por crecimiento_pct de mayor a menor"]},
        "Escribe la consulta para el directorio sobre el esquema del SIGA.",
        """
        WITH por_mes AS (
          SELECT z.des_zon AS zona,
                 ⟦SUM(CASE WHEN f.fec_emi BETWEEN '2026-10-01' AND '2026-10-31' THEN f.val_tot ELSE 0 END) AS octubre,
                 SUM(CASE WHEN f.fec_emi BETWEEN '2026-11-01' AND '2026-11-30' THEN f.val_tot ELSE 0 END) AS noviembre
          FROM tb_fac f
          JOIN tb_cli c ON c.cod_cli = f.cod_cli
          JOIN tb_zon z ON z.cod_zon = c.cod_zon
          WHERE f.est_fac <> 'N'
          GROUP BY z.des_zon
        )
        SELECT zona, octubre, noviembre, ROUND((noviembre - octubre) / octubre * 100, 1) AS crecimiento_pct
        FROM por_mes
        ORDER BY crecimiento_pct DESC⟧;
        """,
        ["Pivotea por mes con SUM(CASE WHEN fecha en el mes THEN val_tot ELSE 0 END), agrupando por zona.", "Filtra las anuladas en el WHERE de la CTE y une factura → cliente → zona.", "En la consulta final: ROUND((noviembre - octubre) / octubre * 100, 1) AS crecimiento_pct y ORDER BY crecimiento_pct DESC."],
        setup=S_ERP),
}

# ═════════════════════════ SEMANA 19 · Contenedores y YAML ═════════════════════════
WEEKS[19] = {
    "lessons": [
        lesson("Contenedores desde primeros principios", 30, [
            ("\"En mi máquina funciona\"", """
             Tu API necesita Python 3.12, ciertas librerías, variables de entorno y un Postgres con pgvector. En el servidor del cliente hay otra versión de todo. Un **contenedor** empaqueta tu programa **con todo lo que necesita** (sistema de archivos, dependencias, configuración) y lo ejecuta aislado. Si corre en tu máquina, corre igual allá."""),
            ("Imagen y contenedor", """
             Una **imagen** es la plantilla congelada, construida a partir de un `Dockerfile` (receta: "parte de python:3.12-slim, copia el lockfile, instala, copia el código, ejecuta uvicorn"). Un **contenedor** es una imagen en ejecución: puedes tener varios de la misma imagen. No es una máquina virtual: comparte el núcleo del sistema operativo, por eso arranca en segundos.

             Cada instrucción del Dockerfile crea una **capa** cacheada; por eso el orden de las instrucciones decide si un build tarda 5 segundos o 5 minutos."""),
        ], [
            quiz("w19-q4", "¿Cuál es la relación correcta?",
                 ["Dockerfile → (docker build) → imagen → (docker run) → uno o más contenedores", "imagen → Dockerfile → contenedor", "Un contenedor es una máquina virtual con su propio sistema operativo completo", "docker compose reemplaza al Dockerfile"], 0,
                 "El Dockerfile es la receta; la imagen, el plato congelado; el contenedor, ese plato servido (puedes servir varios). Compose solo orquesta varios contenedores juntos."),
            take("w19-q1"),
        ]),
        lesson("YAML desde cero", 35, [
            ("YAML es JSON para humanos", """
             YAML describe las mismas estructuras que JSON (objetos, listas, textos, números, booleanos, null) con menos símbolos: la **indentación** reemplaza a las llaves. `clave: valor` es una entrada de un objeto; `- elemento` es un elemento de lista. Todo lo que está más indentado pertenece a lo de arriba. Solo espacios, nunca tabs.

             En este runner escribes YAML y ves el JSON que produce: esa traducción mental es la habilidad entera."""),
            ("Las trampas", """
             YAML adivina tipos: `puerto: 5432` es número, `activo: true` es booleano, `version: 3.10` es el número 3.1 (¡se pierde el cero!) y en YAML antiguo `no` era `false` (el famoso caso de Noruega, código `NO`). Ante la duda, **entre comillas**: `version: "3.10"`, `pais: "NO"`, `"5432:5432"`. Los textos largos van con `|` (conserva saltos de línea)."""),
        ], [
            fx("yaml", "w19-e2", "Escribe en YAML este objeto: servicio api, puerto 8000 (número), debug falso, version de Python \"3.10\" como texto y la lista de tiendas CUE-CENTRO y UIO-NORTE.",
               """
               servicio: api
               ⟦puerto: 8000
               debug: false
               version: "3.10"
               tiendas:
                 - CUE-CENTRO
                 - UIO-NORTE⟧
               """,
               ["Cada clave en su línea: clave: valor. Las listas con '- ' indentado bajo su clave.", "version debe ir entre comillas: sin ellas YAML la convierte en el número 3.1.", "tiendas:\\n  - CUE-CENTRO\\n  - UIO-NORTE"]),
            fx("yaml", "w19-e3", "Una lista de objetos: describe dos herramientas del agente, cada una con nombre, solo_lectura (booleano) y parametros (lista de textos). consultar_stock: true, [sku, tienda]; reservar: false, [sku, tienda, cantidad].",
               """
               herramientas:
                 ⟦- nombre: consultar_stock
                   solo_lectura: true
                   parametros: [sku, tienda]
                 - nombre: reservar
                   solo_lectura: false
                   parametros:
                     - sku
                     - tienda
                     - cantidad⟧
               """,
               ["Cada elemento de la lista empieza con '- ' y sus campos siguen alineados debajo.", "Las listas cortas también se pueden escribir en línea: [sku, tienda].", "- nombre: consultar_stock\\n  solo_lectura: true\\n  parametros: [sku, tienda]"]),
            take("w19-q3"),
            fx("yaml", "w19-e4", "Corrige este YAML con trampas: el país de la sucursal es el texto \"NO\" (Noruega), el mapeo de puertos debe quedar como el texto \"5433:5432\" y el mensaje de bienvenida debe conservar sus dos líneas con |.",
               """
               sucursal:
                 pais: ⟦"NO"⟧
                 puertos:
                   - ⟦"5433:5432"⟧
               bienvenida: ⟦|
                 Hola, soy el asistente de ElectroAustro.
                 Pregúntame por stock y garantías.⟧
               """,
               ["Las comillas fuerzan texto: \"NO\" y \"5433:5432\".", "Con | YAML conserva los saltos de línea del bloque indentado que sigue.", "bienvenida: | y debajo las dos líneas indentadas."]),
        ]),
        lesson("Docker Compose", 30, [
            ("Varios contenedores como un sistema", """
             Tu sistema tiene tres piezas: la API de Python, Postgres y la app Next.js. **Docker Compose** las describe en un `docker-compose.yml` y las levanta juntas con `docker compose up`. Cada servicio dice su imagen (o cómo construirla), sus variables de entorno, sus puertos y de quién depende.

             Dentro de la red de Compose, cada servicio se alcanza **por su nombre**: la API habla con `db:5432`, no con `localhost`. Los `ports` solo sirven para entrar desde tu máquina."""),
        ], [
            take("w19-q2"),
            take("w19-e1"),
            fx("yaml", "w19-e5", "Escribe el servicio api del compose: se construye desde ./api, expone el puerto 8000 como \"8000:8000\", tiene la variable DATABASE_URL apuntando a postgresql://app:secreto@db:5432/ventas y depende de db.",
               """
               services:
                 api:
                   ⟦build: ./api
                   ports:
                     - "8000:8000"
                   environment:
                     DATABASE_URL: postgresql://app:secreto@db:5432/ventas
                   depends_on:
                     - db⟧
               """,
               ["Cuatro claves bajo api: build, ports, environment y depends_on.", "ports y depends_on son listas; environment es un objeto clave: valor.", "Fíjate en el host de la URL: db (el nombre del servicio), no localhost."]),
        ]),
    ],
    "scenario": scenario("yaml", "w19-sc", "Levantar todo con un comando",
        {"de": "Diego Ordóñez", "rol": "Jefe de TI · ElectroAustro", "canal": "Correo",
         "mensaje": "Para la prueba en nuestro servidor necesito levantar todo con un solo comando. Nuestro servidor ya usa el puerto 5432 para el Postgres del SIGA, así que el de ustedes no puede usar ese puerto hacia afuera.",
         "criterios": ["Servicio db: imagen pgvector/pgvector:pg16, POSTGRES_PASSWORD secreto, puerto \"5433:5432\", volumen datos:/var/lib/postgresql/data", "Servicio api: build ./api, DATABASE_URL postgresql://postgres:secreto@db:5432/postgres, puerto \"8000:8000\", depende de db", "Servicio web: build ./web, AGENTE_URL http://api:8000, puerto \"3000:3000\", depende de api", "Volumen nombrado datos declarado al final"]},
        "Escribe el docker-compose.yml completo.",
        """
        services:
          ⟦db:
            image: pgvector/pgvector:pg16
            environment:
              POSTGRES_PASSWORD: secreto
            ports:
              - "5433:5432"
            volumes:
              - datos:/var/lib/postgresql/data
          api:
            build: ./api
            environment:
              DATABASE_URL: postgresql://postgres:secreto@db:5432/postgres
            ports:
              - "8000:8000"
            depends_on:
              - db
          web:
            build: ./web
            environment:
              AGENTE_URL: http://api:8000
            ports:
              - "3000:3000"
            depends_on:
              - api
        volumes:
          datos: {}⟧
        """,
        ["Tres servicios bajo services y una sección volumes al final, al mismo nivel que services.", "Dentro de la red, api usa db:5432 aunque hacia afuera se publique en 5433; web usa http://api:8000.", "Un volumen nombrado se declara como 'datos: {}' bajo volumes y se monta como '- datos:/var/lib/postgresql/data'."]),
}

# ═════════════════════════ SEMANA 20 · CI/CD y nube ═════════════════════════
WEEKS[20] = {
    "lessons": [
        lesson("CI: una máquina limpia que desconfía de ti", 35, [
            ("Por qué CI", """
             "En mi máquina pasan los tests" no prueba nada: tu máquina tiene archivos, variables y versiones que nadie más tiene. **Integración continua** es una máquina limpia que, en cada push, clona el repo, instala desde el lockfile y corre tests y evals. Si algo falla (código de salida distinto de 0), el cambio no avanza. **Despliegue continuo** agrega el último paso: si todo pasó en `main`, publica."""),
            ("Anatomía de un workflow", """
             Un workflow de GitHub Actions es un YAML en `.github/workflows/`: `on` (cuándo corre: push, pull_request, un horario), `jobs` (trabajos, que corren en paralelo salvo que uno diga `needs`) y en cada job, `runs-on` (la máquina) y `steps` (pasos: `uses` para una acción hecha, `run` para un comando). Los secretos se leen como `${{ secrets.NOMBRE }}`. Este mismo proyecto, PCT, se despliega con uno así."""),
        ], [
            take("w20-q1"),
            fx("yaml", "w20-e2", "Escribe el workflow de pruebas: se llama Pruebas, corre en push a main y en pull_request, y tiene un job test en ubuntu-latest con tres pasos: uses actions/checkout@v4, uses astral-sh/setup-uv@v6 y run uv run pytest.",
               """
               name: Pruebas
               ⟦on:
                 push:
                   branches: [main]
                 pull_request:
               jobs:
                 test:
                   runs-on: ubuntu-latest
                   steps:
                     - uses: actions/checkout@v4
                     - uses: astral-sh/setup-uv@v6
                     - run: uv run pytest⟧
               """,
               ["on lleva dos disparadores; pull_request sin nada más debajo queda como null.", "jobs → test → runs-on y steps; cada paso es un elemento de lista con uses o run.", "steps:\\n  - uses: actions/checkout@v4\\n  - uses: astral-sh/setup-uv@v6\\n  - run: uv run pytest"]),
        ]),
        lesson("La compuerta de evals", 25, [
            ("Los prompts también se rompen", """
             Cambiar una línea del system prompt o subir de versión el modelo puede mejorar diez casos y romper dos que eran críticos. Correr las evals en CI convierte esa regresión en un pipeline rojo antes de que llegue al cliente. La compuerta compara contra un umbral y contra la corrida anterior."""),
        ], [
            take("w20-e1"),
        ]),
        lesson("Infraestructura como código", 25, [
            ("Describir en vez de hacer clics", """
             Crear una base de datos haciendo clics en un panel no deja rastro ni se puede repetir. Con **Terraform** describes la infraestructura en archivos `.tf` (lenguaje HCL): "quiero una base Postgres de este tamaño". `terraform plan` compara lo descrito con lo que existe y muestra la diferencia; `terraform apply` la ejecuta. El **estado** registra qué recursos creó Terraform. Los cambios de infraestructura pasan a revisarse en un pull request, como el código."""),
        ], [
            take("w20-q2"),
            quiz("w20-q3", "En este HCL, ¿de dónde sale el valor de engine_version?",
                 ["De la variable pg_version, declarada en el bloque variable (por defecto \"16\")", "De la versión de Terraform instalada", "Es un texto literal \"var.pg_version\"", "Del panel de AWS"], 0,
                 "var.nombre referencia una variable declarada en el mismo módulo; se puede sobrescribir por ambiente (archivos .tfvars). Es la configuración externa de la semana 3, aplicada a la infraestructura.",
                 snippet="""
                 variable "pg_version" {
                   type    = string
                   default = "16"
                 }

                 resource "aws_db_instance" "agente" {
                   engine         = "postgres"
                   engine_version = var.pg_version
                   instance_class = "db.t4g.micro"
                 }
                 """, lang="hcl"),
        ]),
    ],
    "scenario": scenario("yaml", "w20-sc", "Que nada llegue a producción sin pasar las evals",
        {"de": "Diego Ordóñez", "rol": "Jefe de TI · ElectroAustro", "canal": "Correo",
         "mensaje": "Ya nos pasó que alguien cambió el prompt un viernes y el lunes el agente respondía cualquier cosa. Quiero que el despliegue sea automático, pero que sea imposible publicar si fallan los tests o las evals.",
         "criterios": ["Workflow 'Desplegar agente', solo en push a main", "Job calidad (ubuntu-latest): checkout@v4, setup-uv@v6, 'uv run pytest' y 'uv run python evals/correr.py --umbral 0.8'", "Job desplegar (ubuntu-latest) que necesita a calidad, con un paso run './desplegar.sh' y la variable API_TOKEN desde secrets.API_TOKEN"]},
        "Escribe el workflow completo.",
        """
        name: Desplegar agente
        ⟦on:
          push:
            branches: [main]
        jobs:
          calidad:
            runs-on: ubuntu-latest
            steps:
              - uses: actions/checkout@v4
              - uses: astral-sh/setup-uv@v6
              - run: uv run pytest
              - run: uv run python evals/correr.py --umbral 0.8
          desplegar:
            needs: calidad
            runs-on: ubuntu-latest
            steps:
              - run: ./desplegar.sh
                env:
                  API_TOKEN: ${{ secrets.API_TOKEN }}⟧
        """,
        ["Dos jobs; el segundo lleva needs: calidad para esperar al primero (y no correr si falla).", "Cada comando es un paso run; las variables de un paso van en env dentro de ese paso.", "API_TOKEN: ${{ secrets.API_TOKEN }} — en YAML, ${{ ... }} es texto normal; GitHub lo reemplaza al ejecutar."]),
}
