"""Módulo 6 · Decidir: umbrales y costos."""
from base import ex, quiz, lesson, ticket

MODULE = {
    "title": "Decidir: umbrales y costos",
    "question": "El modelo dice 0,72. ¿Y ahora qué haces?",
    "principle": "Decidir es comparar costos.",
    "learn": ["Umbral por costos", "P80", "Versiones del modelo", "Calibración"],
    "summary": [
        "Un modelo entrega un puntaje; la decisión la pones tú con un umbral, y ese umbral sale de cuánto duele cada error.",
        "Conviene actuar cuando la probabilidad supera costo_FP / (costo_FP + costo_FN).",
        "P80 no significa 'puntaje mayor que 0,8': es el puntaje a partir del cual se acierta el 80 %, medido con datos etiquetados.",
        "Un umbral pertenece a una versión del modelo. Si cambia el modelo, se recalcula.",
    ],
    "lessons": [
        lesson("El umbral sale de los costos", 25, [
            ("Actuar o no actuar", """
             Un post tiene probabilidad p de ser dañino. Si **actúas**, te equivocas cuando era sano, y eso pasa con probabilidad 1 - p: costo esperado `(1 - p) × costo_FP`. Si **no actúas**, te equivocas cuando era dañino: costo esperado `p × costo_FN`.

             Actúa cuando lo primero sea menor que lo segundo. Despeja p y queda: **p > costo_FP / (costo_FP + costo_FN)**."""),
            ("Cada acción tiene su umbral", """
             Borrar un post legítimo es grave: si ese error duele 9 veces más que dejar pasar uno malo, borra solo con p > 0,90. Bajarle un poco el alcance es más leve: si omitir duele el doble que equivocarse, basta p > 0,33.

             El mismo puntaje de 0,72 significa "reducir alcance" y "no borrar". No hay contradicción: son decisiones distintas."""),
        ], [
            ex("m06-e1", "Calcula el umbral para tres acciones según el costo de cada error, y decide qué hacer con un post de puntaje 0,72.",
               """
               def umbral(costo_fp, costo_fn):
                   return ⟦costo_fp / (costo_fp + costo_fn)⟧

               acciones = {'borrar': (9, 1), 'pedir revisión humana': (1, 1), 'reducir alcance': (1, 2)}
               p = 0.72
               for accion, (fp, fn) in acciones.items():
                   u = umbral(fp, fn)
                   actuar = ⟦p > u⟧
                   print(f'{accion}: umbral {u:.2f} -> {"sí" if actuar else "no"}')
               """,
               "Es la fórmula que acabas de despejar.",
               "El costo del falso positivo va arriba: mientras más duele equivocarse al actuar, más alto el umbral.",
               "return costo_fp / (costo_fp + costo_fn)   y   actuar = p > u"),
            ex("m06-e2", "Verifica la fórmula sin álgebra: prueba umbrales de 0,00 a 1,00, calcula el costo total de cada uno y encuentra el más barato. Costos: FP = 3, FN = 1.",
               """
               import numpy as np
               rng = np.random.default_rng(2)
               p = rng.random(200_000)              # probabilidades bien calibradas
               danino = rng.random(200_000) < p      # con p = 0,7 es dañino el 70 % de las veces
               COSTO_FP, COSTO_FN = 3, 1

               def costo(u):
                   actuo = p > u
                   fp = ⟦(actuo & ~danino).sum()⟧
                   fn = ⟦(~actuo & danino).sum()⟧
                   return ⟦fp * COSTO_FP + fn * COSTO_FN⟧

               umbrales = np.arange(0, 1.01, 0.05)
               mejor = min(umbrales, key=costo)
               print(f'mejor umbral encontrado: {mejor:.2f}')
               print(f'umbral de la fórmula:    {COSTO_FP / (COSTO_FP + COSTO_FN):.2f}')
               """,
               "Falso positivo: actué y era sano. Falso negativo: no actué y era dañino.",
               "Cuenta cada tipo de error con máscaras y multiplica por su costo.",
               "fp = (actuo & ~danino).sum(); fn = (~actuo & danino).sum(); return fp * COSTO_FP + fn * COSTO_FN", xp=25),
            quiz("m06-q1", "En época electoral la empresa decide que dejar pasar desinformación duele el triple que antes. ¿Qué cambia en el sistema?",
                 ["El umbral baja; el modelo puede ser exactamente el mismo",
                  "Hay que reentrenar el modelo con más datos electorales",
                  "El umbral sube, para estar más seguros",
                  "La precisión del modelo mejora"],
                 "Si sube el costo de omitir, el denominador crece y el umbral baja: se actúa con menos certeza. Es una decisión de valores, no de ingeniería, y por eso alguien tiene que firmarla."),
        ]),
        lesson("P80: elegir por la precisión que prometes", 30, [
            ("De la precisión al puntaje", """
             En la práctica se suele decidir al revés: "quiero acertar al menos el 80 % de las veces". Ordena los posts etiquetados de mayor a menor puntaje y baja uno por uno, calculando la precisión acumulada. El **puntaje más bajo que todavía cumple** el 80 % es el umbral **P80**.

             ¿Por qué el más bajo? Porque entre los que cumplen es el que marca más posts, o sea, el de mayor recall."""),
            ("Un umbral tiene dueño", """
             Sale una versión nueva del modelo. Ordena los posts igual de bien, pero reparte puntajes más altos. Si alguien deja el umbral viejo, marcará muchísimo más y la precisión se desploma, **aunque el modelo sea igual de bueno**.

             Regla de operación: umbral y versión se guardan juntos y se recalculan juntos."""),
        ], [
            ex("m06-e3", "Implementa el P80 desde cero: recorre los posts del puntaje más alto al más bajo y guarda el último puntaje donde la precisión acumulada llega al objetivo.",
               """
               def umbral_para_precision(reales, puntajes, objetivo=0.80):
                   pares = ⟦sorted(zip(puntajes, reales), reverse=True)⟧
                   total = sum(reales)
                   aciertos, umbral, recall = 0, None, 0.0
                   for i, (s, r) in enumerate(pares, start=1):
                       aciertos += r
                       if ⟦aciertos / i >= objetivo⟧:
                           umbral, recall = ⟦s, aciertos / total⟧
                   return umbral, recall

               puntajes = [0.95, 0.91, 0.88, 0.80, 0.74, 0.66, 0.60, 0.45, 0.30, 0.10]
               reales   = [1,    1,    0,    1,    1,    0,    1,    0,    0,    0]
               for obj in [0.95, 0.80, 0.50]:
                   u, r = umbral_para_precision(reales, puntajes, obj)
                   print(f'P{obj * 100:.0f}: puntaje >= {u}, recall {r:.0%}')
               """,
               "Al ir por la posición i, ya marcaste i posts. ¿Cuántos eran dañinos?",
               "La precisión acumulada es aciertos / i. Si cumple, este puntaje pasa a ser el candidato.",
               "sorted(zip(puntajes, reales), reverse=True); if aciertos / i >= objetivo: umbral, recall = s, aciertos / total", xp=25),
            ex("m06-e4", "La versión 2 ordena igual que la 1 pero puntúa más alto. Mide la precisión de la v2 con el umbral viejo y con el suyo.",
               """
               import numpy as np
               rng = np.random.default_rng(11)
               real = rng.random(60_000) < 0.10
               sigmoide = lambda x: 1 / (1 + np.exp(-x))
               logit = rng.normal(np.where(real, 1.0, -2.5), 1.2)
               v1, v2 = sigmoide(logit), sigmoide(logit + 1.5)

               def p80(real, puntaje):
                   orden = np.argsort(-puntaje)
                   prec = np.cumsum(real[orden]) / np.arange(1, len(real) + 1)
                   return puntaje[orden][np.where(prec >= 0.80)[0].max()]

               def precision(real, marcado):
                   return real[marcado].mean()

               u1, u2 = ⟦p80(real, v1), p80(real, v2)⟧
               con_viejo = ⟦precision(real, v2 >= u1)⟧
               con_suyo = ⟦precision(real, v2 >= u2)⟧
               print(f'P80 de v1: {u1:.2f} | P80 de v2: {u2:.2f}')
               print(f'v2 con el umbral viejo: precisión {con_viejo:.0%}')
               print(f'v2 con su umbral:       precisión {con_suyo:.0%}')
               """,
               "Cada versión necesita su propio P80.",
               "Marcar es comparar el puntaje de una versión con un umbral: v2 >= u1 usa el viejo.",
               "u1, u2 = p80(real, v1), p80(real, v2); precision(real, v2 >= u1); precision(real, v2 >= u2)", xp=25),
            quiz("m06-q2", "¿En qué se diferencian 'puntaje mayor que 0,8' y 'P80'?",
                 ["El primero es un valor que da el modelo; el segundo, el puntaje donde se MIDIÓ 80 % de precisión con datos etiquetados",
                  "En nada: son dos formas de escribir la misma regla, una con decimales y la otra con porcentaje",
                  "P80 significa que el modelo se entrenó con el 80 % de los datos",
                  "P80 marca el 80 % de los posts"],
                 "En tu ejercicio el P80 de la v1 era un puntaje de 0,48. Un 0,8 del modelo solo equivale a 80 % de aciertos si está calibrado, que es la siguiente lección."),
        ], real=("Los umbrales con nombre de precisión",
                 "Facebook nombraba sus umbrales por la precisión lograda: P80 es el puntaje a partir del cual se acierta el 80 %. Había uno por idioma y se recalculaban con cada versión. El 'P50 confidence model' que menciona la película sería el que acierta la mitad.", ["D4", "1"])),
        lesson("Calibración: que 0,9 signifique 90 %", 25, [
            ("Un puntaje no es una probabilidad hasta que se comprueba", """
             La fórmula de costos supone que p es una **probabilidad de verdad**. Un modelo está **calibrado** si, entre los posts a los que da 0,9, cerca del 90 % son dañinos; entre los de 0,3, el 30 %.

             Muchos modelos ordenan muy bien y calibran mal. Para elegir "los 100 peores" basta ordenar. Para decidir con costos, no."""),
            ("Cómo se revisa", """
             Agrupa los posts por rango de puntaje, compara el **puntaje promedio** de cada rango con la **tasa real** de daño y mira la distancia. Si el modelo dice 0,8 y la realidad es 0,5, está sobreconfiado."""),
        ], [
            ex("m06-e5", "Construye la tabla de calibración: cinco rangos de puntaje, y en cada uno el puntaje promedio contra la tasa real.",
               """
               import numpy as np
               rng = np.random.default_rng(4)
               verdadera = rng.random(50_000)
               danino = rng.random(50_000) < verdadera
               puntaje = verdadera ** 0.5            # ordena perfecto, pero exagera

               rango = ⟦np.minimum((puntaje * 5).astype(int), 4)⟧
               for r in range(5):
                   m = rango == r
                   dice = ⟦puntaje[m].mean()⟧
                   pasa = ⟦danino[m].mean()⟧
                   print(f'{r / 5:.1f}-{(r + 1) / 5:.1f}: dice {dice:.2f}, pasa {pasa:.2f}')
               """,
               "Multiplica por 5 y quédate con la parte entera para obtener un rango de 0 a 4.",
               "np.minimum(..., 4) evita que un puntaje de 1.0 caiga en un sexto rango. Después promedia dentro de cada máscara.",
               "rango = np.minimum((puntaje * 5).astype(int), 4); dice = puntaje[m].mean(); pasa = danino[m].mean()", xp=25),
            quiz("m06-q3", "El modelo del ejercicio dice 0,70 en promedio para un rango donde la tasa real ronda 0,50. Usas la regla 'actuar si p > 0,60'. ¿Qué ocurre?",
                 ["Actúas sobre posts que en realidad tienen 50 % de probabilidad: más falsos positivos de los que aceptaste",
                  "Nada, porque el modelo ordena bien y eso es lo único que importa para decidir",
                  "Actúas de menos y se escapa daño",
                  "El recall cae a cero"],
                 "La decisión comparó costos con un número inflado. Se arregla corrigiendo el puntaje con datos etiquetados (calibrar) o fijando el umbral por precisión medida, como el P80."),
        ]),
    ],
    "scenario": ticket("m06-s1", "Dos acciones, un modelo", "Marco Peralta", "reunión semanal",
        "Tenemos un modelo de clickbait ya calibrado. Legal dice que borrar por error duele 4 veces más que omitir. Para reducir alcance, omitir duele 3 veces más que equivocarse. Dame los umbrales y dime cuántos posts del lote de hoy caen en cada acción.",
        ["Un umbral por acción, derivado de los costos", "Borrar tiene prioridad: un post no recibe dos acciones", "Conteo final por acción"],
        "Completa los umbrales y la función que decide qué hacer con cada puntaje.",
        """
        lote = [0.98, 0.91, 0.83, 0.79, 0.62, 0.55, 0.41, 0.33, 0.26, 0.24, 0.12, 0.05]
        u_borrar = ⟦4 / (4 + 1)⟧
        u_reducir = ⟦1 / (1 + 3)⟧

        def decidir(p):
            ⟦if p > u_borrar:
                return 'borrar'
            if p > u_reducir:
                return 'reducir'
            return 'nada'⟧

        decisiones = [decidir(p) for p in lote]
        print(f'umbrales: borrar {u_borrar:.2f}, reducir {u_reducir:.2f}')
        for a in ['borrar', 'reducir', 'nada']:
            print(f'{a}: {decisiones.count(a)}')
        """,
        "costo_FP / (costo_FP + costo_FN). En borrar el FP cuesta 4 y el FN 1.",
        "En reducir, el FP cuesta 1 y el FN 3. En la función, pregunta primero por la acción más grave.",
        "u_borrar = 4 / (4 + 1); u_reducir = 1 / (1 + 3); if p > u_borrar: return 'borrar' ..."),
    "exit": {
        "prompt": "Elige una decisión automática que conozcas (un filtro de spam, un bloqueo de tarjeta). ¿Quién paga cada error y qué umbral le pondrías?",
        "model": "Ejemplo: bloqueo de tarjeta por sospecha de fraude. Falso positivo: el cliente queda sin poder pagar y la molestia es suya. Falso negativo: el banco asume el fraude. Si bloquear por error cuesta 1 y omitir cuesta 4, el umbral sería 1 / (1 + 4) = 0,20. La clave es notar que quien paga cada error suele ser distinto de quien elige el umbral.",
    },
}
