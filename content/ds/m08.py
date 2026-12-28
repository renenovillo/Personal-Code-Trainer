"""Módulo 8 · De posts a grupos: tamaño, azar y error."""
from base import ex, quiz, lesson, ticket

MODULE = {
    "title": "De posts a grupos: tamaño, azar y error",
    "question": "Este grupo tiene 30 % de posts de riesgo. ¿De verdad?",
    "principle": "Una proporción observada es una muestra.",
    "learn": ["Intervalo de Wilson", "Muchos grupos a la vez", "Corregir el error del clasificador"],
    "summary": [
        "3 de 10 y 3.000 de 10.000 son 30 %, pero el primero es compatible con casi cualquier cosa.",
        "El intervalo de Wilson funciona con pocos datos y nunca dice 'certeza absoluta' con diez posts.",
        "Si miras 252 grupos sanos con 20 posts cada uno, decenas cruzarán el 30 % por azar.",
        "Lo observado mezcla aciertos y errores del clasificador. Si conoces su recall y su especificidad, puedes despejar la tasa real.",
    ],
    "lessons": [
        lesson("Wilson: un intervalo que no se rompe", 30, [
            ("La escena", """
             En la película, Frances Haugen analiza 252 grupos políticos y señala aquellos donde el 30 % del contenido activa varias señales de riesgo. El procedimiento es: clasificar cada post, contar los que activan dos o más señales, sacar la proporción por grupo y marcar los que llegan al 30 %.

             Ya sabes hacer los primeros pasos. Falta la pregunta que en la película no se responde: **¿cuántos posts tenía cada grupo?**"""),
            ("El problema del intervalo simple", """
             En el módulo 3 viste que con 0 de 10 la fórmula simple dice "entre 0 % y 0 %". Falla porque calcula el error usando la proporción **observada**, como si ya fuera la real.

             **Wilson** invierte la pregunta: ¿qué tasas reales harían que mi observación no fuera rara? Es decir, busca todas las p para las que tu dato queda a menos de 1,96 errores estándar **de esa p**. Al despejar sale una ecuación de segundo grado; su solución es la fórmula que vas a programar."""),
            ("Cómo leer la fórmula", """
             El centro de Wilson no es k/n: está un poco corrido hacia 50 %, como si agregaras unos 4 posts imaginarios, la mitad dañinos. Con 10 posts ese empujón pesa; con 10.000 no se nota. Es prudencia automática: **mientras menos sabes, menos extremo te deja ser**."""),
        ], [
            ex("m08-e1", "Programa el intervalo de Wilson: el centro y el radio, los dos divididos para (1 + z²/n).",
               """
               def wilson(k, n, z=1.96):
                   p = k / n
                   base = 1 + z**2 / n
                   centro = ⟦(p + z**2 / (2 * n)) / base⟧
                   radio = ⟦z * (p * (1 - p) / n + z**2 / (4 * n**2)) ** 0.5 / base⟧
                   return max(0.0, centro - radio), min(1.0, centro + radio)

               for k, n in [(3, 10), (30, 100), (3_000, 10_000), (0, 10)]:
                   a, b = wilson(k, n)
                   print(f'{k:>4}/{n:<6} entre {a:.0%} y {b:.0%}')
               """,
               "Centro: (p + z²/(2n)) / base. Radio: z × raíz(p(1-p)/n + z²/(4n²)) / base.",
               "La raíz se escribe ** 0.5 y abarca toda la suma, así que va entre paréntesis.",
               "centro = (p + z**2 / (2 * n)) / base; radio = z * (p * (1 - p) / n + z**2 / (4 * n**2)) ** 0.5 / base"),
            ex("m08-e2", "Ordena los grupos de dos maneras: por tasa observada y por el piso del intervalo de Wilson. ¿Quién encabeza cada lista?",
               """
               def piso(k, n, z=1.96):
                   p, base = k / n, 1 + z**2 / n
                   return ((p + z**2 / (2 * n)) - z * (p * (1 - p) / n + z**2 / (4 * n**2)) ** 0.5) / base

               grupos = {'Vecinos Norte': (3, 5), 'Cuenca Opina': (88, 220), 'Memes': (6, 14), 'Política YA': (170, 500)}

               por_tasa = sorted(grupos, key=⟦lambda g: grupos[g][0] / grupos[g][1]⟧, reverse=True)
               por_piso = sorted(grupos, key=⟦lambda g: piso(*grupos[g])⟧, reverse=True)
               print('por tasa:', por_tasa)
               print('por piso:', por_piso)
               for g in por_piso:
                   k, n = grupos[g]
                   print(f'{g:14s} {k / n:.0%} observado, al menos {piso(k, n):.0%}')
               """,
               "sorted acepta key: una función que recibe el nombre del grupo y devuelve el número para ordenar.",
               "grupos[g] es la tupla (k, n). piso(*grupos[g]) la reparte en los dos argumentos.",
               "key=lambda g: grupos[g][0] / grupos[g][1]   y   key=lambda g: piso(*grupos[g])"),
            quiz("m08-q1", "Vecinos Norte tiene 60 % observado (3 de 5) y Cuenca Opina 40 % (88 de 220). Solo puedes actuar sobre uno esta semana y buscas el que con más seguridad supera el 30 %. ¿Cuál?",
                 ["Cuenca Opina: su piso está por encima de 30 %; el del otro no",
                  "Vecinos Norte, porque 60 % es mucho mayor que 40 %",
                  "Da igual, los dos superan 30 %",
                  "Ninguno, porque hacen falta 1.000 posts"],
                 "Con 5 posts, 60 % es compatible con una tasa real cercana al 23 %. La pregunta era por seguridad, y la seguridad la da el piso del intervalo."),
        ]),
        lesson("252 loterías al mismo tiempo", 25, [
            ("Quien busca mucho, encuentra", """
             Una probabilidad de 20 % de cruzar el umbral por mala suerte suena manejable. Pero miras **252 grupos**. El número esperado de falsas alarmas es `252 × probabilidad`: con 20 posts por grupo son casi 50 grupos inocentes en tu lista.

             Es el problema de las **comparaciones múltiples**, el mismo de las 40 métricas del módulo 3."""),
            ("Dos defensas", """
             Pedir **más posts** por grupo antes de juzgarlo, porque con más datos la mala suerte se diluye. O pedir **más evidencia**, por ejemplo que cruce el umbral el piso del intervalo y no la tasa observada. Las dos cuestan: dejas grupos sin evaluar o tardas más en actuar."""),
        ], [
            ex("m08-e3", "Calcula cuántos de 252 grupos con tasa real de 20 % cruzarían el 30 % por azar, según cuántos posts mires en cada uno.",
               """
               from math import comb, ceil

               def cruza_por_azar(n, p=0.20, corte=0.30):
                   k_min = ceil(corte * n - 1e-9)
                   return ⟦sum(comb(n, k) * p**k * (1 - p)**(n - k) for k in range(k_min, n + 1))⟧

               for n in [20, 50, 100, 200]:
                   esperados = ⟦252 * cruza_por_azar(n)⟧
                   print(f'{n:>3} posts por grupo: {esperados:5.1f} grupos inocentes en la lista')
               """,
               "Es la cola binomial del módulo 3: la suma desde k_min hasta n.",
               "El número esperado de falsas alarmas es la cantidad de grupos por la probabilidad de cada uno.",
               "sum(comb(n, k) * p**k * (1 - p)**(n - k) for k in range(k_min, n + 1))   y   252 * cruza_por_azar(n)"),
            ex("m08-e4", "¿Cuántos posts por grupo hacen falta para esperar menos de 1 falsa alarma entre 252? Busca de 10 en 10.",
               """
               from math import comb, ceil

               def esperados(n, grupos=252, p=0.20, corte=0.30):
                   k_min = ceil(corte * n - 1e-9)
                   return grupos * sum(comb(n, k) * p**k * (1 - p)**(n - k) for k in range(k_min, n + 1))

               n = 10
               ⟦while esperados(n) >= 1:
                   n += 10⟧
               print(f'{n} posts por grupo -> {esperados(n):.2f} falsas alarmas esperadas')
               """,
               "Sigue subiendo n mientras todavía esperes 1 o más falsas alarmas.",
               "Necesitas un while cuya condición sea justo lo que quieres dejar de cumplir.",
               "while esperados(n) >= 1:   y dentro   n += 10"),
        ]),
        lesson("Descontar los errores del clasificador", 30, [
            ("Lo observado es una mezcla", """
             Si un grupo tiene 20 % de posts de riesgo reales y tu clasificador falla, no observarás 20 %. Verás los dañinos que sí encontró **más** los sanos que marcó por error: `observada = real × recall + (1 - real) × falsos_positivos`.

             Con recall de 70 % y 20 % de falsos positivos, un 20 % real se ve como 30 %. **El grupo cruza el umbral por culpa del instrumento.**"""),
            ("Despejar", """
             La **especificidad** es la parte de lo sano que dejas en paz: 1 menos los falsos positivos. Despeja la tasa real y sale el estimador de **Rogan y Gladen**: `(observada + especificidad - 1) / (recall + especificidad - 1)`. Viene de la epidemiología, donde se usa para estimar enfermos con pruebas imperfectas; el problema es el mismo."""),
            ("Cuidado con la magia", """
             La corrección es tan buena como tu conocimiento del clasificador. Si su especificidad cambia de un idioma a otro, aplicar una sola inventa resultados. Y si da un número negativo, te está diciendo algo útil: lo observado se explica entero con falsos positivos."""),
        ], [
            ex("m08-e5", "Primero predice qué verás dada una tasa real; luego despeja y comprueba que recuperas la tasa original.",
               """
               def observar(real, recall, especificidad):
                   return ⟦real * recall + (1 - real) * (1 - especificidad)⟧

               def corregir(observada, recall, especificidad):
                   return ⟦(observada + especificidad - 1) / (recall + especificidad - 1)⟧

               for real in [0.05, 0.20, 0.40]:
                   vista = observar(real, 0.70, 0.80)
                   print(f'real {real:.0%} -> se ve {vista:.1%} -> corregida {corregir(vista, 0.70, 0.80):.0%}')
               """,
               "Lo observado suma dañinos detectados y sanos marcados por error.",
               "Los falsos positivos son 1 - especificidad. Para corregir, usa la fórmula de Rogan y Gladen.",
               "real * recall + (1 - real) * (1 - especificidad)   y   (observada + especificidad - 1) / (recall + especificidad - 1)"),
            ex("m08-e6", "El mismo 30 % observado significa cosas distintas según la calidad del clasificador. Corrige para tres casos y evita que el resultado salga del rango 0 a 1.",
               """
               def corregir(obs, recall, esp):
                   bruto = (obs + esp - 1) / (recall + esp - 1)
                   final = ⟦max(0.0, min(1.0, bruto))⟧
                   return final, bruto

               casos = {'muy bueno': (0.95, 0.98), 'regular': (0.70, 0.80), 'malo': (0.60, 0.65)}
               for nombre, (r, e) in casos.items():
                   final, bruto = corregir(0.30, r, e)
                   print(f'{nombre}: 30 % observado -> {final:.0%} real (cálculo bruto {bruto:.0%})')
               """,
               "Una proporción no puede ser menor que 0 ni mayor que 1.",
               "min(1.0, x) pone el techo y max(0.0, x) pone el piso.",
               "final = max(0.0, min(1.0, bruto))"),
            quiz("m08-q2", "La corrección de un grupo da -20 %. ¿Qué significa?",
                 ["Que ves menos marcas de las que generarían los falsos positivos por sí solos: no hay evidencia de daño, o la especificidad que usaste está mal",
                  "Que el grupo tiene daño negativo, es decir, que su contenido es mejor que el promedio de la plataforma y compensa al resto",
                  "Que hay un error de programación",
                  "Que hay que tomar el valor absoluto: 20 %"],
                 "Un imposible en el resultado delata un supuesto equivocado o una muestra pequeña. Repórtalo como 0 y revisa de dónde salió la especificidad."),
        ]),
    ],
    "scenario": ticket("m08-s1", "La lista que va a la reunión", "Lucía Andrade", "chat interno",
        "Mañana presento los grupos de alto riesgo. Tengo posts revisados y cuántos activaron dos o más señales. La última vez me preguntaron '¿qué tan seguro estás?' y no supe qué decir. El clasificador tiene recall de 80 % y especificidad de 90 %.",
        ["Tasa observada y piso de Wilson", "Tasa corregida por el error del clasificador", "Una etiqueta: 'seguro' si el piso llega a 30 %, 'revisar' si solo lo cruza la tasa, 'no' en otro caso"],
        "Completa la corrección y la etiqueta de cada grupo.",
        """
        def piso(k, n, z=1.96):
            p, base = k / n, 1 + z**2 / n
            return ((p + z**2 / (2 * n)) - z * (p * (1 - p) / n + z**2 / (4 * n**2)) ** 0.5) / base

        grupos = [('Cuenca Opina', 96, 220), ('Vecinos Norte', 4, 11), ('Política YA', 160, 500),
                  ('Ventas Azuay', 21, 300), ('Alerta Total', 41, 90)]
        RECALL, ESP = 0.80, 0.90

        for nombre, k, n in grupos:
            tasa = k / n
            corregida = ⟦max(0, (tasa + ESP - 1) / (RECALL + ESP - 1))⟧
            ⟦if piso(k, n) >= 0.30:
                etiqueta = 'seguro'
            elif tasa >= 0.30:
                etiqueta = 'revisar'
            else:
                etiqueta = 'no'⟧
            print(f'{nombre:14s} n={n:<4} tasa {tasa:.0%}, piso {piso(k, n):.0%}, corregida {corregida:.0%} -> {etiqueta}')
        """,
        "Rogan-Gladen: (observada + especificidad - 1) / (recall + especificidad - 1).",
        "Pregunta primero por la condición más exigente: el piso.",
        "if piso(k, n) >= 0.30: etiqueta = 'seguro'; elif tasa >= 0.30: etiqueta = 'revisar'; else: etiqueta = 'no'"),
    "exit": {
        "prompt": "¿Qué le pedirías a Frances antes de aceptar su lista de grupos? Nombra al menos cuatro cosas y di por qué cada una puede cambiar la lista.",
        "model": "Mínimo: (1) cuántos posts por grupo, porque con pocos el azar cruza el umbral; (2) recall y especificidad del clasificador, porque los falsos positivos inflan la tasa; (3) qué ventana de tiempo usó, porque una semana mala no es un patrón; (4) cuánto cambia la lista si mueves el 30 %. Suma puntos preguntar si las señales son independientes y si el clasificador funciona igual en todos los idiomas.",
    },
}
