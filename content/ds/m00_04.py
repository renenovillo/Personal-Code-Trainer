"""Cimientos · módulos 0 a 4: medir, resumir, azar, muestra y herramientas."""
from base import ex, quiz, lesson, ticket

MODULES = {}

# ═════════════════════════ 0 · Medir ═════════════════════════
MODULES[0] = {
    "title": "Medir: de la realidad a una tabla",
    "question": "¿Qué es un dato y qué pierdes al anotarlo?",
    "learn": ["Unidad de análisis", "Ruido y sesgo", "Proporción", "Puntos porcentuales y veces"],
    "summary": [
        "Un dato es una medición: un instrumento convierte algo real en un valor, y todo instrumento tiene error.",
        "El ruido se cancela al promediar muchas mediciones; el sesgo no se cancela nunca.",
        "Una proporción es el promedio de una columna de unos y ceros. Antes de creerla, pregunta por el denominador.",
        "Pasar de 2 % a 3 % es subir 1 punto porcentual y también crecer 50 %. Las dos frases son ciertas y suenan muy distinto.",
    ],
    "lessons": [
        lesson("Un dato es una medición", 20, [
            ("De la cosa al número", """
             Empecemos por lo más básico. En el mundo hay cosas: personas, conversaciones, enojos. En tu tabla no hay nada de eso: hay **valores que alguien anotó** usando un instrumento. Una balanza, una encuesta, un moderador que lee un post y un clasificador automático son instrumentos.

             Por eso la columna `es_danino = 1` no significa "este post es dañino". Significa "**este instrumento dijo** que es dañino". Toda la ruta sale de tomarse en serio esa diferencia."""),
            ("Los dos errores de todo instrumento", """
             **Ruido**: mides lo mismo varias veces y sale distinto, a veces por encima y a veces por debajo. Si promedias muchas mediciones, los errores se cancelan.

             **Sesgo**: el instrumento se equivoca siempre hacia el mismo lado. Una balanza que suma 20 gramos seguirá sumando 20 gramos aunque peses mil veces. **Más datos no arreglan un sesgo**; solo te dan más seguridad en el número equivocado."""),
            ("La unidad de análisis", """
             Una fila de tu tabla es **una** cosa. ¿Cuál? Puede ser un post, una vista de un post, una persona o un grupo. Es la **unidad de análisis**, y cambiarla cambia la respuesta aunque los hechos sean los mismos.

             La misma red puede tener 1 % de *posts* dañinos, 6 % de *vistas* dañinas (si esos posts se ven más) y 40 % de *personas* que vieron al menos uno. Ninguna cifra miente. Responden preguntas distintas."""),
        ], [
            ex("m00-e1", "Dos balanzas pesan cinco veces el mismo paquete de 1000 g. Calcula para cada una el error promedio (el sesgo: media de las lecturas menos el valor real) y el rango (máximo menos mínimo, una medida simple del ruido).",
               """
               real = 1000
               balanzas = {
                   'A': [990, 1012, 1003, 988, 1007],
                   'B': [1020, 1021, 1019, 1020, 1020],
               }
               for nombre, lecturas in balanzas.items():
                   sesgo = ⟦sum(lecturas) / len(lecturas) - real⟧
                   rango = ⟦max(lecturas) - min(lecturas)⟧
                   print(f'Balanza {nombre}: sesgo {sesgo:+.1f} g, rango {rango} g')
               """,
               "El sesgo compara el promedio de las lecturas con el valor real.",
               "Promedio = sum(lecturas) / len(lecturas). Al resultado réstale real.",
               "sesgo = sum(lecturas) / len(lecturas) - real   y   rango = max(lecturas) - min(lecturas)"),
            quiz("m00-q1", "La balanza B del ejercicio casi no varía, pero se equivoca siempre en unos 20 g. Si la usas 10.000 veces y promedias, ¿qué obtienes?",
                 ["Un número muy estable y equivocado en unos 20 g",
                  "El peso correcto, porque con muchos datos el error desaparece",
                  "Un número cada vez más alejado del real",
                  "El mismo resultado que con la balanza A"],
                 "Promediar cancela el ruido, no el sesgo. Con 10.000 pesadas tendrías muchísima confianza en 1020 g. La balanza A parece peor porque tiembla, pero su promedio sí se acerca a 1000."),
            quiz("m00-q2", "Un modelo aprendió a detectar 'insultos' con ejemplos etiquetados por personas que consideraban insulto cualquier palabra en jerga costeña. ¿Qué clase de error tendrá con usuarios de Guayaquil?",
                 ["Sesgo: se equivocará de forma sistemática contra ese grupo, y más datos etiquetados igual no lo corrigen",
                  "Ruido: a veces acertará y a veces no, sin patrón",
                  "Ninguno, porque el modelo es matemático",
                  "Sesgo, pero se elimina entrenando con diez veces más ejemplos de los mismos etiquetadores"],
                 "El instrumento hereda la definición de quien etiquetó. Como el error va siempre hacia el mismo lado, es sesgo. Multiplicar los datos con la misma regla repite el mismo error."),
        ]),
        lesson("Contar y dividir: la proporción", 25, [
            ("Una proporción es un promedio", """
             Marca cada fila con 1 si cumple algo y con 0 si no. Suma la columna y tendrás **cuántas** cumplen. Divide para el total y tendrás **qué parte** cumple. Es decir: la proporción es el promedio de una columna de unos y ceros.

             Parece un detalle, pero ahorra media estadística: todo lo que aprendas sobre promedios (cómo varían, cuánto confiar en ellos) vale también para las proporciones."""),
            ("El denominador manda", """
             Una tasa tiene dos partes y casi siempre te muestran una sola. "Detectamos 5.000 posts dañinos" es solo un numerador. ¿De cuántos? ¿De los publicados, de los revisados, de los denunciados?

             Cuando leas un porcentaje, completa esta frase en voz alta: "**de cada 100** ___, **tantos** ___". Si no puedes llenar el primer espacio, no entiendes el dato todavía."""),
        ], [
            ex("m00-e2", "Calcula la proporción de posts dañinos y la proporción de VISTAS que fueron de posts dañinos. Son los mismos hechos con dos unidades de análisis.",
               """
               posts = [
                   {'id': 1, 'danino': 0, 'vistas': 40},
                   {'id': 2, 'danino': 1, 'vistas': 900},
                   {'id': 3, 'danino': 0, 'vistas': 60},
                   {'id': 4, 'danino': 0, 'vistas': 300},
                   {'id': 5, 'danino': 0, 'vistas': 200},
               ]
               por_posts = ⟦sum(p['danino'] for p in posts) / len(posts)⟧
               vistas_daninas = ⟦sum(p['vistas'] for p in posts if p['danino'])⟧
               por_vistas = ⟦vistas_daninas / sum(p['vistas'] for p in posts)⟧
               print(f'de cada 100 posts, {por_posts:.0%} son dañinos')
               print(f'de cada 100 vistas, {por_vistas:.0%} son de posts dañinos')
               """,
               "La columna danino ya es de unos y ceros: su promedio es la proporción.",
               "Para las vistas, el numerador suma vistas de los posts dañinos y el denominador suma TODAS las vistas.",
               "por_posts = sum(p['danino'] for p in posts) / len(posts); vistas_daninas = sum(p['vistas'] for p in posts if p['danino'])"),
            ex("m00-e3", "Un reporte dice que el equipo revisó 400 posts, y solo revisa los que alguien denunció. Calcula las dos tasas posibles y completa la frase con el denominador correcto de cada una.",
               """
               publicados = 50_000
               denunciados_revisados = 400
               daninos_confirmados = 120

               entre_revisados = ⟦daninos_confirmados / denunciados_revisados⟧
               minimo_en_la_red = ⟦daninos_confirmados / publicados⟧
               print(f'De cada 100 posts denunciados y revisados, {entre_revisados:.0%} eran dañinos.')
               print(f'De todos los publicados, sabemos que al menos {minimo_en_la_red:.2%} es dañino.')
               """,
               "El numerador es el mismo en los dos casos. Cambia para quién divides.",
               "La primera frase habla de los revisados (400) y la segunda de los publicados (50.000).",
               "entre_revisados = daninos_confirmados / denunciados_revisados; minimo_en_la_red = daninos_confirmados / publicados"),
            quiz("m00-q3", "Con los datos del ejercicio anterior, alguien titula: 'El 30 % de la red es contenido dañino'. ¿Cuál es el error?",
                 ["Usó la tasa entre los denunciados como si fuera la de toda la red; los denunciados no representan a los demás",
                  "Dividió mal: 120 entre 400 no es 30 %",
                  "Debió usar la mediana en lugar de la proporción",
                  "No hay error: 400 posts son una muestra grande"],
                 "La cuenta es correcta, pero la población no. A los revisados los eligieron las denuncias, no el azar. El tamaño no arregla una selección sesgada."),
        ], example={"lang": "python", "code": """
            marcas = [1, 0, 0, 1, 0]        # 1 = cumple, 0 = no cumple
            cuantos = sum(marcas)            # 2
            parte = cuantos / len(marcas)    # 0.4
            print(f'{parte:.0%}')            # 40%
            """, "notes": [["sum", "Sumar unos es contar."], ["/ len", "Dividir para el total convierte el conteo en promedio, o sea en proporción."], [":.0%", "Multiplica por 100 y agrega el signo; el número guardado sigue siendo 0.4."]]}),
        lesson("Comparar: puntos, porcentajes y veces", 20, [
            ("Tres maneras de decir lo mismo", """
             La tasa de clickbait pasó de 2 % a 3 %. **Diferencia absoluta**: subió 1 **punto porcentual**. **Cambio relativo**: subió 50 % (1 sobre 2). **Razón**: es 1,5 **veces** la de antes.

             Las tres son verdaderas. Quien quiere alarmar usa la relativa; quien quiere calmar, la absoluta. Tú da siempre las dos cosas: de cuánto a cuánto, y luego el cambio."""),
            ("Prueba de cordura: despeja lo que falta", """
             Parte, total y porcentaje están atados: si conoces dos, tienes el tercero. **total = parte / porcentaje**. Es la verificación más barata que existe y atrapa errores en documentos muy serios.

             La usarás ahora mismo con una cifra real de un documento interno de Facebook."""),
        ], [
            ex("m00-e4", "Escribe comparar(antes, despues): devuelve la diferencia en puntos porcentuales, el cambio relativo y la razón ('cuántas veces').",
               """
               def comparar(antes, despues):
                   puntos = ⟦(despues - antes) * 100⟧
                   relativo = ⟦(despues - antes) / antes⟧
                   veces = ⟦despues / antes⟧
                   return puntos, relativo, veces

               for a, d in [(0.02, 0.03), (0.40, 0.41), (0.001, 0.002)]:
                   pp, rel, v = comparar(a, d)
                   print(f'{a:.1%} -> {d:.1%}: {pp:+.1f} puntos, {rel:+.1%} relativo, {v:.2f} veces')
               """,
               "Los puntos porcentuales son una resta; el cambio relativo es esa resta dividida para el valor inicial.",
               "Como las tasas vienen entre 0 y 1, multiplica la resta por 100 para expresarla en puntos.",
               "puntos = (despues - antes) * 100; relativo = (despues - antes) / antes; veces = despues / antes"),
            ex("m00-e5", "Un documento interno afirma que 3 millones de usuarios de EE. UU. al día eran el 0,5 % de quienes recibían recomendaciones de grupos. Despeja el total que eso implica y compáralo con la población del país (unos 331 millones en 2020).",
               """
               parte = 3_000_000
               porcentaje = 0.005
               poblacion_eeuu = 331_000_000

               total_implicado = ⟦parte / porcentaje⟧
               print(f'total implicado: {total_implicado / 1e6:.0f} millones')
               print('¿cabe en EE. UU.?', ⟦total_implicado <= poblacion_eeuu⟧)
               """,
               "Si parte = porcentaje × total, ¿cómo despejas el total?",
               "total = parte / porcentaje. Luego compara con la población usando <=.",
               "total_implicado = parte / porcentaje   y   total_implicado <= poblacion_eeuu"),
        ], real=("Una cifra que no cabe en el país",
                 "El documento D3 dice que esos 3 millones eran el 0,5 %. Eso implica 600 millones de personas, casi el doble de la población de EE. UU. Lo más probable es que el denominador fuera mundial. No invalida el documento, pero muestra por qué se verifica hasta lo que viene de adentro.", ["D3"])),
    ],
    "scenario": ticket("m00-s1", "El reporte que no cuadra", "Lucía Andrade", "chat interno",
        "Tengo dos reportes de la misma semana y dan tasas distintas de spam. Creo que en uno hay filas repetidas y posts que nadie llegó a etiquetar. Necesito una sola cifra que pueda defender.",
        ["Cada post cuenta una sola vez", "Los posts sin etiqueta no entran en la tasa, pero se informa cuántos son", "La frase final dice cuál es el denominador"],
        "Quita los ids repetidos (quédate con la primera aparición), separa los posts sin etiqueta (None) y calcula la tasa de spam entre los etiquetados.",
        """
        filas = [(1, 1), (2, 0), (2, 0), (3, None), (4, 0), (5, 1), (5, 1), (6, 0), (7, None), (8, 0)]  # (id, spam)

        unicos = {}
        for id_, spam in filas:
            ⟦if id_ not in unicos:
                unicos[id_] = spam⟧

        etiquetados = ⟦[s for s in unicos.values() if s is not None]⟧
        sin_etiqueta = len(unicos) - len(etiquetados)
        tasa = ⟦sum(etiquetados) / len(etiquetados)⟧

        print(f'filas recibidas: {len(filas)}, posts únicos: {len(unicos)}')
        print(f'sin etiqueta: {sin_etiqueta}')
        print(f'De cada 100 posts etiquetados, {tasa:.0%} son spam (n = {len(etiquetados)}).')
        """,
        "Un diccionario con el id como clave te garantiza un post por entrada.",
        "Ojo: 0 es una etiqueta válida. Compara con `is not None`, no con `if s`.",
        "if id_ not in unicos: unicos[id_] = spam; etiquetados = [s for s in unicos.values() if s is not None]"),
    "exit": {
        "prompt": "Busca en las noticias un porcentaje de hoy. Escribe: qué instrumento lo midió, cuál es la unidad de análisis y cuál es el denominador.",
        "model": "Una buena respuesta nombra las tres cosas y señala la que falta. Ejemplo: 'El 62 % apoya la medida'. Instrumento: encuesta telefónica. Unidad: persona adulta que contestó. Denominador: 800 entrevistados con teléfono fijo, no 'los ecuatorianos'. Si la noticia no dice el denominador, eso es justamente lo que hay que anotar.",
    },
}

# ═════════════════════════ 1 · Resumir ═════════════════════════
MODULES[1] = {
    "title": "Resumir: centro, dispersión y forma",
    "question": "¿Cómo se resumen mil números en tres sin mentir?",
    "learn": ["Media y mediana", "Desviación estándar", "Percentiles", "Cola larga y pesos"],
    "summary": [
        "La media es el punto de equilibrio: un solo valor extremo la mueve. La mediana es la persona del medio: casi no se entera.",
        "La desviación estándar dice cuánto se aleja un valor típico de la media.",
        "En redes sociales casi todo tiene cola larga: pocos posts concentran casi todas las vistas y el promedio no describe a nadie.",
        "Ponderar es decidir cuánto cuenta cada fila. Contar vistas en vez de posts es ponderar.",
    ],
    "lessons": [
        lesson("El centro: media y mediana", 25, [
            ("¿Qué número representa a todos?", """
             Tienes una lista y quieres reemplazarla por **un solo número** que se equivoque lo menos posible. ¿Cuál? Depende de cómo midas la equivocación.

             Si castigas los errores **al cuadrado**, el mejor número es la **media**. Si los castigas por su **tamaño simple**, el mejor es la **mediana**, el valor del medio cuando ordenas la lista. No son dos fórmulas arbitrarias: son la respuesta a dos preguntas distintas."""),
            ("Por qué el cuadrado importa", """
             Al elevar al cuadrado, un error de 10 pesa 100 y uno de 1 pesa 1. Por eso la media corre detrás de los valores extremos: quiere evitar los errores gigantes. La mediana solo pregunta quién quedó en la mitad.

             Regla práctica: si media y mediana son parecidas, los datos son más o menos simétricos. Si la media es mucho mayor, hay unos pocos valores enormes arrastrándola."""),
        ], [
            ex("m01-e1", "Escribe media y mediana sin importar nada. En la mediana, si la cantidad de datos es par, promedia los dos del medio.",
               """
               def media(xs):
                   return ⟦sum(xs) / len(xs)⟧

               def mediana(xs):
                   orden = sorted(xs)
                   n = len(orden)
                   m = n // 2
                   ⟦if n % 2 == 1:
                       return orden[m]
                   return (orden[m - 1] + orden[m]) / 2⟧

               vistas = [12, 15, 9, 14, 11, 4_000]
               print(f'media: {media(vistas):.1f}')
               print(f'mediana: {mediana(vistas)}')
               print(f'sin el viral: media {media(vistas[:-1]):.1f}, mediana {mediana(vistas[:-1])}')
               """,
               "Primero ordena. Con n impar, el del medio está en la posición n // 2.",
               "Con n par hay dos del medio: las posiciones m - 1 y m.",
               "if n % 2 == 1: return orden[m]   y luego   return (orden[m - 1] + orden[m]) / 2"),
            ex("m01-e2", "Comprueba el principio con fuerza bruta: entre todos los candidatos de 0 a 20, encuentra el que minimiza la suma de errores al cuadrado y el que minimiza la suma de errores absolutos.",
               """
               datos = [1, 2, 3, 4, 20]
               candidatos = range(0, 21)

               def error_cuadrado(c):
                   return ⟦sum((x - c) ** 2 for x in datos)⟧

               def error_absoluto(c):
                   return ⟦sum(abs(x - c) for x in datos)⟧

               print('minimiza el cuadrado:', min(candidatos, key=error_cuadrado))
               print('minimiza el absoluto:', min(candidatos, key=error_absoluto))
               print('media:', sum(datos) / len(datos), ' mediana:', sorted(datos)[2])
               """,
               "Para cada candidato c, recorre los datos y suma qué tan lejos queda cada uno.",
               "Un error se eleva con ** 2; el otro usa abs().",
               "sum((x - c) ** 2 for x in datos)   y   sum(abs(x - c) for x in datos)"),
            quiz("m01-q1", "Un grupo de vecinos tiene 9 personas que publican 1 post al mes y 1 que publica 91. '¡Cada miembro publica 10 posts al mes en promedio!' ¿Qué dirías?",
                 ["La media es 10 y es correcta, pero no describe a nadie: la mediana es 1",
                  "La cuenta está mal: la media es 1",
                  "La mediana también es 10",
                  "Hay que borrar al que publica 91 porque es un error"],
                 "La media es (9 + 91) / 10 = 10. Nadie publica 10. Y un valor extremo no es un error por ser extremo: el hiperactivo es real, y en el módulo 10 será el protagonista."),
        ]),
        lesson("La dispersión: varianza y desviación estándar", 25, [
            ("Medir cuánto se riegan los datos", """
             Dos grupos pueden tener la misma media y ser muy distintos: uno donde todos publican 10 y otro donde la mitad publica 0 y la mitad 20. Falta medir **cuánto se alejan** de la media.

             Primer intento: promediar las diferencias con la media. **Siempre da cero**, porque las positivas y las negativas se cancelan; eso significa ser el punto de equilibrio. Solución: elevarlas al cuadrado antes de promediar. Eso es la **varianza**."""),
            ("Volver a las unidades originales", """
             La varianza queda en unidades raras: "posts al cuadrado". Sácale la raíz y vuelves a posts. Esa es la **desviación estándar**, y se lee así: "lo típico es alejarse más o menos esto de la media".

             Verás dos versiones: dividir para `n` o para `n - 1`. La segunda corrige que mediste la distancia a la media **de tu muestra**, que siempre queda un poco más cerca de tus datos que la verdadera. Con más de 30 datos casi no hay diferencia. NumPy usa `n` por defecto; pandas usa `n - 1`."""),
            ("Una regla para comparar: el puntaje z", """
             ¿Es raro que un grupo tenga 40 % de posts dañinos? Depende de cuánto varían los demás. **z = (valor - media) / desviación** dice a cuántas desviaciones estás del centro.

             Un z de 0,5 es común. Uno de 4 merece que alguien mire. Lo usarás para comparar cosas en escalas distintas y, en el módulo 11, para juzgar experimentos."""),
        ], [
            ex("m01-e3", "Construye la desviación estándar paso a paso: desviaciones, su suma (verifica que da 0), varianza (divide para n) y raíz.",
               """
               datos = [2, 4, 4, 4, 5, 5, 7, 9]
               m = sum(datos) / len(datos)

               desviaciones = ⟦[x - m for x in datos]⟧
               varianza = ⟦sum(d ** 2 for d in desviaciones) / len(datos)⟧
               desv = ⟦varianza ** 0.5⟧

               print('media:', m)
               print('suma de desviaciones:', sum(desviaciones))
               print('varianza:', varianza)
               print('desviación estándar:', desv)
               """,
               "Una desviación es el valor menos la media.",
               "La varianza es el promedio de los cuadrados; la raíz cuadrada se puede escribir como ** 0.5.",
               "desviaciones = [x - m for x in datos]; varianza = sum(d ** 2 for d in desviaciones) / len(datos); desv = varianza ** 0.5"),
            ex("m01-e4", "Calcula el puntaje z de cada grupo e imprime solo los que están a 2 o más desviaciones de la media, hacia cualquier lado.",
               """
               from statistics import mean, pstdev

               tasas = {'ventas': 0.10, 'barrio': 0.12, 'futbol': 0.11, 'recetas': 0.09,
                        'politica': 0.31, 'mascotas': 0.10, 'empleo': 0.13, 'fotos': 0.08}
               m, s = mean(tasas.values()), pstdev(tasas.values())
               for grupo, t in tasas.items():
                   z = ⟦(t - m) / s⟧
                   if ⟦abs(z) >= 2⟧:
                       print(f'{grupo}: tasa {t:.0%}, z = {z:.1f}')
               """,
               "z mide la distancia al centro en unidades de desviación estándar.",
               "Para mirar hacia ambos lados usa abs(z).",
               "z = (t - m) / s   y   if abs(z) >= 2:"),
        ]),
        lesson("La forma: histogramas, percentiles y cola larga", 30, [
            ("Mirar antes de resumir", """
             Un **histograma** parte el rango en cajones y cuenta cuántos datos caen en cada uno. Es la primera cosa que se hace con una columna nueva, porque media y desviación pueden ser idénticas en datos con formas opuestas."""),
            ("Percentiles", """
             El **percentil 90** es el valor que deja al 90 % de los datos por debajo. La mediana es el percentil 50. No dependen de lo enormes que sean los extremos, por eso describen bien datos desparejos: "la mitad de los posts tiene menos de 20 vistas y solo el 1 % pasa de 700"."""),
            ("La cola larga", """
             En la altura de las personas no hay gigantes de 20 metros. En las vistas de un post, sí: uno puede tener 100.000 veces más que otro. Eso es una **cola larga**. Aparece cuando las cosas crecen **multiplicando** (un compartido trae más compartidos) en lugar de sumando.

             Consecuencia: el 1 % de los posts puede decidir casi todo lo que la gente ve. Por eso en integridad se cuentan vistas además de posts."""),
            ("Ponderar", """
             Un promedio normal le da el mismo voto a cada fila. Un **promedio ponderado** le da más voto a unas que a otras: `sum(peso * valor) / sum(peso)`. Si el peso son las vistas, el resultado describe lo que **ve la gente** y no lo que **se publica**."""),
        ], [
            ex("m01-e5", "Dibuja un histograma de texto: cuenta cuántos valores caen en cada cajón de ancho 10 (0-9, 10-19...) e imprime un bloque por cada valor.",
               """
               vistas = [3, 7, 12, 5, 8, 15, 22, 4, 9, 11, 6, 38, 2, 17, 8, 5, 26, 1, 9, 13]
               cajones = {}
               for v in vistas:
                   inicio = ⟦v // 10 * 10⟧
                   cajones[inicio] = ⟦cajones.get(inicio, 0) + 1⟧
               for inicio in sorted(cajones):
                   print(f'{inicio:>2}-{inicio + 9:<2} {"█" * cajones[inicio]} {cajones[inicio]}')
               """,
               "Todos los números de 10 a 19 deben ir al cajón 10. La división entera ayuda.",
               "17 // 10 es 1; multiplicado por 10 da 10.",
               "inicio = v // 10 * 10   y   cajones[inicio] = cajones.get(inicio, 0) + 1"),
            ex("m01-e6", "Genera 10.000 posts con vistas de cola larga y calcula: media, mediana, percentil 99 y qué parte de TODAS las vistas se lleva el 1 % de posts más vistos.",
               """
               import random
               random.seed(4)
               vistas = sorted(random.lognormvariate(3, 1.5) for _ in range(10_000))
               n = len(vistas)

               media = sum(vistas) / n
               mediana = vistas[n // 2]
               p99 = ⟦vistas[int(n * 0.99)]⟧
               parte_top = ⟦sum(vistas[int(n * 0.99):]) / sum(vistas)⟧

               print(f'media {media:.0f}, mediana {mediana:.0f}, percentil 99: {p99:.0f}')
               print(f'el 1 % más visto se lleva el {parte_top:.0%} de las vistas')
               """,
               "La lista ya está ordenada: el percentil 99 está en la posición que deja al 99 % antes.",
               "El 1 % más visto es la rebanada final: desde int(n * 0.99) hasta el fin.",
               "p99 = vistas[int(n * 0.99)]; parte_top = sum(vistas[int(n * 0.99):]) / sum(vistas)"),
            ex("m01-e7", "Escribe el promedio ponderado y úsalo para comparar la tasa de daño por posts (peso 1) y por vistas.",
               """
               def media_ponderada(valores, pesos):
                   return ⟦sum(v * p for v, p in zip(valores, pesos)) / sum(pesos)⟧

               danino = [0, 0, 1, 0, 0, 0, 0, 0, 1, 0]
               vistas = [10, 20, 500, 15, 30, 5, 40, 25, 300, 55]
               print(f'por posts:  {media_ponderada(danino, [1] * 10):.0%}')
               print(f'por vistas: {media_ponderada(danino, vistas):.0%}')
               """,
               "Cada valor se multiplica por su peso antes de sumar.",
               "Recorre las dos listas a la vez con zip y divide para la suma de los pesos, no para la cantidad.",
               "sum(v * p for v, p in zip(valores, pesos)) / sum(pesos)"),
            quiz("m01-q2", "La mediana de vistas de un post es 20 y la media es 62. ¿Qué te dice eso antes de ver un solo gráfico?",
                 ["Hay una cola larga a la derecha: unos pocos posts muy vistos suben la media",
                  "Hay un error de cálculo, porque deben ser iguales",
                  "La mayoría de posts tiene unas 62 vistas",
                  "Los datos son simétricos"],
                 "Cuando la media supera por mucho a la mediana, valores enormes la arrastran. La mayoría de posts está cerca o por debajo de 20."),
        ]),
    ],
    "scenario": ticket("m01-s1", "¿Cuánto crece un grupo típico?", "Marco Peralta", "correo",
        "Para la presentación quiero decir que 'el grupo promedio de Plaza ganó 118 miembros este mes'. ¿Me confirmas el número? La reunión es en una hora.",
        ["Reporta media y mediana", "Dice qué parte del crecimiento total se llevó el grupo más grande", "Cuenta cuántos grupos superaron realmente la media"],
        "Calcula las cuatro cifras para que Marco no diga algo que un directivo pueda desmentir.",
        """
        from statistics import mean, median
        nuevos = [4, 7, 2, 11, 5, 3, 9, 6, 1_120, 13]   # miembros nuevos por grupo

        media = mean(nuevos)
        mediana = median(nuevos)
        parte_mayor = ⟦max(nuevos) / sum(nuevos)⟧
        sobre_media = ⟦sum(1 for x in nuevos if x > media)⟧

        print(f'media: {media:.0f} | mediana: {mediana}')
        print(f'el grupo más grande explica el {parte_mayor:.0%} del crecimiento')
        print(f'grupos por encima de la media: {sobre_media} de {len(nuevos)}')
        """,
        "¿Qué parte del total aporta el máximo?",
        "Para contar cuántos superan la media, suma 1 por cada x que cumpla x > media.",
        "parte_mayor = max(nuevos) / sum(nuevos); sobre_media = sum(1 for x in nuevos if x > media)"),
    "exit": {
        "prompt": "Explica con tus palabras, y con un ejemplo de tu trabajo, cuándo la media engaña y qué darías en su lugar.",
        "model": "La media engaña cuando hay cola larga: pocos valores enormes la arrastran y deja de describir a un caso típico. En ventas por cliente, dos distribuidores grandes pueden duplicar el 'ticket promedio'. Daría mediana y percentil 90, más qué parte del total aportan los más grandes. La media sigue siendo la correcta si lo que importa es el total (media × cantidad).",
    },
}

# ═════════════════════════ 2 · Azar ═════════════════════════
MODULES[2] = {
    "title": "Azar y probabilidad",
    "question": "¿Qué significa '30 % de probabilidad' y cómo cambia con una pista nueva?",
    "learn": ["Frecuencia a largo plazo", "Simular", "Probabilidad condicional", "Bayes y tasa base"],
    "summary": [
        "Una probabilidad es la proporción a la que tiende algo cuando lo repites muchísimas veces. Si puedes simularlo, puedes calcularlo.",
        "P(A dado B) es mirar solo las filas donde pasó B. No es lo mismo que P(B dado A).",
        "Si dos señales son independientes, sus probabilidades se multiplican. Si no lo son, multiplicarlas exagera la evidencia.",
        "Bayes en una frase: lo que concluyes de una alarma depende de qué tan común era el problema antes de que sonara.",
    ],
    "lessons": [
        lesson("Probabilidad es frecuencia a largo plazo", 25, [
            ("Nadie sabe el próximo lanzamiento", """
             Que una moneda tenga 50 % de cara no te dice nada del próximo lanzamiento. Te dice algo del **conjunto**: si lanzas miles, cerca de la mitad serán caras. El azar es impredecible de a uno y muy ordenado de a muchos. Toda la estadística vive de esa segunda parte."""),
            ("Simular: el laboratorio más barato", """
             Un computador puede lanzar un millón de monedas en un segundo. `random.random()` devuelve un número al azar entre 0 y 1; la pregunta `random.random() < 0.3` es verdadera el 30 % de las veces. Con eso puedes responder casi cualquier pregunta de probabilidad **sin saber la fórmula**.

             La **semilla** (`random.seed(1)`) hace que la secuencia sea siempre la misma. Sirve para que otra persona repita tu resultado exacto, y es lo que permite validar los ejercicios de esta ruta."""),
            ("Dos reglas que bastan", """
             **Complemento**: la probabilidad de que algo *no* pase es 1 menos la de que pase. **Producto**: si dos cosas no se influyen, la probabilidad de que pasen *las dos* es el producto.

             Juntas resuelven la pregunta más útil: "¿cuál es la probabilidad de que pase **al menos una vez** en n intentos?" Es 1 menos la probabilidad de que no pase nunca: `1 - (1 - p) ** n`."""),
        ], [
            ex("m02-e1", "Simula un evento con probabilidad 0,30 e imprime la frecuencia observada con 10, 100, 10.000 y 200.000 intentos. Mira cómo se estabiliza.",
               """
               import random
               random.seed(1)

               def frecuencia(p, n):
                   exitos = ⟦sum(random.random() < p for _ in range(n))⟧
                   return exitos / n

               for n in [10, 100, 10_000, 200_000]:
                   print(f'{n:>7} intentos: {frecuencia(0.30, n):.3f}')
               """,
               "random.random() < p es True con probabilidad p, y True cuenta como 1 al sumar.",
               "Repite n veces dentro de sum(...).",
               "exitos = sum(random.random() < p for _ in range(n))"),
            ex("m02-e2", "Cada post dañino tiene 2 % de probabilidad de aparecer en una sesión. Calcula la probabilidad de ver AL MENOS uno en 1, 30 y 100 sesiones, con la fórmula y con una simulación.",
               """
               import random
               random.seed(2)
               p = 0.02

               def al_menos_uno(p, n):
                   return ⟦1 - (1 - p) ** n⟧

               def simulado(p, n, veces=20_000):
                   vio = sum(any(random.random() < p for _ in range(n)) for _ in range(veces))
                   return vio / veces

               for n in [1, 30, 100]:
                   print(f'{n:>3} sesiones: fórmula {al_menos_uno(p, n):.1%}, simulación {simulado(p, n):.0%}')
               """,
               "Es más fácil calcular lo contrario: que no aparezca nunca.",
               "No verlo en una sesión: 1 - p. No verlo en n sesiones independientes: (1 - p) ** n.",
               "return 1 - (1 - p) ** n"),
            quiz("m02-q1", "Una moneda justa salió cara 6 veces seguidas. ¿Probabilidad de cara en el siguiente lanzamiento?",
                 ["50 %: la moneda no tiene memoria",
                  "Menos de 50 %, porque ya toca sello",
                  "Más de 50 %, porque está en racha",
                  "1/128"],
                 "Cada lanzamiento es independiente. 1/128 es la probabilidad de siete caras seguidas ANTES de empezar; cuando ya salieron seis, eso es historia."),
        ]),
        lesson("Condicional: mirar solo una parte de la tabla", 25, [
            ("La barra que se lee 'dado que'", """
             `P(dañino | marcado)` se lee "probabilidad de que sea dañino **dado que** fue marcado". En una tabla es un filtro: quédate solo con las filas marcadas y, entre ellas, cuenta las dañinas. En SQL sería un `WHERE marcado = 1` antes del promedio."""),
            ("El error más caro de la estadística", """
             `P(marcado | dañino)` y `P(dañino | marcado)` usan el mismo numerador con **distinto denominador**. Casi todos los perros tienen cuatro patas; casi ningún animal de cuatro patas es un perro.

             Quien vende un detector te dirá la primera: "detectamos el 90 % del daño". A la persona a la que le bajaron el post le importa la segunda."""),
            ("Independencia", """
             Dos cosas son **independientes** si saber una no cambia la otra: `P(A | B) = P(A)`. Solo en ese caso `P(A y B) = P(A) × P(B)`.

             Las señales de riesgo casi nunca lo son: un post incendiario suele traer también insultos. Volverás a esto en el módulo 7, porque decide cuánto vale "activa dos señales"."""),
        ], [
            ex("m02-e3", "Con la misma tabla de conteos calcula las dos condicionales: de lo dañino, qué parte se marcó; de lo marcado, qué parte era dañino.",
               """
               # conteos de 10.000 posts
               danino_marcado, danino_no = 90, 10
               sano_marcado, sano_no = 495, 9_405

               p_marcado_dado_danino = ⟦danino_marcado / (danino_marcado + danino_no)⟧
               p_danino_dado_marcado = ⟦danino_marcado / (danino_marcado + sano_marcado)⟧
               print(f'P(marcado | dañino) = {p_marcado_dado_danino:.0%}')
               print(f'P(dañino | marcado) = {p_danino_dado_marcado:.0%}')
               """,
               "El numerador es el mismo en las dos: dañino Y marcado.",
               "Lo que va después de la barra define el denominador: todos los dañinos, o todos los marcados.",
               "90 / (90 + 10)   y   90 / (90 + 495), con los nombres de las variables"),
            ex("m02-e4", "¿Son independientes las señales? Compara la frecuencia real de 'las dos a la vez' con la que habría si fueran independientes.",
               """
               posts = [(1, 1)] * 70 + [(1, 0)] * 30 + [(0, 1)] * 45 + [(0, 0)] * 855   # (incendiario, insulto)
               n = len(posts)
               p_inc = sum(a for a, b in posts) / n
               p_ins = sum(b for a, b in posts) / n

               ambas_real = ⟦sum(1 for a, b in posts if a and b) / n⟧
               ambas_si_indep = ⟦p_inc * p_ins⟧
               print(f'incendiario {p_inc:.1%}, insulto {p_ins:.1%}')
               print(f'las dos: real {ambas_real:.1%}, si fueran independientes {ambas_si_indep:.1%}')
               print(f'aparecen juntas {ambas_real / ambas_si_indep:.1f} veces más de lo esperado')
               """,
               "Para la real, cuenta las filas donde ambas valen 1.",
               "Bajo independencia las probabilidades se multiplican.",
               "ambas_real = sum(1 for a, b in posts if a and b) / n; ambas_si_indep = p_inc * p_ins"),
            quiz("m02-q2", "El 64 % de quienes entraron a grupos extremistas llegó por una recomendación. ¿Qué probabilidad es esa?",
                 ["P(llegó por recomendación | entró a un grupo extremista)",
                  "P(entra a un grupo extremista | recibe una recomendación)",
                  "P(entra a un grupo extremista)",
                  "La probabilidad de volverse extremista por el algoritmo"],
                 "El denominador son las entradas a grupos extremistas. No dice cuánta gente que recibe recomendaciones termina ahí, y mucho menos que la recomendación sea la causa. En el módulo 11 verás qué falta para afirmar eso."),
        ]),
        lesson("Bayes: actualizar con evidencia", 30, [
            ("Bayes sin fórmula: cuenta posts", """
             Imagina 10.000 posts y 1 % de daño: 100 dañinos y 9.900 sanos. Un detector encuentra el 90 % de los dañinos (90) y se equivoca en el 5 % de los sanos (495). Marcó 585 y solo 90 lo merecían: **15 %**.

             Eso es el teorema de Bayes completo. La fórmula solo reemplaza los conteos por proporciones."""),
            ("La tasa base", """
             El 1 % inicial es la **tasa base**: lo común que era el problema antes de mirar el detector. Con tasa base de 50 %, el mismo detector acierta casi el 95 % de lo que marca. Con 0,1 %, menos del 2 %. **El modelo no cambió; cambió el mundo donde lo usas.**

             Por eso la primera pregunta frente a "tenemos un modelo muy bueno" es siempre: ¿con qué tasa base?"""),
            ("Una segunda evidencia", """
             Después de una alarma, tu nueva creencia (15 %) sirve de tasa base para la siguiente pista. Dos señales **independientes** multiplican la fuerza de la evidencia. Si la segunda señal casi repite a la primera, no aporta casi nada, aunque la cuenta ingenua diga que sí."""),
        ], [
            ex("m02-e5", "Escribe Bayes para un detector: recibe la tasa base, el recall (qué parte de lo dañino detecta) y la tasa de falsos positivos (qué parte de lo sano marca por error).",
               """
               def prob_danino_si_marcado(tasa_base, recall, falsos_positivos):
                   aciertos = ⟦tasa_base * recall⟧
                   errores = ⟦(1 - tasa_base) * falsos_positivos⟧
                   return ⟦aciertos / (aciertos + errores)⟧

               for tb in [0.50, 0.10, 0.01, 0.001]:
                   print(f'tasa base {tb:6.1%} -> {prob_danino_si_marcado(tb, 0.90, 0.05):5.1%}')
               """,
               "Piensa en 100 % de los posts: una parte es dañina y marcada, otra es sana y marcada.",
               "Dañina y marcada: tasa_base * recall. Sana y marcada: (1 - tasa_base) * falsos_positivos.",
               "return aciertos / (aciertos + errores)"),
            ex("m02-e6", "Con tasa base de 1 %, el equipo solo puede financiar una mejora: subir el recall de 90 % a 99 %, o bajar los falsos positivos de 5 % a 1 %. ¿Cuál sube más la probabilidad de acertar al marcar?",
               """
               def bayes(tb, recall, fp):
                   return tb * recall / (tb * recall + (1 - tb) * fp)

               actual = bayes(0.01, 0.90, 0.05)
               mas_recall = ⟦bayes(0.01, 0.99, 0.05)⟧
               menos_fp = ⟦bayes(0.01, 0.90, 0.01)⟧
               print(f'actual: {actual:.1%}')
               print(f'más recall: {mas_recall:.1%}')
               print(f'menos falsos positivos: {menos_fp:.1%}')
               """,
               "Cambia un solo argumento por vez y deja los otros en su valor actual.",
               "bayes(tasa base, recall, falsos positivos): en el primer caso cambia el segundo argumento.",
               "mas_recall = bayes(0.01, 0.99, 0.05); menos_fp = bayes(0.01, 0.90, 0.01)"),
            ex("m02-e7", "Un post activa dos señales. Actualiza dos veces: el resultado de la primera es la tasa base de la segunda. Luego compáralo con el caso en que la segunda señal es una copia de la primera.",
               """
               def bayes(tb, recall, fp):
                   return tb * recall / (tb * recall + (1 - tb) * fp)

               base = 0.01
               una = bayes(base, 0.90, 0.05)
               dos_independientes = ⟦bayes(una, 0.90, 0.05)⟧
               # Si la segunda copia a la primera, se activa SIEMPRE que la primera se activó:
               dos_copiadas = ⟦bayes(una, 1.0, 1.0)⟧
               print(f'una señal: {una:.0%}')
               print(f'dos señales independientes: {dos_independientes:.0%}')
               print(f'dos señales copiadas: {dos_copiadas:.0%}')
               """,
               "La salida de la primera actualización entra como tasa base en la segunda.",
               "Una copia se activa el 100 % de las veces, tanto si el post es dañino como si es sano.",
               "dos_independientes = bayes(una, 0.90, 0.05); dos_copiadas = bayes(una, 1.0, 1.0)"),
        ], example={"lang": "python", "code": """
            posts = 10_000
            daninos = posts * 0.01            # 100
            sanos = posts - daninos           # 9.900
            bien_marcados = daninos * 0.90    # 90
            mal_marcados = sanos * 0.05       # 495
            print(bien_marcados / (bien_marcados + mal_marcados))   # 0.1538...
            """, "notes": [["0.01", "Tasa base: cuánto daño había antes de mirar el detector."], ["0.90", "Recall: de lo dañino, cuánto encuentra."], ["0.05", "Falsos positivos: de lo sano, cuánto marca por error. Parece poco, pero se aplica a 9.900 posts."]]}),
    ],
    "scenario": ticket("m02-s1", "El detector con 99 % de exactitud", "Sofía Calle", "reunión con proveedor",
        "Nos ofrecen un detector de amenazas que 'acierta el 99 %'. Publicamos 200.000 posts al día y, según nuestra muestra, 2 de cada 1.000 contienen amenazas. ¿Lo compramos? Mi equipo puede revisar 1.000 casos al día.",
        ["Cuántas alarmas al día generaría", "Qué parte de las alarmas sería real", "Si caben en la capacidad del equipo"],
        "Interpreta el 99 % como recall de 99 % y 1 % de falsos positivos, y completa las cuentas.",
        """
        posts, tasa_base, recall, fp = 200_000, 0.002, 0.99, 0.01
        capacidad = 1_000

        reales = ⟦posts * tasa_base * recall⟧
        falsas = ⟦posts * (1 - tasa_base) * fp⟧
        alarmas = reales + falsas
        print(f'alarmas al día: {alarmas:.0f}')
        print(f'alarmas reales: {reales:.0f} ({⟦reales / alarmas⟧:.0%})')
        print('¿alcanza el equipo?', ⟦alarmas <= capacidad⟧)
        """,
        "Separa los posts en dos montones: con amenaza y sin amenaza.",
        "Con amenaza: posts * tasa_base. Sin amenaza: posts * (1 - tasa_base). A cada montón se le aplica su tasa.",
        "reales = posts * tasa_base * recall; falsas = posts * (1 - tasa_base) * fp"),
    "exit": {
        "prompt": "Explícale a alguien que no sabe de números por qué un detector que 'acierta el 90 %' puede equivocarse en la mayoría de lo que marca.",
        "model": "Porque lo dañino es raro. En 10.000 posts hay 100 dañinos y 9.900 sanos. Encuentra 90 de los 100, pero un error pequeño (5 %) sobre 9.900 sanos son 495 posts marcados por error. De 585 marcados, solo 90 lo merecían. Una buena explicación usa conteos, no fórmulas, y nombra la rareza del daño como la causa.",
    },
}

# ═════════════════════════ 3 · Muestra ═════════════════════════
MODULES[3] = {
    "title": "De la muestra a la población",
    "question": "Si solo miré 100 posts, ¿qué sé de los otros 100.000?",
    "learn": ["Error estándar", "Binomial", "Intervalo de confianza", "Valor p por permutación"],
    "summary": [
        "Una muestra al azar da un resultado cercano al real, no igual. Lo que varía de muestra a muestra se puede calcular.",
        "El error se achica con la raíz del tamaño: para la mitad de error necesitas cuatro veces más datos.",
        "Un intervalo del 95 % sale de un método que acierta en 95 de cada 100 usos.",
        "El valor p responde: si no hubiera ningún efecto, ¿cada cuánto vería algo así de grande solo por azar?",
    ],
    "lessons": [
        lesson("La misma pregunta, muestras distintas", 25, [
            ("La sopa", """
             Para saber si la sopa está salada no te la tomas toda: la revuelves y pruebas una cucharada. Revolver es **elegir al azar**. Si sacas la cucharada solo del borde, no importa lo grande que sea.

             Y ojo: importa el tamaño de la **cucharada**, no el de la olla. 1.000 posts al azar dicen casi lo mismo de una red de un millón que de una de mil millones."""),
            ("El error estándar", """
             Si tomaras muchas muestras de tamaño n, cada una daría una proporción algo distinta. La desviación estándar de esas proporciones tiene nombre: **error estándar**. Para una proporción p es `raíz(p × (1 - p) / n)`.

             De dónde sale: una columna de unos y ceros tiene varianza `p × (1 - p)`. Al promediar n valores independientes, la varianza se divide para n. La raíz devuelve las unidades."""),
            ("La raíz cobra caro", """
             Como n está dentro de una raíz, pasar de 100 a 400 datos (cuatro veces más trabajo) reduce el error solo **a la mitad**. Por eso hay un punto en que conviene mejorar el instrumento en vez de juntar más datos."""),
        ], [
            ex("m03-e1", "Saca 2.000 muestras de cada tamaño de una población con 20 % de posts dañinos. Compara la dispersión que ves con la que predice la fórmula del error estándar.",
               """
               import random
               from statistics import pstdev
               random.seed(3)
               p = 0.20

               def una_muestra(n):
                   return ⟦sum(random.random() < p for _ in range(n)) / n⟧

               for n in [10, 40, 160]:
                   resultados = [una_muestra(n) for _ in range(2_000)]
                   formula = ⟦(p * (1 - p) / n) ** 0.5⟧
                   print(f'n={n:>3}: entre {min(resultados):.0%} y {max(resultados):.0%}, '
                         f'dispersión {pstdev(resultados):.3f}, fórmula {formula:.3f}')
               """,
               "Una muestra es la proporción de éxitos en n intentos al azar.",
               "Error estándar: la raíz de p * (1 - p) / n. La raíz es ** 0.5.",
               "formula = (p * (1 - p) / n) ** 0.5"),
            ex("m03-e2", "Despeja n: ¿cuántos posts hay que etiquetar para que el error estándar de una proporción sea el pedido? Usa p = 0,5, que es el peor caso.",
               """
               from math import ceil

               def n_necesario(error_estandar, p=0.5):
                   return ⟦ceil(p * (1 - p) / error_estandar ** 2)⟧

               for ee in [0.05, 0.025, 0.0125]:
                   print(f'error estándar {ee:.2%}: {n_necesario(ee)} posts')
               """,
               "Parte de ee = raíz(p(1-p)/n), eleva al cuadrado los dos lados y despeja n.",
               "n = p * (1 - p) / ee². Redondea hacia arriba con ceil.",
               "return ceil(p * (1 - p) / error_estandar ** 2)"),
            quiz("m03-q1", "Una encuesta voluntaria en la app recibe 80.000 respuestas; otra al azar, 1.200. ¿Cuál describe mejor a los usuarios?",
                 ["La de 1.200 al azar: su error se puede calcular y es pequeño; en la otra respondió quien quiso",
                  "La de 80.000, porque tiene menos error estándar",
                  "Son equivalentes si se promedian",
                  "Ninguna, porque no preguntaron a todos"],
                 "El error estándar solo mide el azar del muestreo. No dice nada del sesgo de quién decidió responder. Con 80.000 voluntarios tendrías un error estándar minúsculo alrededor de un número equivocado."),
        ]),
        lesson("La binomial: contar éxitos", 25, [
            ("Construirla desde cero", """
             Miras n posts y cada uno es dañino con probabilidad p. ¿Qué probabilidad hay de encontrar exactamente k? Una secuencia concreta con k dañinos tiene probabilidad `p^k × (1-p)^(n-k)`: es la regla del producto. Pero hay muchas secuencias con k dañinos, tantas como maneras de elegir k lugares entre n: `comb(n, k)`.

             Multiplica las dos cosas y tienes la **distribución binomial**."""),
            ("La cola: 'k o más'", """
             Casi nunca interesa "exactamente 6". Interesa "**6 o más**", porque así funciona un umbral. Es la suma de las probabilidades de 6, 7, 8... hasta n.

             Con esa suma responderás en el módulo 8 una pregunta que la película deja abierta: ¿cuántos grupos normales cruzan el 30 % solo por mala suerte?"""),
        ], [
            ex("m03-e3", "Escribe la probabilidad binomial de k éxitos en n intentos. Comprueba que todas las posibilidades suman 1 y dibuja la distribución.",
               """
               from math import comb

               def binomial(k, n, p):
                   return ⟦comb(n, k) * p ** k * (1 - p) ** (n - k)⟧

               n, p = 10, 0.20
               print('suma total:', round(sum(binomial(k, n, p) for k in range(n + 1)), 6))
               for k in range(7):
                   pr = binomial(k, n, p)
                   print(f'{k} dañinos: {pr:6.1%} {"█" * round(pr * 100)}')
               """,
               "Dos ingredientes: cuántas secuencias hay y qué probabilidad tiene cada una.",
               "comb(n, k) cuenta las secuencias; p ** k * (1 - p) ** (n - k) es la probabilidad de una.",
               "return comb(n, k) * p ** k * (1 - p) ** (n - k)"),
            ex("m03-e4", "Un grupo normal tiene 20 % de posts con riesgo. Si revisas 20 posts, ¿qué probabilidad hay de ver 30 % o más (6 o más posts)? ¿Y si revisas 200 (60 o más)?",
               """
               from math import comb

               def cola(k_min, n, p):
                   return ⟦sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(k_min, n + 1))⟧

               print(f'20 posts, 6 o más:   {cola(6, 20, 0.20):.1%}')
               print(f'200 posts, 60 o más: {cola(60, 200, 0.20):.3%}')
               """,
               "'k o más' es una suma: desde k_min hasta n inclusive.",
               "range(k_min, n + 1) incluye a n. Dentro va la fórmula binomial.",
               "sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(k_min, n + 1))"),
        ]),
        lesson("Intervalos: decir cuánto no sabes", 30, [
            ("La campana aparece sola", """
             Suma o promedia muchas cosas independientes y el resultado se distribuye como una **campana** (la normal), aunque las cosas originales no lo sean. Es el **teorema central del límite**, y es la razón por la que la normal está en todas partes: casi todo lo que calculamos son promedios.

             En una campana, el 95 % de los valores queda a menos de **1,96** desviaciones del centro. De ahí sale ese número famoso."""),
            ("El intervalo del 95 %", """
             Toma tu proporción y súmale y réstale 1,96 errores estándar. Ese rango es un **intervalo de confianza del 95 %**. Significa: "si repitiera todo el procedimiento muchas veces, 95 de cada 100 intervalos contendrían el valor real".

             No significa que el 95 % de los posts esté ahí. Tampoco promete que *este* intervalo en particular acertó."""),
            ("Cuándo se rompe", """
             La campana es una aproximación. Con pocos datos o proporciones muy cercanas a 0 o 1 falla. El síntoma: ves 0 dañinos en 10 posts, la fórmula da un error estándar de cero y te dice "entre 0 % y 0 %". Certeza absoluta con diez datos. En el módulo 8 lo arreglarás con el intervalo de Wilson."""),
        ], [
            ex("m03-e5", "Pide a la normal el número que deja 2,5 % en cada cola, construye el intervalo del 95 % y aplícalo a 45 dañinos en 300 posts.",
               """
               from statistics import NormalDist
               z = ⟦NormalDist().inv_cdf(0.975)⟧

               def intervalo(k, n):
                   p = k / n
                   ee = (p * (1 - p) / n) ** 0.5
                   return ⟦p - z * ee, p + z * ee⟧

               print(f'z = {z:.2f}')
               a, b = intervalo(45, 300)
               print(f'45 de 300: entre {a:.1%} y {b:.1%}')
               a, b = intervalo(0, 10)
               print(f'0 de 10:   entre {a:.1%} y {b:.1%}  <- ¿seguro?')
               """,
               "Dejar 2,5 % arriba significa tener 97,5 % debajo. inv_cdf responde qué valor cumple eso.",
               "El intervalo es la proporción menos y más z errores estándar.",
               "z = NormalDist().inv_cdf(0.975)   y   return p - z * ee, p + z * ee"),
            ex("m03-e6", "Pon a prueba la promesa del 95 %: genera 2.000 estudios, calcula el intervalo de cada uno y mide cuántos contienen el valor real.",
               """
               import random
               random.seed(6)

               def intervalo(k, n):
                   p = k / n
                   ee = (p * (1 - p) / n) ** 0.5
                   return p - 1.96 * ee, p + 1.96 * ee

               def cobertura(p_real, n, estudios=2_000):
                   aciertos = 0
                   for _ in range(estudios):
                       k = sum(random.random() < p_real for _ in range(n))
                       a, b = intervalo(k, n)
                       ⟦aciertos += a <= p_real <= b⟧
                   return aciertos / estudios

               print(f'p = 20 %, n = 300: acierta el {cobertura(0.20, 300):.0%}')
               print(f'p = 5 %,  n = 20:  acierta el {cobertura(0.05, 20):.0%}')
               """,
               "Un intervalo acierta si el valor real cae entre sus dos extremos.",
               "En Python puedes encadenar: a <= p_real <= b. Es True o False, y sumar True suma 1.",
               "aciertos += a <= p_real <= b"),
            quiz("m03-q2", "Un reporte dice: '15 % de daño, intervalo del 95 % entre 11 % y 19 %'. ¿Qué lectura es correcta?",
                 ["El método que generó este rango acierta en 95 de cada 100 usos; valores entre 11 % y 19 % son compatibles con los datos",
                  "El 95 % de los posts tiene entre 11 % y 19 % de daño",
                  "Hay 95 % de daño en el rango",
                  "El valor real es 15 % con 95 % de seguridad"],
                 "La confianza es una propiedad del procedimiento. El intervalo habla del parámetro (la tasa real), no de los posts individuales, y el centro no es más que tu mejor estimación."),
        ]),
        lesson("¿Efecto o casualidad? El valor p", 25, [
            ("Hacer de abogado del azar", """
             Dos versiones de una pantalla dan 12 % y 16 % de clics. ¿Es real? Supón lo contrario: que las etiquetas "A" y "B" **no significan nada**. Entonces podrías barajarlas y obtener diferencias parecidas.

             Baraja miles de veces y cuenta cuántas veces el azar produce una diferencia igual o mayor que la tuya. Esa fracción es el **valor p**. No hace falta ninguna fórmula: se llama **prueba de permutación**."""),
            ("Lo que p no es", """
             Un p de 0,03 **no** dice que haya 97 % de probabilidad de que el efecto exista. Dice: si no hubiera efecto, vería algo así el 3 % de las veces. Es otra vez el error de invertir la condicional.

             Tampoco dice que el efecto sea grande. Con millones de usuarios, una diferencia inútil tiene un p diminuto. Y si haces 20 pruebas sin ningún efecto real, espera que una dé p < 0,05."""),
        ], [
            ex("m03-e7", "Haz una prueba de permutación: junta los dos grupos, baraja, vuelve a partir y cuenta cuántas veces la diferencia es al menos tan grande como la observada (hacia cualquier lado).",
               """
               import random
               random.seed(8)
               a = [1] * 24 + [0] * 176     # 12 % de 200
               b = [1] * 32 + [0] * 168     # 16 % de 200
               observada = sum(b) / len(b) - sum(a) / len(a)

               todos = a + b
               extremos, veces = 0, 4_000
               for _ in range(veces):
                   ⟦random.shuffle(todos)⟧
                   falsa_a, falsa_b = todos[:200], todos[200:]
                   dif = sum(falsa_b) / 200 - sum(falsa_a) / 200
                   ⟦extremos += abs(dif) >= abs(observada) - 1e-12⟧

               print(f'diferencia observada: {observada:.0%}')
               print(f'valor p: {extremos / veces:.2f}')
               """,
               "En cada vuelta hay que barajar la lista completa antes de partirla.",
               "Cuenta la vuelta si abs(dif) es mayor o igual a abs(observada). Resta 1e-12 para evitar problemas de redondeo.",
               "random.shuffle(todos)   y   extremos += abs(dif) >= abs(observada) - 1e-12"),
            quiz("m03-q3", "Pruebas 40 métricas en un experimento que en realidad no cambió nada. ¿Cuántas esperas ver con p < 0,05?",
                 ["Unas 2, por puro azar",
                  "Ninguna, porque no hay efecto",
                  "Unas 20",
                  "Exactamente 5"],
                 "40 × 0,05 = 2. Quien muestra solo esas dos y calla las otras 38 no miente en ninguna cifra y aun así engaña. En el módulo 8 verás lo mismo con 252 grupos."),
        ]),
    ],
    "scenario": ticket("m03-s1", "Un titular con 40 posts", "Sofía Calle", "chat interno",
        "Una periodista revisó 40 posts del grupo 'Cuenca Opina', encontró 6 con desinformación y va a publicar que 'el 15 % del grupo es mentira'. ¿Qué tan firme es eso? ¿Cuántos posts harían falta para decirlo con ±3 puntos?",
        ["Intervalo del 95 % de la muestra de 40", "Tamaño de muestra para un margen de ±3 puntos usando la tasa observada", "Se redondea hacia arriba"],
        "Calcula el intervalo y despeja n del margen: margen = 1,96 × error estándar.",
        """
        from math import ceil
        k, n = 6, 40
        p = k / n
        ee = ⟦(p * (1 - p) / n) ** 0.5⟧
        print(f'observado {p:.0%}, compatible con entre {p - 1.96 * ee:.0%} y {p + 1.96 * ee:.0%}')

        margen = 0.03
        n_necesario = ⟦ceil(1.96 ** 2 * p * (1 - p) / margen ** 2)⟧
        print(f'para ±3 puntos hacen falta {n_necesario} posts elegidos al azar')
        """,
        "El error estándar es el de siempre: raíz de p(1-p)/n.",
        "margen = 1.96 * raíz(p(1-p)/n). Eleva al cuadrado y despeja n.",
        "n_necesario = ceil(1.96 ** 2 * p * (1 - p) / margen ** 2)"),
    "exit": {
        "prompt": "¿Qué pasa con el margen de error si duplicas la muestra? ¿Y qué error no se reduce por mucho que la agrandes?",
        "model": "Al duplicar n, el margen se divide para raíz de 2: baja cerca de 29 %, no a la mitad (para la mitad hacen falta 4 veces más datos). El sesgo no se reduce: si la muestra no fue al azar o el instrumento se equivoca siempre hacia un lado, más datos solo dan más seguridad en un número equivocado.",
    },
}

# ═════════════════════════ 4 · Herramientas ═════════════════════════
MODULES[4] = {
    "title": "Herramientas: NumPy y pandas",
    "question": "¿Cómo se hace lo mismo con un millón de filas?",
    "learn": ["Vectorizar", "Máscaras booleanas", "groupby y merge", "Simular con matrices"],
    "summary": [
        "NumPy aplica una operación a toda una columna de una vez: menos código y mucho más rápido que un for.",
        "Una comparación sobre un arreglo devuelve una máscara de True y False; su promedio es una proporción.",
        "pandas es SQL dentro de Python: filtrar es WHERE, groupby es GROUP BY y merge es JOIN.",
        "Una simulación entera cabe en una matriz: cada fila es una repetición del mundo.",
    ],
    "lessons": [
        lesson("NumPy: pensar en columnas", 25, [
            ("Por qué no un for", """
             Una lista de Python guarda cajas sueltas: cada elemento puede ser de un tipo distinto y Python lo revisa cada vez. Un **arreglo** de NumPy guarda números del mismo tipo, uno junto al otro, y opera sobre todos en código compilado.

             `vistas * 2` duplica un millón de valores en una línea. A esto se le llama **vectorizar**: describes la operación sobre la columna entera y no sobre cada elemento."""),
            ("Máscaras", """
             `vistas > 100` no devuelve un sí o no: devuelve **un sí o no por elemento**. Esa máscara sirve para tres cosas. Contar: `mascara.sum()`. Sacar la proporción: `mascara.mean()`. Filtrar: `vistas[mascara]`.

             Las máscaras se combinan con `&` (y), `|` (o) y `~` (no). Cada comparación va entre paréntesis: `(a > 1) & (b < 5)`."""),
        ], [
            ex("m04-e1", "Con arreglos y sin ningún for: cuenta posts virales (más de 1000 vistas), la proporción de dañinos y la proporción de VISTAS dañinas.",
               """
               import numpy as np
               vistas = np.array([120, 4500, 80, 2300, 60, 990, 1500, 40])
               danino = np.array([False, True, False, False, False, True, True, False])

               virales = ⟦(vistas > 1000).sum()⟧
               prop_posts = ⟦danino.mean()⟧
               prop_vistas = ⟦vistas[danino].sum() / vistas.sum()⟧
               print('virales:', virales)
               print(f'posts dañinos: {prop_posts:.1%}')
               print(f'vistas dañinas: {prop_vistas:.1%}')
               """,
               "Una máscara se suma para contar y se promedia para obtener una proporción.",
               "vistas[danino] se queda solo con las vistas de los posts dañinos.",
               "(vistas > 1000).sum(); danino.mean(); vistas[danino].sum() / vistas.sum()"),
            ex("m04-e2", "Cuenta las cuatro combinaciones entre lo real y lo marcado usando &, | y ~. Son las casillas que usarás en el módulo 5.",
               """
               import numpy as np
               real    = np.array([1, 0, 1, 1, 0, 0, 0, 1], dtype=bool)
               marcado = np.array([1, 1, 0, 1, 0, 0, 1, 1], dtype=bool)

               print('dañino y marcado:   ', ⟦(real & marcado).sum()⟧)
               print('sano y marcado:     ', ⟦(~real & marcado).sum()⟧)
               print('dañino sin marcar:  ', ⟦(real & ~marcado).sum()⟧)
               print('sano sin marcar:    ', ⟦(~real & ~marcado).sum()⟧)
               """,
               "~real significa 'no dañino'.",
               "Combina con & y rodea la expresión con paréntesis antes de .sum().",
               "(real & marcado).sum(), (~real & marcado).sum(), (real & ~marcado).sum(), (~real & ~marcado).sum()"),
        ], bridge=("Puente: de listas a arreglos", "Con listas", "Con NumPy", [
            ("[x * 2 for x in xs]", "xs * 2", "Opera sobre toda la columna"),
            ("sum(1 for x in xs if x > 5)", "(xs > 5).sum()", "Contar"),
            ("[x for x in xs if x > 5]", "xs[xs > 5]", "Filtrar"),
            ("[a if c else b for ...]", "np.where(c, a, b)", "Elegir por condición"),
            ("random.random() < p", "rng.random(n) < p", "n sorteos de una vez"),
        ])),
        lesson("pandas: la tabla que ya conoces de SQL", 30, [
            ("DataFrame", """
             Un `DataFrame` es una tabla: columnas con nombre, cada una un arreglo de NumPy. `df['vistas']` es una columna; `df[df['vistas'] > 100]` filtra filas con una máscara."""),
            ("Agrupar es partir, resumir y juntar", """
             `groupby` hace lo mismo que `GROUP BY`: parte la tabla por una clave, resume cada parte y arma una tabla nueva con una fila por grupo. En esta ruta es el paso central: convierte una tabla de **posts** en una tabla de **grupos**, es decir, cambia la unidad de análisis."""),
            ("Los huecos", """
             Un dato faltante aparece como `NaN`. `mean()` lo **ignora en silencio**: si faltan la mitad de las etiquetas, promedia la otra mitad sin avisarte. Mira siempre `df.isna().sum()` antes de creerle a un promedio."""),
        ], [
            ex("m04-e3", "Pasa de posts a grupos: para cada grupo calcula cuántos posts tiene, cuántos son de riesgo y la tasa. Ordena de mayor a menor tasa.",
               """
               import pandas as pd
               posts = pd.DataFrame({
                   'grupo':  ['barrio', 'barrio', 'politica', 'politica', 'politica', 'futbol', 'futbol', 'barrio'],
                   'riesgo': [0, 1, 1, 1, 0, 0, 0, 0],
               })
               t = posts.groupby('grupo').agg(posts=⟦('riesgo', 'size')⟧, k=⟦('riesgo', 'sum')⟧)
               t['tasa'] = ⟦t['k'] / t['posts']⟧
               print(⟦t.sort_values('tasa', ascending=False)⟧.round(2).to_string())
               """,
               "En agg, cada columna nueva se define con una tupla: (columna, función).",
               "'size' cuenta filas y 'sum' suma los unos. La tasa es k / posts.",
               "posts=('riesgo', 'size'), k=('riesgo', 'sum'), t['k'] / t['posts'], t.sort_values('tasa', ascending=False)"),
            ex("m04-e4", "Agrega a la tabla de posts el tamaño de su grupo con un merge que conserve todos los posts (como LEFT JOIN) e informa cuántos quedaron sin pareja.",
               """
               import pandas as pd
               posts = pd.DataFrame({'post': [1, 2, 3, 4], 'grupo': ['barrio', 'futbol', 'barrio', 'oculto']})
               grupos = pd.DataFrame({'grupo': ['barrio', 'futbol'], 'miembros': [340, 1200]})

               unido = ⟦posts.merge(grupos, on='grupo', how='left')⟧
               print(unido.to_string(index=False))
               print('posts sin grupo conocido:', ⟦unido['miembros'].isna().sum()⟧)
               """,
               "merge es el JOIN de pandas; how='left' conserva todas las filas de la izquierda.",
               "Los que no encuentran pareja quedan con NaN, y .isna().sum() los cuenta.",
               "posts.merge(grupos, on='grupo', how='left')   y   unido['miembros'].isna().sum()"),
            quiz("m04-q1", "`df['danino'].mean()` devuelve 0.40, pero `df['danino'].isna().mean()` devuelve 0.75. ¿Qué sabes?",
                 ["Que el 40 % es solo entre el 25 % de posts que tiene etiqueta; del resto no sabes nada",
                  "Que el 40 % de todos los posts es dañino",
                  "Que hay que rellenar los huecos con 0 y volver a calcular",
                  "Que pandas lanzará un error"],
                 "mean() saltó los NaN sin avisar. Rellenar con 0 sería afirmar que todo lo no revisado es sano. Lo honesto es reportar la tasa junto con cuántos posts faltan y por qué."),
        ], bridge=("Puente: de SQL a pandas", "SQL", "pandas", [
            ("WHERE vistas > 100", "df[df['vistas'] > 100]", "Filtrar"),
            ("GROUP BY grupo", "df.groupby('grupo')", "Agrupar"),
            ("COUNT(*), SUM(x)", ".agg(n=('x','size'), s=('x','sum'))", "Resumir"),
            ("LEFT JOIN g USING (id)", "df.merge(g, on='id', how='left')", "Unir"),
            ("ORDER BY t DESC LIMIT 5", ".sort_values('t', ascending=False).head(5)", "Ordenar y cortar"),
        ])),
        lesson("Simular mundos con matrices", 25, [
            ("Un generador con semilla propia", """
             `rng = np.random.default_rng(7)` crea un generador con su semilla. Úsalo en vez de las funciones globales: dos partes de tu programa no se estorban y tu resultado se puede repetir."""),
            ("Filas = mundos", """
             `rng.random((1000, 50))` es una matriz de 1.000 filas y 50 columnas: 1.000 mundos con 50 posts cada uno. Compara con p, promedia por fila (`axis=1`) y tienes 1.000 proporciones posibles. Lo que en el módulo 3 eran dos bucles aquí es una línea.

             `axis=1` significa "aplasta las columnas y déjame un número por fila"; `axis=0`, "un número por columna"."""),
        ], [
            ex("m04-e5", "Simula 10.000 grupos con tasa real de 20 % y 50 posts cada uno. ¿Qué parte cruza el 30 % por azar? Compara con el atajo rng.binomial.",
               """
               import numpy as np
               rng = np.random.default_rng(7)

               mundos = ⟦rng.random((10_000, 50)) < 0.20⟧
               tasas = ⟦mundos.mean(axis=1)⟧
               print('forma:', mundos.shape)
               print(f'cruzan 30 % por azar: {(tasas >= 0.30).mean():.1%}')

               atajo = rng.binomial(50, 0.20, size=10_000) / 50
               print(f'con binomial:         {(atajo >= 0.30).mean():.1%}')
               """,
               "Un sorteo por post: una matriz de (grupos, posts) comparada con la probabilidad.",
               "Para obtener una tasa por grupo (fila) promedia con axis=1.",
               "mundos = rng.random((10_000, 50)) < 0.20; tasas = mundos.mean(axis=1)"),
            ex("m04-e6", "Usa np.where para simular un detector: marca lo dañino con probabilidad 0,90 y lo sano con probabilidad 0,05. Verifica que la precisión se parece a la que calculaste con Bayes (15 %).",
               """
               import numpy as np
               rng = np.random.default_rng(1)
               n = 200_000
               danino = rng.random(n) < 0.01
               marcado = np.where(danino, ⟦rng.random(n) < 0.90⟧, ⟦rng.random(n) < 0.05⟧)

               precision = ⟦danino[marcado].mean()⟧
               print(f'marcados: {marcado.sum()}')
               print(f'de lo marcado, dañino: {precision:.0%}')
               """,
               "np.where(condición, valor si True, valor si False) elige fila por fila.",
               "Entre los marcados, la proporción de dañinos: filtra danino con la máscara marcado y promedia.",
               "np.where(danino, rng.random(n) < 0.90, rng.random(n) < 0.05)   y   danino[marcado].mean()"),
        ]),
    ],
    "scenario": ticket("m04-s1", "La tabla de grupos", "Tomás Vera", "tarea en el tablero",
        "Te dejo el extracto crudo de posts y el catálogo de grupos. El extracto trae duplicados y etiquetas vacías. Integridad necesita una tabla por grupo para empezar a trabajar, y solo le sirven grupos con al menos 3 posts etiquetados.",
        ["Un registro por post", "Las etiquetas vacías no cuentan ni como sanas ni como dañinas", "Solo grupos con 3 o más posts etiquetados", "Incluye el nombre del grupo"],
        "Limpia, agrupa, filtra y une el nombre. El resultado va ordenado por tasa descendente.",
        """
        import pandas as pd
        posts = pd.DataFrame({
            'post':   [1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
            'gid':    [10, 10, 10, 10, 10, 20, 20, 20, 20, 30, 30, 20],
            'riesgo': [1, 0, 0, 1, None, 0, 0, 1, 0, 1, 1, None],
        })
        grupos = pd.DataFrame({'gid': [10, 20, 30], 'nombre': ['Cuenca Opina', 'Ventas Azuay', 'Memes']})

        limpio = ⟦posts.drop_duplicates('post').dropna(subset=['riesgo'])⟧
        t = limpio.groupby('gid').agg(posts=('riesgo', 'size'), k=('riesgo', 'sum')).reset_index()
        t = ⟦t[t['posts'] >= 3].copy()⟧
        t['tasa'] = t['k'] / t['posts']
        t = ⟦t.merge(grupos, on='gid', how='left')⟧.sort_values('tasa', ascending=False)
        print(t[['nombre', 'posts', 'k', 'tasa']].round(2).to_string(index=False))
        """,
        "Primero la limpieza: un método quita duplicados por columna y otro quita filas con huecos.",
        "drop_duplicates('post') y luego dropna(subset=['riesgo']). El filtro de tamaño va después de agrupar, como un HAVING.",
        "posts.drop_duplicates('post').dropna(subset=['riesgo']); t[t['posts'] >= 3].copy(); t.merge(grupos, on='gid', how='left')"),
    "exit": {
        "prompt": "Escribe (sin ejecutar) cómo simularías con NumPy cuántos de 252 grupos sanos cruzan un umbral por azar. ¿Qué es cada eje de tu matriz?",
        "model": "Con una matriz de forma (252, n_posts): cada fila es un grupo y cada columna un post. `(rng.random((252, 50)) < 0.20).mean(axis=1) >= 0.30` da un sí o no por grupo y `.sum()` los cuenta. Para saber cuánto varía ese conteo, se agrega un tercer eje con repeticiones: (1000, 252, 50).",
    },
}
