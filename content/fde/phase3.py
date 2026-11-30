"""Fase 3 · SQL multidialecto, RAG y despliegue (semanas 17 a 20)."""
from helpers import py, sql, quiz, case, code

LESSONS = {}

DOCS = """
docs = {
    'politica-devoluciones': 'Las devoluciones se aceptan dentro de 30 días con factura. Los productos de línea blanca requieren inspección técnica antes del reembolso.',
    'politica-garantia': 'La garantía cubre defectos de fábrica por 12 meses. No cubre daños por mal uso ni variaciones de voltaje.',
}
"""

# ───────────────────────── Semana 17 · Postgres y RAG ─────────────────────────
LESSONS[17] = {
    "theory": [
        "RAG = recuperar fragmentos relevantes de tus documentos y dárselos al modelo como contexto, para que responda con tus datos y cite la fuente.",
        "Fragmentación: documentos largos se parten en trozos con solapamiento, para no cortar una idea justo en el borde.",
        "Un embedding convierte texto en un vector; textos parecidos quedan cerca. La similitud coseno mide ese \"cerca\".",
        "pgvector guarda los vectores en Postgres: ORDER BY embedding <=> $1 LIMIT 5 trae los más cercanos; un índice HNSW lo hace rápido.",
        "Búsqueda híbrida: combina coincidencia de palabras (nombres, códigos, SKUs exactos) con similitud semántica. Ninguna de las dos gana sola.",
    ],
    "items": [
        py("w17-e1", "Completa fragmentar(texto, tam, solape): parte el texto en palabras y arma fragmentos de tam palabras, avanzando tam - solape cada vez, hasta cubrir el final. Imprime cada fragmento como 'i: texto'.",
           """
           texto = 'la garantía cubre defectos de fábrica por doce meses y no cubre daños por mal uso'

           def fragmentar(texto, tam, solape):
               pass

           for i, f in enumerate(fragmentar(texto, 6, 2)):
               print(f'{i}: {f}')
           """,
           """
           texto = 'la garantía cubre defectos de fábrica por doce meses y no cubre daños por mal uso'

           def fragmentar(texto, tam, solape):
               palabras = texto.split()
               paso = tam - solape
               fragmentos = []
               for inicio in range(0, len(palabras), paso):
                   fragmentos.append(' '.join(palabras[inicio:inicio + tam]))
                   if inicio + tam >= len(palabras):
                       break
               return fragmentos

           for i, f in enumerate(fragmentar(texto, 6, 2)):
               print(f'{i}: {f}')
           """,
           ["El solape hace que las últimas palabras de un fragmento sean las primeras del siguiente.", "range(0, len(palabras), tam - solape) da los inicios; corta cuando inicio + tam alcanza el final.", "fragmentos.append(' '.join(palabras[inicio:inicio + tam])); if inicio + tam >= len(palabras): break"]),
        py("w17-e2", "Completa coseno(a, b) y recupera los 2 fragmentos más parecidos a la consulta. Imprime 'id: similitud' con 3 decimales, de mayor a menor.",
           """
           import math

           # embeddings de juguete (los reales tienen cientos de dimensiones)
           fragmentos = {
               'devoluciones#0': [0.9, 0.1, 0.0],
               'garantia#0': [0.1, 0.9, 0.2],
               'garantia#1': [0.2, 0.7, 0.6],
               'envios#0': [0.0, 0.2, 0.9],
           }
           consulta = [0.1, 0.8, 0.4]  # "¿la garantía cubre daños por voltaje?"

           def coseno(a, b):
               pass
           """,
           """
           import math

           # embeddings de juguete (los reales tienen cientos de dimensiones)
           fragmentos = {
               'devoluciones#0': [0.9, 0.1, 0.0],
               'garantia#0': [0.1, 0.9, 0.2],
               'garantia#1': [0.2, 0.7, 0.6],
               'envios#0': [0.0, 0.2, 0.9],
           }
           consulta = [0.1, 0.8, 0.4]  # "¿la garantía cubre daños por voltaje?"

           def coseno(a, b):
               punto = sum(x * y for x, y in zip(a, b))
               return punto / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))

           ranking = sorted(fragmentos, key=lambda f: coseno(fragmentos[f], consulta), reverse=True)
           for f in ranking[:2]:
               print(f'{f}: {coseno(fragmentos[f], consulta):.3f}')
           """,
           ["coseno = producto punto / (norma de a × norma de b).", "punto = sum(x * y for x, y in zip(a, b)); norma = math.sqrt(sum(x * x for x in a)).", "sorted(fragmentos, key=lambda f: coseno(fragmentos[f], consulta), reverse=True)[:2]"]),
        py("w17-e3", "Búsqueda híbrida: puntaje = ALFA × semántico + (1 − ALFA) × palabras, donde palabras = fracción de términos de la consulta presentes en el fragmento. Imprime 'id: puntaje' (3 decimales) de mayor a menor.",
           """
           ALFA = 0.5
           consulta = 'garantía REF-01'
           fragmentos = {
               'garantia#0': {'texto': 'la garantía cubre defectos de fábrica', 'semantico': 0.82},
               'ficha#REF-01': {'texto': 'REF-01 refrigeradora 420 litros garantía extendida', 'semantico': 0.55},
               'envios#0': {'texto': 'los envíos a provincia tardan 72 horas', 'semantico': 0.20},
           }
           """,
           """
           ALFA = 0.5
           consulta = 'garantía REF-01'
           fragmentos = {
               'garantia#0': {'texto': 'la garantía cubre defectos de fábrica', 'semantico': 0.82},
               'ficha#REF-01': {'texto': 'REF-01 refrigeradora 420 litros garantía extendida', 'semantico': 0.55},
               'envios#0': {'texto': 'los envíos a provincia tardan 72 horas', 'semantico': 0.20},
           }
           terminos = consulta.lower().split()

           def puntaje(f):
               palabras = f['texto'].lower().split()
               lexico = sum(t in palabras for t in terminos) / len(terminos)
               return ALFA * f['semantico'] + (1 - ALFA) * lexico

           for fid in sorted(fragmentos, key=lambda k: puntaje(fragmentos[k]), reverse=True):
               print(f'{fid}: {puntaje(fragmentos[fid]):.3f}')
           """,
           ["La parte léxica premia coincidencias exactas como un código de producto, que los embeddings suelen diluir.", "lexico = sum(t in palabras for t in terminos) / len(terminos), con todo en minúsculas.", "Ordena con sorted(..., key=lambda k: puntaje(fragmentos[k]), reverse=True)."]),
        quiz("w17-q1", "En Postgres con pgvector, ¿qué hace esta consulta?",
             ["Trae los 3 fragmentos con menor distancia coseno al embedding de la pregunta, es decir, los más parecidos",
              "Trae los 3 fragmentos más distintos a la pregunta",
              "Compara textos con LIKE",
              "Crea un índice vectorial"], 0,
             "<=> es la distancia coseno (0 = idéntico); ordenar ascendente trae los más cercanos. Con miles de filas, un índice HNSW evita comparar contra todas.",
             snippet="""
             SELECT id, contenido
             FROM fragmentos
             ORDER BY embedding <=> $1
             LIMIT 3;
             """, lang="sql"),
        case("python", "w17-cs", "Respuesta citando la fuente",
             "El cliente no acepta respuestas sin fuente: cada respuesta del sistema RAG debe indicar de qué política y fragmento salió.",
             "Fragmenta cada documento por oraciones (separadas por '. '), elige el fragmento con más palabras en común con la pregunta (en minúsculas, sin signos ¿?.,) y imprime 'Fuente: <doc>#<n>' y en otra línea el fragmento.",
             code(DOCS) + code("""
             pregunta = '¿La garantía cubre variaciones de voltaje?'
             """),
             code(DOCS) + code("""
             pregunta = '¿La garantía cubre variaciones de voltaje?'

             def limpiar(t):
                 for s in '¿?.,':
                     t = t.replace(s, '')
                 return set(t.lower().split())

             candidatos = []
             for doc, texto in docs.items():
                 for n, frag in enumerate(texto.split('. ')):
                     candidatos.append((len(limpiar(frag) & limpiar(pregunta)), doc, n, frag))
             mejor = max(candidatos, key=lambda c: c[0])
             print(f'Fuente: {mejor[1]}#{mejor[2]}')
             print(mejor[3])
             """),
             ["Primero arma todos los fragmentos con su (doc, n); luego puntúa cada uno.", "Una función limpiar que quite signos y devuelva un set de palabras; la coincidencia es len(a & b).", "max(candidatos, key=lambda c: c[0]) e imprime la fuente y el fragmento."]),
    ],
}

# ───────────────────────── Semana 18 · SQL ajeno y multidialecto ─────────────────────────
S_ERP = """
CREATE TABLE tb_cli (cod_cli TEXT PRIMARY KEY, nom_cli TEXT, cod_zon TEXT);
INSERT INTO tb_cli VALUES ('C01','Comercial Andina','Z1'),('C02','Ferretería El Sol','Z2'),('C03','Distribuidora Austro','Z1'),('C04','Comercial Loja','Z1');
CREATE TABLE tb_zon (cod_zon TEXT PRIMARY KEY, des_zon TEXT);
INSERT INTO tb_zon VALUES ('Z1','Sierra Sur'),('Z2','Costa');
CREATE TABLE tb_fac (num_fac INTEGER PRIMARY KEY, cod_cli TEXT, fec_emi TEXT, val_tot REAL, est_fac TEXT);
INSERT INTO tb_fac VALUES (1001,'C01','2026-10-02',1200.0,'A'),(1002,'C02','2026-10-05',850.5,'A'),(1003,'C01','2026-10-20',430.0,'N'),
 (1004,'C03','2026-11-03',2210.0,'A'),(1005,'C02','2026-11-15',300.0,'A'),(1006,'C01','2026-11-28',990.0,'A'),
 (1007,'C04','2026-10-12',640.0,'A'),(1008,'C04','2026-11-09',520.0,'N');
"""

LESSONS[18] = {
    "theory": [
        "En un cliente nadie te explica el esquema: lo descubres. Primero el catálogo (information_schema o sqlite_master), luego SELECT * ... LIMIT 5 de cada tabla.",
        "Los nombres crípticos (tb_fac, val_tot, est_fac) esconden reglas de negocio: pregunta qué significa cada código antes de sumar.",
        "Mismo concepto, distinto dialecto: truncar fechas es date_trunc('month', f) en Postgres y Snowflake, y DATE_TRUNC(f, MONTH) en BigQuery.",
        "Comillas de identificadores: \"tabla\" en Postgres y Snowflake, `proyecto.dataset.tabla` en BigQuery.",
        "Texto a SQL: el modelo escribe la consulta, pero tu código valida tablas permitidas, agrega LIMIT y la ejecuta con un usuario de solo lectura.",
    ],
    "items": [
        sql("w18-e1", "Llegas a una base que no diseñaste. Lista las tablas que existen (columna: name), en orden alfabético.",
            "SELECT name\nFROM sqlite_master\n",
            "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name;",
            ["sqlite_master es el catálogo de SQLite; en Postgres sería information_schema.tables.", "Filtra los objetos de tipo tabla.", "WHERE type = 'table' ORDER BY name"],
            S_ERP),
        sql("w18-e2", "El cliente te explicó que est_fac = 'N' son facturas anuladas. Total facturado válido por zona (columnas: zona, total), de mayor a menor.",
            "SELECT z.des_zon AS zona,\n",
            "SELECT z.des_zon AS zona, SUM(f.val_tot) AS total FROM tb_fac f INNER JOIN tb_cli c ON c.cod_cli = f.cod_cli INNER JOIN tb_zon z ON z.cod_zon = c.cod_zon WHERE f.est_fac <> 'N' GROUP BY z.des_zon ORDER BY total DESC;",
            ["Factura → cliente → zona: dos JOINs siguiendo los cod_.", "INNER JOIN tb_cli c ON c.cod_cli = f.cod_cli INNER JOIN tb_zon z ON z.cod_zon = c.cod_zon", "WHERE f.est_fac <> 'N' GROUP BY z.des_zon ORDER BY total DESC"],
            S_ERP),
        sql("w18-e3", "Total facturado válido por mes (columnas: mes, total), en orden cronológico. En SQLite, el mes se obtiene con strftime('%Y-%m', fecha).",
            "SELECT strftime('%Y-%m', fec_emi) AS mes,\n",
            "SELECT strftime('%Y-%m', fec_emi) AS mes, SUM(val_tot) AS total FROM tb_fac WHERE est_fac <> 'N' GROUP BY mes ORDER BY mes;",
            ["Es el date_trunc de Postgres, versión SQLite.", "SUM(val_tot) AS total ... WHERE est_fac <> 'N'", "GROUP BY mes ORDER BY mes"],
            S_ERP),
        quiz("w18-q1", "¿Cuál de estas líneas es BigQuery?",
             ["DATE_TRUNC(fec_emi, MONTH)", "date_trunc('month', fec_emi)", "strftime('%Y-%m', fec_emi)", "TRUNC(fec_emi, 'MM')"], 0,
             "BigQuery pone la fecha primero y la parte como palabra clave. Postgres y Snowflake usan date_trunc('month', f); SQLite usa strftime; TRUNC(f, 'MM') es Oracle."),
        py("w18-e4", "Guardarraíl de texto a SQL: completa tablas_usadas(sql) que devuelve, en orden alfabético, las tablas que aparecen después de FROM o JOIN; y valida(sql) que retorna 'ok' si todas están en PERMITIDAS o 'tabla no permitida: <nombre>' con la primera que no lo esté (orden alfabético).",
           """
           import re

           PERMITIDAS = {'tb_fac', 'tb_cli', 'tb_zon'}

           def tablas_usadas(sql):
               pass

           def valida(sql):
               pass

           print(valida('SELECT * FROM tb_fac f JOIN tb_cli c ON c.cod_cli = f.cod_cli'))
           print(valida('SELECT * FROM tb_fac JOIN tb_usuarios u ON u.id = 1'))
           """,
           """
           import re

           PERMITIDAS = {'tb_fac', 'tb_cli', 'tb_zon'}

           def tablas_usadas(sql):
               return sorted(set(re.findall(r'(?:FROM|JOIN)\\s+(\\w+)', sql, flags=re.IGNORECASE)))

           def valida(sql):
               for t in tablas_usadas(sql):
                   if t not in PERMITIDAS:
                       return f'tabla no permitida: {t}'
               return 'ok'

           print(valida('SELECT * FROM tb_fac f JOIN tb_cli c ON c.cod_cli = f.cod_cli'))
           print(valida('SELECT * FROM tb_fac JOIN tb_usuarios u ON u.id = 1'))
           """,
           ["Una expresión regular captura la palabra que sigue a FROM o JOIN.", "re.findall(r'(?:FROM|JOIN)\\s+(\\w+)', sql, flags=re.IGNORECASE) y luego sorted(set(...)).", "En valida, recorre las tablas y retorna el error ante la primera que no esté en PERMITIDAS."]),
    ],
}

# ───────────────────────── Semana 19 · Contenedores ─────────────────────────
LESSONS[19] = {
    "theory": [
        "Una imagen es una receta congelada (Dockerfile); un contenedor es esa receta corriendo. \"Funciona en mi máquina\" deja de ser excusa.",
        "Cada instrucción del Dockerfile es una capa cacheada: copia primero el lockfile e instala dependencias, y después el código, para no reinstalar todo en cada cambio.",
        "Imágenes livianas: bases slim o alpine, builds multi-etapa y un .dockerignore que excluya .git, .venv y node_modules.",
        "En Docker Compose cada servicio se alcanza por su nombre: la API se conecta a postgres://db:5432, no a localhost.",
        "YAML: la indentación es la sintaxis (solo espacios), y algunos valores sin comillas cambian de tipo; ante la duda, entre comillas.",
    ],
    "items": [
        quiz("w19-q1", "¿Cuál Dockerfile reconstruye más rápido cuando solo cambias código en app/?",
             ["El B: el lockfile se copia e instala antes, así esa capa queda en caché",
              "El A: copiar todo de una vez es más eficiente",
              "Son iguales: Docker siempre reinstala las dependencias",
              "Ninguno: hay que usar --no-cache"], 0,
             "Docker reutiliza capas hasta la primera que cambia. En A, cualquier cambio de código invalida el COPY . y obliga a reinstalar; en B, la instalación queda en caché mientras no cambie el lockfile.",
             snippet="""
             # A
             FROM python:3.12-slim
             WORKDIR /app
             COPY . .
             RUN pip install uv && uv sync --frozen

             # B
             FROM python:3.12-slim
             WORKDIR /app
             RUN pip install uv
             COPY pyproject.toml uv.lock ./
             RUN uv sync --frozen
             COPY app/ ./app/
             """, lang="dockerfile"),
        quiz("w19-q2", "Con este compose, ¿qué DATABASE_URL debe usar la API?",
             ["postgresql://app:secreto@db:5432/ventas",
              "postgresql://app:secreto@localhost:5432/ventas",
              "postgresql://app:secreto@127.0.0.1:5433/ventas",
              "postgresql://app:secreto@postgres:5432/ventas"], 0,
             "Dentro de la red de Compose, el hostname es el nombre del servicio (db), y el puerto es el interno del contenedor (5432). El 5433 del lado izquierdo es solo para conectarte desde tu máquina.",
             snippet="""
             services:
               db:
                 image: pgvector/pgvector:pg16
                 environment:
                   POSTGRES_USER: app
                   POSTGRES_PASSWORD: secreto
                   POSTGRES_DB: ventas
                 ports:
                   - "5433:5432"
               api:
                 build: ./api
                 depends_on:
                   - db
             """, lang="yaml"),
        quiz("w19-q3", "¿Por qué este YAML no hace lo que parece?",
             ["La indentación de web no coincide con la de api: YAML lo interpreta como otra estructura o falla al parsear",
              "YAML no admite listas",
              "Falta un punto y coma al final de cada línea",
              "build debe ir entre comillas"], 0,
             "En YAML la indentación es la sintaxis: los hermanos deben estar exactamente al mismo nivel y solo con espacios (nunca tabs).",
             snippet="""
             services:
               api:
                 build: ./api
                web:
                 build: ./web
             """, lang="yaml"),
        py("w19-e1", "depends_on define el orden de arranque. Completa orden_arranque(servicios): retorna una lista donde cada servicio aparece después de todas sus dependencias (orden topológico; ante varias opciones, la primera alfabéticamente). Imprime la lista.",
           """
           servicios = {
               'web': ['api'],
               'api': ['db', 'cache'],
               'worker': ['db'],
               'db': [],
               'cache': [],
           }

           def orden_arranque(servicios):
               pass

           print(orden_arranque(servicios))
           """,
           """
           servicios = {
               'web': ['api'],
               'api': ['db', 'cache'],
               'worker': ['db'],
               'db': [],
               'cache': [],
           }

           def orden_arranque(servicios):
               orden = []
               pendientes = dict(servicios)
               while pendientes:
                   listos = sorted(s for s, deps in pendientes.items() if all(d in orden for d in deps))
                   siguiente = listos[0]
                   orden.append(siguiente)
                   del pendientes[siguiente]
               return orden

           print(orden_arranque(servicios))
           """,
           ["En cada paso, un servicio está listo si todas sus dependencias ya arrancaron.", "Mientras queden pendientes: calcula los listos, ordénalos y arranca el primero.", "listos = sorted(s for s, deps in pendientes.items() if all(d in orden for d in deps))"]),
    ],
}

# ───────────────────────── Semana 20 · CI/CD y nube ─────────────────────────
LESSONS[20] = {
    "theory": [
        "CI: en cada push, una máquina limpia instala, corre tests y evals. CD: si todo pasa en main, despliega solo.",
        "Un workflow de GitHub Actions es YAML: on (cuándo), jobs (qué), steps (cómo); needs ordena los jobs.",
        "Los secretos se guardan en el repositorio (Settings → Secrets) y se leen con ${{ secrets.NOMBRE }}; nunca se imprimen en el log.",
        "Las evals en CI son tu red ante cambios de prompt o de modelo: si la tasa de acierto baja del umbral, el despliegue se detiene.",
        "Terraform (HCL) describe infraestructura como código: plan muestra qué cambiaría y apply lo ejecuta; el estado registra lo que existe.",
    ],
    "items": [
        quiz("w20-q1", "¿Cuándo se despliega con este workflow?",
             ["En cada push a main, y solo si el job pruebas terminó bien",
              "En cada push a cualquier rama",
              "En cada pull request, aunque fallen las pruebas",
              "Solo cuando alguien lo ejecuta a mano"], 0,
             "on.push.branches limita a main y needs: pruebas hace que desplegar espere a que pruebas termine con éxito. Si las evals fallan, no hay despliegue.",
             snippet="""
             on:
               push:
                 branches: [main]
             jobs:
               pruebas:
                 runs-on: ubuntu-latest
                 steps:
                   - uses: actions/checkout@v4
                   - run: uv sync && uv run pytest && uv run python evals/correr.py
               desplegar:
                 needs: pruebas
                 runs-on: ubuntu-latest
                 steps:
                   - run: ./desplegar.sh
                     env:
                       API_TOKEN: ${{ secrets.API_TOKEN }}
             """, lang="yaml"),
        quiz("w20-q2", "Cambiaste el tamaño de la base de datos en tu archivo .tf. ¿Qué hace terraform plan?",
             ["Muestra qué recursos se crearían, modificarían o destruirían, sin tocar nada",
              "Aplica el cambio en la nube",
              "Borra el estado y empieza de cero",
              "Valida solo la sintaxis HCL"], 0,
             "plan compara tu código con el estado real y muestra la diferencia; apply la ejecuta. Revisar el plan en el pull request es la práctica estándar.",
             snippet="""
             resource "aws_db_instance" "ventas" {
               engine         = "postgres"
               instance_class = "db.t4g.small"   # antes: db.t4g.micro
             }
             """, lang="hcl"),
        py("w20-e1", "Compuerta de evals en CI: completa decidir(actual, anterior). Falla si la tasa de acierto actual es menor a UMBRAL o si algún caso crítico que pasaba ahora falla. Imprime 'PASS' o 'FAIL' seguido de los motivos, uno por línea con '- '.",
           """
           UMBRAL = 0.80
           CRITICOS = {'c01', 'c04'}

           anterior = {'c01': True, 'c02': True, 'c03': False, 'c04': True, 'c05': True}
           actual   = {'c01': True, 'c02': True, 'c03': True, 'c04': False, 'c05': False}

           def decidir(actual, anterior):
               motivos = []
               # completa
               return motivos

           motivos = decidir(actual, anterior)
           print('FAIL' if motivos else 'PASS')
           for m in motivos:
               print('-', m)
           """,
           """
           UMBRAL = 0.80
           CRITICOS = {'c01', 'c04'}

           anterior = {'c01': True, 'c02': True, 'c03': False, 'c04': True, 'c05': True}
           actual   = {'c01': True, 'c02': True, 'c03': True, 'c04': False, 'c05': False}

           def decidir(actual, anterior):
               motivos = []
               tasa = sum(actual.values()) / len(actual)
               if tasa < UMBRAL:
                   motivos.append(f'acierto {tasa:.0%} bajo el umbral {UMBRAL:.0%}')
               for c in sorted(CRITICOS):
                   if anterior.get(c) and not actual.get(c):
                       motivos.append(f'regresión en caso crítico {c}')
               return motivos

           motivos = decidir(actual, anterior)
           print('FAIL' if motivos else 'PASS')
           for m in motivos:
               print('-', m)
           """,
           ["Dos reglas independientes: la tasa global y las regresiones en casos críticos.", "tasa = sum(actual.values()) / len(actual); formatea con :.0% para mostrar porcentaje. Motivos: 'acierto 60% bajo el umbral 80%'.", "Para cada crítico (en orden): si antes pasaba y ahora no → 'regresión en caso crítico c04'."]),
    ],
}
