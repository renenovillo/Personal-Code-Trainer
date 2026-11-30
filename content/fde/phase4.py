"""Fase 4 · Proyecto integrador y lectura de Java y C# (semanas 21 a 24).
Java y C# se practican leyendo: el objetivo del plan es integrarse con un sistema existente."""
from helpers import py, quiz, case, code

LESSONS = {}

# ───────────────────────── Semana 21 · Descubrimiento y diseño ─────────────────────────
LESSONS[21] = {
    "theory": [
        "Un brief de una página: problema del cliente, usuarios, alcance (qué sí y qué no), métricas de éxito, riesgos y supuestos.",
        "Una métrica de éxito es medible, tiene línea base y meta: \"bajar de 2 días a 2 horas el tiempo de respuesta a consultas de inventario\".",
        "Spring Boot: el pom.xml (Maven) declara dependencias; un @RestController agrupa endpoints; @GetMapping/@PostMapping mapean rutas.",
        "@PathVariable toma un trozo de la URL ({id}); @RequestBody convierte el JSON entrante en un objeto Java.",
        "Los DTOs (record PedidoDTO(...)) definen la forma del JSON que entra y sale: léelos primero, son el contrato de la API.",
    ],
    "items": [
        quiz("w21-q1", "¿Cuál es la mejor métrica de éxito para el brief del cliente de retail?",
             ["Reducir de 48 h a menos de 4 h el tiempo para responder una consulta de stock entre tiendas, medido en los tickets de soporte durante 4 semanas",
              "Que el agente sea rápido y preciso",
              "Implementar un agente con RAG, MCP y Next.js",
              "Lograr 100% de satisfacción de los usuarios"], 0,
             "Tiene línea base, meta, fuente de medición y ventana de tiempo. Las otras son deseos (\"rápido\"), entregables técnicos o metas imposibles de verificar."),
        quiz("w21-q2", "¿Qué petición HTTP atiende este método del sistema heredado?",
             ["GET /api/pedidos/{id}, por ejemplo GET /api/pedidos/1042",
              "POST /pedidos con el id en el cuerpo",
              "GET /api/pedidos?id=1042",
              "GET /PedidoController/obtener"], 0,
             "@RequestMapping de la clase fija el prefijo /api/pedidos; @GetMapping(\"/{id}\") agrega el segmento variable, que @PathVariable entrega como parámetro.",
             snippet="""
             @RestController
             @RequestMapping("/api/pedidos")
             public class PedidoController {

                 @GetMapping("/{id}")
                 public PedidoDTO obtener(@PathVariable Long id) {
                     return servicio.buscar(id);
                 }
             }
             """, lang="java"),
        quiz("w21-q3", "¿Qué JSON devuelve la API cuando responde con este DTO?",
             ["{\"id\": 1042, \"cliente\": \"C01\", \"cantidad\": 3, \"estado\": \"PENDIENTE\"}",
              "{\"PedidoDTO\": {\"id\": 1042}}",
              "[1042, \"C01\", 3, \"PENDIENTE\"]",
              "Un XML con la etiqueta <PedidoDTO>"], 0,
             "Spring serializa cada componente del record como un campo JSON con su mismo nombre; el enum viaja como texto. Este es el contrato que tu herramienta del agente debe respetar.",
             snippet="""
             public record PedidoDTO(Long id, String cliente, int cantidad, EstadoPedido estado) {}

             public enum EstadoPedido { PENDIENTE, DESPACHADO, ANULADO }
             """, lang="java"),
        quiz("w21-q4", "Necesitas saber qué versión de Spring Boot y qué driver de base de datos usa el sistema heredado. ¿Dónde miras?",
             ["En el pom.xml: <parent> trae la versión de Spring Boot y <dependencies> los drivers",
              "En el README, que siempre está actualizado",
              "En application.properties",
              "En la carpeta target/"], 0,
             "pom.xml es el pyproject.toml de Maven. application.properties tiene la configuración (URLs, puertos) y target/ es salida de compilación."),
    ],
}

# ───────────────────────── Semana 22 · Integración ─────────────────────────
LEGACY = """
respuesta_legacy = {
    'codArt': 'REF-01', 'desArt': 'Refrigeradora 420L', 'stkDisp': '12',
    'bodegas': [{'codBod': 'CUE', 'cant': 8}, {'codBod': 'UIO', 'cant': 4}],
    'fecAct': '28/11/2026',
}
"""

LESSONS[22] = {
    "theory": [
        "Integrar = traducir: el sistema heredado habla su idioma (codArt, stkDisp, fechas dd/mm/aaaa); tu herramienta lo convierte a un esquema limpio y estable.",
        "ASP.NET: [Route(\"api/[controller]\")] usa el nombre de la clase sin \"Controller\"; [HttpGet(\"{id}\")] agrega el segmento; el .csproj es su pyproject.toml.",
        "Un stack trace se lee buscando la primera línea de TU código (o el último \"Caused by\" en Java): ahí está la causa, no en las líneas del framework.",
        "Herramientas que escriben datos: valida permisos y límites ANTES de llamar al sistema heredado, y registra quién pidió qué.",
        "Idempotencia: si la llamada falla a la mitad y reintentas, no debe duplicar el movimiento (usa una clave de idempotencia).",
    ],
    "items": [
        quiz("w22-q1", "¿En qué URL responde este endpoint ASP.NET?",
             ["GET /api/inventario/REF-01", "GET /api/InventarioController/REF-01", "GET /inventario?sku=REF-01", "GET /api/[controller]/REF-01"], 0,
             "[controller] se reemplaza por el nombre de la clase sin el sufijo Controller; el enrutamiento no distingue mayúsculas. [HttpGet(\"{sku}\")] agrega el segmento.",
             snippet="""
             [ApiController]
             [Route("api/[controller]")]
             public class InventarioController : ControllerBase
             {
                 [HttpGet("{sku}")]
                 public ActionResult<StockDto> Obtener(string sku) => _repo.Buscar(sku);
             }
             """, lang="csharp"),
        quiz("w22-q2", "Tu agente recibió un 500 del sistema heredado y este es el log. ¿Cuál es la causa raíz?",
             ["Un NullPointerException en PedidoService.calcularTotal (línea 57): un pedido sin lista de items",
              "Un problema de Tomcat, porque aparece primero",
              "Un error de Spring en DispatcherServlet",
              "La base de datos está caída"], 0,
             "Las primeras líneas son el envoltorio del framework. El último \"Caused by\" y la primera línea con el paquete de la app (com.cliente...) señalan dónde falla: ahí le preguntas al equipo del cliente si un pedido puede venir sin items.",
             snippet="""
             jakarta.servlet.ServletException: Request processing failed
                 at org.springframework.web.servlet.DispatcherServlet.doDispatch(DispatcherServlet.java:1089)
                 at org.apache.catalina.core.StandardWrapperValve.invoke(StandardWrapperValve.java:197)
             Caused by: java.lang.NullPointerException: Cannot invoke "java.util.List.size()" because "items" is null
                 at com.cliente.pedidos.PedidoService.calcularTotal(PedidoService.java:57)
                 at com.cliente.pedidos.PedidoController.obtener(PedidoController.java:31)
             """, lang="texto"),
        py("w22-e1", "Traduce la respuesta del sistema heredado al esquema limpio de tu herramienta: {'sku', 'nombre', 'stock_total' (int), 'por_bodega' (dict código → cantidad), 'actualizado' (fecha ISO aaaa-mm-dd)}. Imprime el dict.",
           LEGACY,
           code(LEGACY) + "\n" + code("""
           def traducir(r):
               d, m, a = r['fecAct'].split('/')
               return {
                   'sku': r['codArt'],
                   'nombre': r['desArt'],
                   'stock_total': int(r['stkDisp']),
                   'por_bodega': {b['codBod']: b['cant'] for b in r['bodegas']},
                   'actualizado': f'{a}-{m}-{d}',
               }

           print(traducir(respuesta_legacy))
           """),
           ["Campo por campo: renombra, convierte tipos (stkDisp viene como texto) y reordena la fecha.", "Una comprensión de diccionario para las bodegas: {b['codBod']: b['cant'] for b in r['bodegas']}.", "d, m, a = r['fecAct'].split('/') y luego f'{a}-{m}-{d}'."]),
        py("w22-e2", "Herramienta de escritura con guardarraíles: completa ajustar_stock(usuario, sku, delta). Reglas, en este orden: el rol debe estar en PUEDEN_AJUSTAR ('sin permiso'), |delta| <= LIMITE ('excede el límite'), el stock no puede quedar negativo ('stock insuficiente'). Si todo pasa, aplica el ajuste y retorna {'ok': True, 'stock': nuevo}; si no, {'ok': False, 'error': motivo}.",
           """
           STOCK = {'REF-01': 12}
           PUEDEN_AJUSTAR = {'bodeguero', 'supervisor'}
           LIMITE = 20

           def ajustar_stock(usuario, sku, delta):
               pass

           print(ajustar_stock({'nombre': 'Ana', 'rol': 'vendedor'}, 'REF-01', -2))
           print(ajustar_stock({'nombre': 'Luis', 'rol': 'bodeguero'}, 'REF-01', -50))
           print(ajustar_stock({'nombre': 'Luis', 'rol': 'bodeguero'}, 'REF-01', -15))
           print(ajustar_stock({'nombre': 'Marta', 'rol': 'supervisor'}, 'REF-01', -5))
           """,
           """
           STOCK = {'REF-01': 12}
           PUEDEN_AJUSTAR = {'bodeguero', 'supervisor'}
           LIMITE = 20

           def ajustar_stock(usuario, sku, delta):
               if usuario['rol'] not in PUEDEN_AJUSTAR:
                   return {'ok': False, 'error': 'sin permiso'}
               if abs(delta) > LIMITE:
                   return {'ok': False, 'error': 'excede el límite'}
               nuevo = STOCK[sku] + delta
               if nuevo < 0:
                   return {'ok': False, 'error': 'stock insuficiente'}
               STOCK[sku] = nuevo
               return {'ok': True, 'stock': nuevo}

           print(ajustar_stock({'nombre': 'Ana', 'rol': 'vendedor'}, 'REF-01', -2))
           print(ajustar_stock({'nombre': 'Luis', 'rol': 'bodeguero'}, 'REF-01', -50))
           print(ajustar_stock({'nombre': 'Luis', 'rol': 'bodeguero'}, 'REF-01', -15))
           print(ajustar_stock({'nombre': 'Marta', 'rol': 'supervisor'}, 'REF-01', -5))
           """,
           ["Valida todo antes de tocar STOCK: si una regla falla, nada cambia.", "Tres if con return temprano, en el orden pedido; abs(delta) para el límite.", "nuevo = STOCK[sku] + delta; si nuevo < 0 → 'stock insuficiente'; si no, guarda y retorna {'ok': True, 'stock': nuevo}."]),
    ],
}

# ───────────────────────── Semana 23 · Producción ─────────────────────────
TRAZAS = """
trazas = [
    {'id': 'q1', 'tokens_in': 3200, 'tokens_out': 400, 'latencia_ms': 2100, 'correcta': True},
    {'id': 'q2', 'tokens_in': 5100, 'tokens_out': 650, 'latencia_ms': 3900, 'correcta': True},
    {'id': 'q3', 'tokens_in': 2800, 'tokens_out': 300, 'latencia_ms': 1700, 'correcta': False},
    {'id': 'q4', 'tokens_in': 4000, 'tokens_out': 500, 'latencia_ms': 2600, 'correcta': True},
    {'id': 'q5', 'tokens_in': 9000, 'tokens_out': 900, 'latencia_ms': 6200, 'correcta': True},
]
PRECIO_IN, PRECIO_OUT = 3.00, 15.00  # USD por millón de tokens
"""

LESSONS[23] = {
    "theory": [
        "Un tablero mínimo de producción: tasa de acierto (evals del dominio), costo por consulta, latencia (mediana y p95) y volumen.",
        "Promedios engañan con la latencia: la mediana dice la experiencia típica; el p95, la de los usuarios que más esperan.",
        "Los logs y trazas nunca deben contener secretos ni datos personales en claro: enmascara antes de registrar.",
        "Mínimo privilegio: cada herramienta con los permisos justos; las que escriben datos, con confirmación o límites.",
        "Lista de riesgos: probabilidad × impacto para priorizar, y para cada uno, una mitigación concreta con responsable.",
    ],
    "items": [
        py("w23-e1", "Arma el resumen del tablero: imprime 'Acierto: X%' (sin decimales), 'Costo/consulta: $Y' (4 decimales, promedio), 'Latencia mediana: Z ms' y 'Consulta más cara: <id>'.",
           TRAZAS,
           code(TRAZAS) + "\n" + code("""
           import statistics

           def costo(t):
               return t['tokens_in'] / 1e6 * PRECIO_IN + t['tokens_out'] / 1e6 * PRECIO_OUT

           acierto = sum(t['correcta'] for t in trazas) / len(trazas)
           print(f'Acierto: {acierto * 100:.0f}%')
           print(f'Costo/consulta: ${sum(costo(t) for t in trazas) / len(trazas):.4f}')
           print(f"Latencia mediana: {statistics.median(t['latencia_ms'] for t in trazas)} ms")
           print(f"Consulta más cara: {max(trazas, key=costo)['id']}")
           """),
           ["Cuatro métricas, cada una en una línea; el costo es el de la semana 4.", "statistics.median sobre las latencias; max(trazas, key=costo) para la más cara.", "Formatos: :.0f para el porcentaje y :.4f para el costo."]),
        py("w23-e2", "Antes de guardar una traza, enmascara secretos y correos: completa enmascarar(texto) para reemplazar claves con forma 'sk-' + 8 o más caracteres alfanuméricos por 'sk-***' y correos por '***@<dominio>'. Imprime cada línea enmascarada.",
           """
           import re

           lineas = [
               'llamando al proveedor con key sk-a1B2c3D4e5F6g7',
               'usuario rene@establish.com pidió stock de REF-01',
               'reintento 2 para ana.perez@cliente.com.ec',
           ]

           def enmascarar(texto):
               pass

           for l in lineas:
               print(enmascarar(l))
           """,
           """
           import re

           lineas = [
               'llamando al proveedor con key sk-a1B2c3D4e5F6g7',
               'usuario rene@establish.com pidió stock de REF-01',
               'reintento 2 para ana.perez@cliente.com.ec',
           ]

           def enmascarar(texto):
               texto = re.sub(r'sk-[A-Za-z0-9]{8,}', 'sk-***', texto)
               return re.sub(r'[\\w.+-]+@([\\w-]+(?:\\.[\\w-]+)+)', r'***@\\1', texto)

           for l in lineas:
               print(enmascarar(l))
           """,
           ["Dos re.sub encadenados: primero las claves, luego los correos.", "Clave: r'sk-[A-Za-z0-9]{8,}'. Correo: captura el dominio con un grupo y reutilízalo con \\1 en el reemplazo.", "re.sub(r'[\\w.+-]+@([\\w-]+(?:\\.[\\w-]+)+)', r'***@\\1', texto)"]),
        quiz("w23-q1", "El agente tiene las herramientas consultar_stock y ajustar_stock. ¿Qué configuración de permisos es la correcta para el piloto?",
             ["consultar_stock para todos; ajustar_stock solo para roles autorizados, con límite por operación y registro de quién lo pidió",
              "Las dos para todos, porque el modelo sabe cuándo usarlas",
              "Ninguna herramienta de escritura, nunca",
              "Las dos con la cuenta de administrador del sistema heredado, para evitar errores de permisos"], 0,
             "Mínimo privilegio: leer es de bajo riesgo; escribir se limita por rol, monto y trazabilidad. Usar la cuenta de administrador convierte cualquier error del modelo en un incidente."),
        case("python", "w23-cs", "Lista de riesgos priorizada",
             "En la reunión de cierre el gerente pregunta \"¿qué puede salir mal?\". Tienes la lista de riesgos con probabilidad e impacto (1 a 5).",
             "Calcula severidad = probabilidad × impacto e imprime los 3 riesgos más severos como 'N. riesgo (severidad) → mitigación', ordenados de mayor a menor severidad (empate: orden original).",
             """
             riesgos = [
                 ('El sistema heredado cambia su API sin aviso', 3, 4, 'Contrato de la API en tests de integración diarios'),
                 ('El agente responde con datos desactualizados', 4, 3, 'Mostrar fecha de actualización en cada respuesta'),
                 ('Fuga de la API key del LLM', 2, 5, 'Secretos en el gestor del cliente y rotación trimestral'),
                 ('Costo mensual mayor al presupuesto', 3, 3, 'Alerta de costo diario y caché de consultas repetidas'),
                 ('Un usuario ajusta stock sin autorización', 2, 4, 'Permisos por rol y límite por operación'),
             ]
             """,
             """
             riesgos = [
                 ('El sistema heredado cambia su API sin aviso', 3, 4, 'Contrato de la API en tests de integración diarios'),
                 ('El agente responde con datos desactualizados', 4, 3, 'Mostrar fecha de actualización en cada respuesta'),
                 ('Fuga de la API key del LLM', 2, 5, 'Secretos en el gestor del cliente y rotación trimestral'),
                 ('Costo mensual mayor al presupuesto', 3, 3, 'Alerta de costo diario y caché de consultas repetidas'),
                 ('Un usuario ajusta stock sin autorización', 2, 4, 'Permisos por rol y límite por operación'),
             ]
             top = sorted(riesgos, key=lambda r: r[1] * r[2], reverse=True)[:3]
             for n, (riesgo, p, i, mitigacion) in enumerate(top, 1):
                 print(f'{n}. {riesgo} ({p * i}) → {mitigacion}')
             """,
             ["sorted es estable: con reverse=True los empates conservan el orden original.", "key=lambda r: r[1] * r[2] y toma los 3 primeros.", "for n, (riesgo, p, i, mitigacion) in enumerate(top, 1): print(f'{n}. {riesgo} ({p * i}) → {mitigacion}')"]),
    ],
}

# ───────────────────────── Semana 24 · Entrega ─────────────────────────
LESSONS[24] = {
    "theory": [
        "A una audiencia no técnica se le cuenta en orden de negocio: problema → impacto → solución → resultado medido → siguiente paso. La arquitectura va al final o en el anexo.",
        "Una cifra con su comparación vale más que diez adjetivos: \"de 48 h a 3 h\" en vez de \"mucho más rápido\".",
        "Demo de 5 minutos: un solo flujo real de punta a punta, ensayado, con datos creíbles y un plan B grabado.",
        "README como caso de estudio: problema, solución, métricas, decisiones (y por qué), limitaciones conocidas y cómo correrlo.",
        "Nombrar las limitaciones genera confianza: \"falla en preguntas con fechas relativas; mitigación: …\" es lo que un cliente espera de un FDE.",
    ],
    "items": [
        quiz("w24-q1", "¿Con qué frase abres la demo para el gerente de operaciones del cliente?",
             ["\"Hoy responder si hay stock en otra tienda toma 2 días; con el agente, 3 horas. Les muestro una consulta real.\"",
              "\"Construimos un agente con RAG sobre pgvector, MCP y Next.js con streaming.\"",
              "\"Antes de empezar, les explico cómo funcionan los modelos de lenguaje.\"",
              "\"Esto todavía tiene algunos errores, pero la idea es la siguiente.\""], 0,
             "Empieza por su problema y por el resultado medido; la tecnología interesa después, si preguntan. Las limitaciones se presentan con su mitigación, no como disculpa inicial."),
        quiz("w24-q2", "¿Qué estructura de README convierte el repositorio en un caso de estudio para el portafolio?",
             ["Problema → solución → métricas (antes/después) → decisiones y alternativas descartadas → limitaciones → cómo correrlo en 15 minutos",
              "Lista de tecnologías usadas → capturas de pantalla",
              "Solo las instrucciones de instalación",
              "La transcripción completa de las conversaciones con el asistente de IA"], 0,
             "Quien revisa un portafolio de FDE busca criterio: qué problema resolviste, cómo lo mediste y por qué decidiste lo que decidiste."),
        py("w24-e1", "Genera las líneas de impacto para la diapositiva de resultados: para cada métrica imprime '<nombre>: <antes> → <después> <unidad> (<mejora>)', donde mejora es el cambio porcentual sin decimales con signo (por ejemplo −94%). Usa el signo menos '−' (U+2212) para reducciones.",
           """
           metricas = [
               ('Tiempo de respuesta', 48, 3, 'h'),
               ('Consultas resueltas sin escalar', 35, 78, '%'),
               ('Costo por consulta', 4.20, 0.03, 'USD'),
           ]
           """,
           """
           metricas = [
               ('Tiempo de respuesta', 48, 3, 'h'),
               ('Consultas resueltas sin escalar', 35, 78, '%'),
               ('Costo por consulta', 4.20, 0.03, 'USD'),
           ]
           for nombre, antes, despues, unidad in metricas:
               cambio = (despues - antes) / antes * 100
               signo = '+' if cambio >= 0 else '−'
               print(f'{nombre}: {antes} → {despues} {unidad} ({signo}{abs(cambio):.0f}%)')
           """,
           ["Cambio porcentual = (después − antes) / antes × 100.", "Elige el signo aparte ('+' o '−') y formatea el valor absoluto con :.0f.", "print(f'{nombre}: {antes} → {despues} {unidad} ({signo}{abs(cambio):.0f}%)')"]),
    ],
}
