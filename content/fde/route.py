"""Metadatos de la Ruta FDE: supuestos, fases, semanas y revisiones.
Fuente: "Plan de aprendizaje: Forward Deployed Engineer de IA" (René, 30-nov-2026)."""

META = {
    "id": "fde",
    "client": {
        "name": "ElectroAustro",
        "desc": "El cliente ficticio de toda la ruta: una cadena de electrodomésticos con 14 tiendas en Cuenca, Loja, Azogues, Machala y Quito, un ERP heredado (el SIGA, en Java) y muchos procesos a mano. Cada semana termina con un pedido real de alguien de su equipo, con datos sucios y criterios de aceptación.",
        "cast": [
            ["Andrés Calle", "Gerente General · quiere saber si vale la pena"],
            ["Carla Vélez", "Gerente de Operaciones · pide reportes para ayer"],
            ["Diego Ordóñez", "Jefe de TI · cuida el SIGA y la seguridad"],
            ["Paola Jara", "Jefa de tienda CUE-CENTRO · la usuaria real"],
        ],
    },
    "title": "Forward Deployed Engineer de IA",
    "subtitle": "Semana 0 de preparación + 24 semanas · ~8 h/semana · de Python de análisis a un agente de IA desplegado de punta a punta",
    "summary": (
        "El plan lleva Python a nivel de producción, suma TypeScript como segundo lenguaje y cierra con un "
        "agente de IA desplegado de punta a punta, que funciona como pieza de portafolio para roles de "
        "forward deployed engineer (FDE)."
    ),
    "assumptions": [
        ["Punto de partida", "Python, SQL y Power BI a nivel de análisis de datos. La ruta no enseña Python desde cero; lo cambia de notebooks a servicios."],
        ["Tiempo", "Unas 8 horas por semana: por ejemplo, 3 sesiones de 1,5 h entre semana y un bloque de 3,5 h el fin de semana."],
        ["Duración", "Semana 0 + 24 semanas, sin fechas fijas: avanzas a tu ritmo y la semana en curso es la primera cuyo entregable no has registrado. Si una semana toma más, se alarga; no se comprime."],
        ["Regla de oro", "Cada fase termina en un entregable que corre y vive en GitHub. Leer o ver cursos sin construir no cuenta como avance."],
        ["Asistentes de IA", "Se usan desde el día uno, como en el trabajo real de un FDE, pero cada entregable debe poder explicarse línea por línea."],
    ],
    "practiceNote": (
        "Cada semana se divide en lecciones: conceptos desde primeros principios, un puente desde Python, un ejemplo "
        "resuelto y práctica graduada, y cierra con un escenario real del cliente. Los ejercicios no reemplazan al entregable. "
        "Python y SQL corren con los runners de siempre; TypeScript en un Web Worker (los tipos se quitan, no se chequean: "
        "eso lo hace tsc en tu máquina); Bash en un shell simulado con archivos en memoria; YAML muestra la estructura que "
        "produce. C, Java y C# se practican leyendo código y simulando su modelo en Python, que es lo que el plan pide de ellos."
    ),
    "outOfScope": (
        "Go, Rust, PowerShell, Scala, R, los lenguajes móviles y C++/CUDA quedan fuera a propósito: ninguno es "
        "requisito de entrada para un FDE y sumarlos diluiría las 8 horas semanales. Después de la semana 24, "
        "el siguiente candidato es Go si apuntas a empresas de infraestructura; si no, conviene profundizar en "
        "lo que pidan los clientes reales."
    ),
    "reviewQuestions": [
        "¿El entregable corre y está en GitHub?",
        "¿Puedo explicarlo sin mirar el código?",
        "¿El ritmo de las últimas semanas es sostenible o hay que ajustarlo?",
    ],
    "reviews": [
        {"n": 1, "week": 4, "label": "fin de la semana 4"},
        {"n": 2, "week": 8, "label": "fin de la nano ruta de C"},
        {"n": 3, "week": 12, "label": "mitad de TypeScript"},
        {"n": 4, "week": 16, "label": "app publicada"},
        {"n": 5, "week": 20, "label": "sistema desplegado con CI/CD"},
        {"n": 6, "week": 24, "label": "proyecto integrador entregado"},
    ],
}

PHASES = [
    {
        "id": "f0", "short": "Preparación", "title": "Fundamentos: el mapa antes del viaje", "from": 0, "to": 0, "color": "#5B6B80",
        "intro": "Una semana de preparación (la de hoy, antes del 7 de diciembre) para los primeros principios que todo lo demás da por sabidos: qué pasa cuando se ejecuta un programa, cómo conversan un cliente y un servidor, y por qué JSON es el idioma común. Es opcional, pero ahorra mucha confusión después.",
        "exit": "Poder explicar con tus palabras qué pasa entre que escribes una URL y ves una respuesta, y por qué Python, TypeScript, C y Java se ejecutan de formas distintas.",
    },
    {
        "id": "f1", "short": "Fase 1", "title": "Python de producción y Bash", "from": 1, "to": 6, "color": "#2456A6",
        "intro": "Convierte el Python de análisis en Python de servicio: código tipado, probado, expuesto como API y capaz de llamar a modelos de lenguaje con herramientas. Bash entra en la semana 1 porque se usa todos los días desde ahí.",
        "exit": "Poder explicar a otra persona por qué el agente falla en los casos que falla, no solo que funciona en los que acierta.",
    },
    {
        "id": "c", "short": "Interludio", "title": "Nano ruta de C: procedural vs orientado a objetos", "from": 7, "to": 8, "color": "#6B4FA0",
        "intro": "C no tiene clases, así que obliga a construir a mano lo que la POO hace automáticamente; ahí se ve qué es realmente un objeto. El mismo programa —un mini agente con herramientas— se escribe tres veces: C procedural, C con \"objetos a mano\" y luego Python y TypeScript.",
        "exit": "Un repositorio con tres carpetas (c-procedural, c-objetos, python-ts) y un README de una página que explique, con tus palabras, cuándo conviene cada estilo.",
    },
    {
        "id": "f2", "short": "Fase 2", "title": "TypeScript y Next.js", "from": 9, "to": 16, "color": "#B8860B",
        "intro": "La fase más larga, porque TypeScript es la brecha más grande del perfil y la que más valor suma: al terminar, el agente de Python tiene una interfaz web que un cliente puede usar. JavaScript se aprende dentro de TypeScript, y cada semana reutiliza algo ya construido en Python para comparar ambos lenguajes.",
        "exit": "Poder construir, sin tutorial, una pantalla nueva que llame a un endpoint nuevo en una tarde.",
    },
    {
        "id": "f3", "short": "Fase 3", "title": "SQL multidialecto, RAG y despliegue", "from": 17, "to": 20, "color": "#0E7C66",
        "intro": "Prepara para lo que diferencia a un FDE de un desarrollador de demos: trabajar sobre datos que no diseñó y dejar el sistema corriendo en la infraestructura de otro. YAML entra aquí porque es el idioma de Docker Compose y de los pipelines.",
        "exit": "Que otra persona pueda clonar el repositorio y tener el sistema corriendo en menos de 15 minutos siguiendo el README.",
    },
    {
        "id": "f4", "short": "Fase 4", "title": "Proyecto integrador y lectura de Java y C#", "from": 21, "to": 24, "color": "#E85D2F",
        "intro": "Simula un encargo completo de FDE: un cliente ficticio de supply chain o retail, un sistema heredado al que hay que conectarse y una entrega con demo. Java y C# aparecen con un objetivo acotado: leer e integrarse con un sistema existente, no escribir aplicaciones nuevas en ellos.",
        "exit": "La pieza central del portafolio: en un solo repositorio, los tres lenguajes principales, una integración con código ajeno y la capacidad de explicar el valor de negocio.",
    },
]

# (semana, tema, qué aprender, entregable)
WEEKS = [
    (0, "Fundamentos: el mapa antes del viaje", ["Qué pasa al ejecutar un programa", "Cliente, servidor y HTTP desde cero", "JSON, el idioma común"], "Entorno listo: terminal abierta, git configurado con tu nombre, uv instalado y un repositorio fde-ruta en GitHub con un README que explique qué vas a construir"),
    (1, "Terminal y entorno", ["Bash: rutas, pipes, grep, variables, scripts", "git con ramas y pull requests", "uv para entornos"], "Script Bash que crea un proyecto Python listo con uv, git y carpeta de tests"),
    (2, "Python tipado y probado", ["Type hints, dataclasses, Pydantic", "Excepciones propias, logging", "pytest"], "Librería pequeña que valida y limpia un CSV de ventas, con al menos 10 tests"),
    (3, "APIs", ["HTTP y REST", "FastAPI, async/await, httpx", "Variables de entorno y secretos"], "API con FastAPI que expone la librería de la semana 2"),
    (4, "Modelos de lenguaje", ["SDK de un proveedor de LLM", "Salidas estructuradas, tool use, streaming", "Costo por tokens"], "Endpoint que extrae campos estructurados de facturas o correos en texto"),
    (5, "Agentes y MCP", ["Bucle de agente", "Diseño de herramientas", "Servidor MCP en Python"], "Agente que responde preguntas de negocio consultando una base SQLite mediante herramientas"),
    (6, "Evaluación y robustez", ["Conjuntos de evaluación (evals)", "Reintentos y límites de tiempo", "Trazas"], "Suite de 20 casos de prueba para el agente, con su tasa de acierto en el README"),
    (7, "C mínimo, procedural y encapsulación", ["gcc, tipos, punteros, struct, malloc y free", "Estilo procedural: datos y funciones separados", "Tipo opaco: privacidad como regla de módulos"], "Carpetas c-procedural y c-objetos (encapsulación) del repositorio del interludio"),
    (8, "Polimorfismo a mano y el mismo agente en Python y TS", ["Punteros a función y vtable construida a mano", "Protocol en Python; interface + class en TypeScript", "Qué escribe el lenguaje por ti"], "Repositorio del interludio completo (c-procedural, c-objetos, python-ts) con README de una página"),
    (9, "JavaScript moderno vía TypeScript", ["Tipos básicos, funciones, objetos, módulos", "Promesas y async", "Node con tsx"], "Herramienta de línea de comandos en TypeScript que lee y resume un CSV"),
    (10, "El sistema de tipos", ["Uniones, narrowing, genéricos", "Tipos utilitarios", "zod para validar en ejecución, vitest"], "La librería de la semana 2 portada a TypeScript, con sus tests"),
    (11, "Backend en Node", ["API con Hono o Express", "fetch y manejo de errores", "Variables de entorno"], "API en TypeScript que consume la API de Python de la semana 3"),
    (12, "React", ["Componentes, props, estado", "Efectos", "Formularios"], "Interfaz que muestra y filtra los datos de la API"),
    (13, "Next.js", ["App Router, Server Components", "Route handlers", "Server actions"], "App Next.js que envía preguntas al agente de la semana 5"),
    (14, "Interfaces de IA", ["Streaming de respuestas y chat", "Mostrar las llamadas a herramientas", "Vercel AI SDK"], "Chat con respuestas en streaming conectado al agente"),
    (15, "MCP en TypeScript", ["SDK oficial de MCP para TypeScript", "Diseño de herramientas", "Autenticación básica"], "Servidor MCP en TypeScript con 2 o 3 herramientas sobre datos propios"),
    (16, "Consolidación", ["Autenticación de usuarios", "Manejo de errores en la interfaz", "Despliegue en Vercel"], "La app del chat publicada con una URL pública"),
    (17, "Postgres y RAG", ["Postgres y pgvector", "Embeddings y fragmentación de documentos", "Búsqueda híbrida"], "Sistema RAG que responde sobre un conjunto de manuales o políticas, citando el fragmento usado"),
    (18, "SQL ajeno y multidialecto", ["Leer esquemas desconocidos", "Diferencias entre Postgres, Snowflake y BigQuery", "Consultas de texto a SQL"], "El agente de la semana 5 trabajando sobre una base pública que no diseñaste, con sus evals actualizadas"),
    (19, "Contenedores", ["Dockerfile e imágenes livianas", "Docker Compose en YAML"], "Todo el sistema (API Python, Postgres, app Next.js) levanta con docker compose up"),
    (20, "CI/CD y nube", ["GitHub Actions en YAML", "Despliegue del backend en un servicio administrado", "Introducción a Terraform (HCL)"], "Pipeline que corre tests y evals y despliega en cada push a main"),
    (21, "Descubrimiento y diseño", ["Brief del cliente con métricas de éxito", "Leer una API Spring Boot: Maven, controladores, DTOs, anotaciones"], "Brief de una página y diagrama de arquitectura; API Java levantada en local como \"sistema heredado\""),
    (22, "Integración", ["Conectar el agente al sistema heredado por su API", "Leer una API mínima en ASP.NET: .csproj, controladores, atributos", "Interpretar stack traces de Java y C#"], "Agente que consulta y actualiza datos del sistema heredado mediante herramientas"),
    (23, "Producción", ["Evals con casos del dominio, trazas", "Costo por consulta", "Permisos de herramientas y manejo de secretos"], "Tablero simple de calidad y costo del agente, y lista de riesgos con su mitigación"),
    (24, "Entrega", ["Contar el proyecto a una audiencia no técnica"], "Demo grabada de 5 minutos y README como caso de estudio: problema, solución, métricas y decisiones"),
]

C_INTERLUDE = {
    "sessions": [
        ["C mínimo", "Compilar con gcc, tipos, punteros, struct, malloc y free. Ejercicio: un struct Producto con nombre y precio."],
        ["Estilo procedural", "Datos y funciones viven separados: un arreglo de productos y funciones como aplicar_descuento(Producto *p, double pct). Observa que cualquier parte del programa puede cambiar p->precio sin control."],
        ["Encapsulación a mano", "Declarar un tipo opaco en el .h y definir el struct solo en el .c, con funciones de acceso. La privacidad aparece como regla de módulos, no como palabra clave."],
        ["Polimorfismo a mano", "Un struct Herramienta con un puntero a función ejecutar. El bucle del agente llama h->ejecutar(h, entrada) sin saber qué herramienta es: una vtable construida a mano."],
        ["El mismo agente en Python y TypeScript", "Clases con Protocol en Python e interface más class en TypeScript; compara qué escribe ahora el lenguaje por ti."],
    ],
    "table": [
        ["Agrupar datos", "struct", "Clase y sus atributos"],
        ["Funciones sobre los datos", "Función que recibe el puntero al struct como primer argumento", "Método; self o this es ese mismo puntero"],
        ["Ocultar el estado", "Tipo opaco y archivos .h / .c", "Campos privados (#campo en TypeScript, convención _campo en Python)"],
        ["Polimorfismo", "Punteros a función y vtable propia", "Métodos sobrescritos, interfaces y protocolos"],
        ["Memoria", "malloc y free manuales", "Recolector de basura"],
    ],
    "takeaway": "El código de un FDE mezcla ambos estilos: funciones simples para transformar datos y clases donde hay estado o varias implementaciones de una misma interfaz.",
}
