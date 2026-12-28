"""Módulo 10 · Ranking: el algoritmo que amplifica."""
from base import ex, quiz, lesson, ticket

MODULE = {
    "title": "Ranking: el algoritmo que amplifica",
    "question": "¿Quién decide qué ves primero?",
    "principle": "Lo que optimizas, lo produces.",
    "learn": ["Puntaje ponderado", "MSI", "Hiperactivos", "Retroalimentación", "Ley de Goodhart"],
    "summary": [
        "Un feed ordena por una suma: probabilidad de cada acción por el valor que la empresa le asigna.",
        "Cambiar un peso cambia al ganador sin tocar una palabra del contenido.",
        "Una suma simple le da el control a los más activos; la raíz cuadrada reparte mejor el voto.",
        "Los autores aprenden qué premia el ranking. Por eso una métrica usada como objetivo deja de medir lo que medía.",
    ],
    "lessons": [
        lesson("Un feed es una suma con pesos", 30, [
            ("El problema: cientos de posts, pocos lugares", """
             Cada vez que abres la app hay cientos de posts posibles y espacio para unos pocos. Hay que ordenarlos. Para cada post, varios modelos predicen qué harás: `P(like)`, `P(comentar)`, `P(compartir)`. Son probabilidades, como las del módulo 7.

             Luego viene la parte que **no** es ciencia: alguien decide cuánto vale cada acción. `puntaje = 1 × P(like) + 15 × P(comentar) + 30 × P(compartir)`. Se ordena de mayor a menor, y ese es tu feed."""),
            ("Los pesos son una opinión", """
             ¿Por qué un comentario valdría 15 likes? Ningún dato lo dice solo. Un comentario puede ser una felicitación o una pelea. **Los clasificadores detectan el daño; los pesos deciden cuánta gente lo ve.**"""),
            ("MSI", """
             En 2018 Facebook adoptó *Meaningful Social Interactions* (MSI, interacciones sociales significativas): contar interacciones recíprocas entre personas. Los pesos combinaban cuánto motiva cada interacción a volver a publicar, qué dice la gente que es significativo y qué incentivos convenía crear. Un comentario valía unas 15 veces un like."""),
        ], [
            ex("m10-e1", "Escribe la función de ranking y ordena los mismos tres posts con distintos pesos.",
               """
               feed = {
                   'foto familiar':    {'like': 0.080, 'comentar': 0.004, 'compartir': 0.001, 'vale_tiempo': 0.60},
                   'noticia local':    {'like': 0.030, 'comentar': 0.003, 'compartir': 0.004, 'vale_tiempo': 0.55},
                   'rumor indignante': {'like': 0.020, 'comentar': 0.012, 'compartir': 0.015, 'vale_tiempo': 0.20},
               }

               def puntaje(probs, pesos):
                   return ⟦sum(peso * probs[accion] for accion, peso in pesos.items())⟧

               def ordenar(pesos):
                   orden = ⟦sorted(feed, key=lambda post: puntaje(feed[post], pesos), reverse=True)⟧
                   return ' > '.join(orden)

               print('solo likes:    ', ordenar({'like': 1}))
               print('de la película:', ordenar({'like': 1, 'comentar': 15, 'compartir': 30}))
               print('con encuesta:  ', ordenar({'like': 1, 'comentar': 15, 'compartir': 30, 'vale_tiempo': 2}))
               """,
               "El puntaje es una suma de peso × probabilidad para cada acción de la lista de pesos.",
               "Para ordenar, la clave es el puntaje de cada post y el orden es descendente.",
               "sum(peso * probs[accion] for accion, peso in pesos.items())   y   sorted(feed, key=lambda post: puntaje(feed[post], pesos), reverse=True)"),
            ex("m10-e2", "¿Desde qué peso de 'vale mi tiempo' la noticia local le gana al rumor? Despéjalo: iguala los dos puntajes.",
               """
               pesos = {'like': 1, 'comentar': 15, 'compartir': 30}
               noticia = {'like': 0.030, 'comentar': 0.003, 'compartir': 0.004, 'vale_tiempo': 0.55}
               rumor   = {'like': 0.020, 'comentar': 0.012, 'compartir': 0.015, 'vale_tiempo': 0.20}

               base = lambda post: sum(p * post[a] for a, p in pesos.items())
               ventaja_rumor = ⟦base(rumor) - base(noticia)⟧
               ventaja_encuesta = ⟦noticia['vale_tiempo'] - rumor['vale_tiempo']⟧
               peso = ⟦ventaja_rumor / ventaja_encuesta⟧
               print(f'el rumor lleva {ventaja_rumor:.3f} puntos de ventaja')
               print(f'peso de equilibrio: {peso:.2f}')
               """,
               "base(noticia) + w × 0.55 = base(rumor) + w × 0.20. Despeja w.",
               "w × (0.55 - 0.20) = base(rumor) - base(noticia).",
               "ventaja_rumor = base(rumor) - base(noticia); ventaja_encuesta = noticia['vale_tiempo'] - rumor['vale_tiempo']; peso = ventaja_rumor / ventaja_encuesta"),
            quiz("m10-q1", "El rumor sube al primer lugar cuando se agregan pesos para comentar y compartir. ¿Quién eligió mostrar el rumor?",
                 ["Quien fijó los pesos, aunque nadie haya decidido nada sobre ese post",
                  "Nadie: el algoritmo es neutral y solo ordena números",
                  "El autor del rumor",
                  "El modelo que predijo la probabilidad de like"],
                 "Los modelos solo predijeron lo que haría la gente. El orden final sale de cuánto vale cada acción, y eso lo decidió una persona o un comité. Que sea indirecto no lo vuelve neutral."),
        ], real=("La intuición detrás de un peso",
                 "En los documentos sobre MSI, el autor reconoce que una de las reglas se apoyó más en la intuición que en la investigación. El peso del emoji 'me enoja' bajó de 5 puntos a 1,5 y luego a 0; al llegar a cero, los usuarios recibieron menos desinformación, según los científicos de datos de la empresa.", ["D6", "D8", "11", "12"])),
        lesson("¿Quién tiene el voto?", 25, [
            ("La suma escucha al que más grita", """
             Si cada interacción suma 1, quien hace 200 comentarios al día vota 200 veces y quien hace uno vota una. Tu módulo 1 ya lo anticipó: la actividad tiene **cola larga**, y una suma simple le entrega el feed a la cola."""),
            ("La raíz cuadrada", """
             Aplica la raíz a lo que aporta **cada persona** antes de sumar. 100 interacciones de una persona pasan a valer 10; una interacción de 100 personas sigue valiendo 100. Premia la **amplitud** (cuánta gente distinta) sobre la **intensidad** (cuánto insiste cada una)."""),
        ], [
            ex("m10-e3", "Simula la actividad de 10.000 usuarios con cola larga. ¿Qué parte de las interacciones viene del 20 % más activo? ¿Y después de aplicar la raíz por persona?",
               """
               import numpy as np
               rng = np.random.default_rng(12)
               actividad = rng.lognormal(1.0, 1.5, 10_000)

               def parte_del_top20(x):
                   orden = ⟦np.sort(x)[::-1]⟧
                   return ⟦orden[:len(x) // 5].sum() / x.sum()⟧

               con_raiz = ⟦np.sqrt(actividad)⟧
               print(f'suma simple:   el 20 % más activo pesa {parte_del_top20(actividad):.0%}')
               print(f'raíz cuadrada: el 20 % más activo pesa {parte_del_top20(con_raiz):.0%}')
               """,
               "Ordena de mayor a menor y suma la primera quinta parte.",
               "np.sort ordena ascendente; [::-1] lo invierte. El 20 % son len(x) // 5 usuarios.",
               "orden = np.sort(x)[::-1]; return orden[:len(x) // 5].sum() / x.sum(); con_raiz = np.sqrt(actividad)"),
            ex("m10-e4", "Dos posts: A tiene 10 interacciones de 1 sola persona; B tiene 1 interacción de cada una de 9 personas. Puntúalos con suma simple y con raíz por persona.",
               """
               A, B = [10], [1] * 9        # interacciones por persona

               def simple(personas):
                   return ⟦sum(personas)⟧

               def con_raiz(personas):
                   return ⟦sum(x ** 0.5 for x in personas)⟧

               for nombre, f in [('suma simple', simple), ('raíz por persona', con_raiz)]:
                   print(f'{nombre}: A = {f(A):.1f}, B = {f(B):.1f} -> gana {"A" if f(A) > f(B) else "B"}')
               """,
               "La raíz se aplica a cada persona y DESPUÉS se suma.",
               "x ** 0.5 es la raíz cuadrada.",
               "return sum(personas)   y   return sum(x ** 0.5 for x in personas)"),
        ], real=("Una propuesta que no pasó",
                 "En los comentarios del documento D8, un empleado advirtió que cerca del 80 % de MSI venía del 20 % de los usuarios y propuso la raíz cuadrada para no favorecer a los hiperactivos. La respuesta fue que era una decisión de la dirección y que añadía complejidad.", ["D8"])),
        lesson("Lo que optimizas, lo produces", 30, [
            ("El lazo", """
             El ranking premia algo. Los autores notan qué funciona y publican más de eso. El modelo se reentrena con lo nuevo. El ranking lo premia otra vez. Es un **lazo de retroalimentación**, y convierte una ventaja pequeña en dominio total."""),
            ("La ley de Goodhart", """
             "Cuando una medida se vuelve un objetivo, deja de ser una buena medida." Los comentarios *indicaban* conversación valiosa mientras nadie los perseguía. Cuando valen 15 puntos, la gente aprende a provocarlos: preguntas trampa, peleas, "comenta SÍ si amas a tu mamá".

             La métrica sube. Lo que representaba, no necesariamente."""),
        ], [
            ex("m10-e5", "Simula el lazo: en cada ronda la exposición depende de la mezcla por el puntaje, y los autores mueven su producción hacia lo que tuvo exposición.",
               """
               def simular(peso_compartir, rondas=12, aprendizaje=0.5):
                   like      = {'calmado': 0.050, 'indignante': 0.020}
                   compartir = {'calmado': 0.002, 'indignante': 0.010}
                   mezcla = {'calmado': 0.90, 'indignante': 0.10}
                   for _ in range(rondas):
                       bruto = {t: ⟦mezcla[t] * (like[t] + peso_compartir * compartir[t])⟧ for t in mezcla}
                       total = sum(bruto.values())
                       expuesto = {t: ⟦bruto[t] / total⟧ for t in mezcla}
                       mezcla = {t: ⟦(1 - aprendizaje) * mezcla[t] + aprendizaje * expuesto[t]⟧ for t in mezcla}
                   return mezcla['indignante']

               for w in [1, 5, 30]:
                   print(f'compartir vale {w:>2} likes: lo indignante pasa de 10% a {simular(w):.0%}')
               """,
               "La exposición bruta es cuánto hay de cada tipo por su puntaje.",
               "Normaliza para que sume 1. Luego la mezcla nueva es un promedio entre la actual y lo expuesto.",
               "mezcla[t] * (like[t] + peso_compartir * compartir[t]); bruto[t] / total; (1 - aprendizaje) * mezcla[t] + aprendizaje * expuesto[t]", xp=25),
            ex("m10-e6", "Busca la penalización que estabiliza el sistema: con compartir = 30, ¿por cuánto hay que multiplicar el puntaje de lo indignante para que se quede en 10 %?",
               """
               puntaje_calmado    = 0.050 + 30 * 0.002
               puntaje_indignante = 0.020 + 30 * 0.010

               # La mezcla no cambia cuando los dos tipos tienen el mismo puntaje efectivo.
               equilibrio = ⟦puntaje_calmado / puntaje_indignante⟧

               def tras(rondas, factor):
                   x = 0.10
                   for _ in range(rondas):
                       ind = x * puntaje_indignante * factor
                       expuesto = ⟦ind / (ind + (1 - x) * puntaje_calmado)⟧
                       x = 0.5 * x + 0.5 * expuesto
                   return x

               print(f'factor de equilibrio: {equilibrio:.3f}')
               for f in [1.0, 0.5, equilibrio, 0.2]:
                   print(f'factor {f:.2f}: 12 rondas después hay {tras(12, f):.0%} de indignante')
               """,
               "Si los dos puntajes efectivos son iguales, nadie gana terreno.",
               "puntaje_indignante × factor = puntaje_calmado. La exposición es la parte indignante entre el total.",
               "equilibrio = puntaje_calmado / puntaje_indignante; expuesto = ind / (ind + (1 - x) * puntaje_calmado)", xp=25),
            quiz("m10-q2", "Tras lanzar MSI, los comentarios entre usuarios subieron 7,9 %, pero la encuesta de qué tan significativas fueron las interacciones no mostró diferencias. ¿Qué describe mejor ese resultado?",
                 ["Es lo que advierte Goodhart: la métrica creció y lo que debía representar, hasta donde se pudo medir, apenas se movió",
                  "El experimento falló y hay que descartarlo, porque dos medidas del mismo cambio nunca deberían contradecirse",
                  "Las encuestas nunca sirven",
                  "Los usuarios mintieron"],
                 "La actividad subió de verdad. Lo que no se probó es que fuera más valiosa. Por eso un objetivo necesita una segunda medida independiente que lo vigile."),
        ], real=("Qué logró MSI en 2018",
                 "Contra un grupo que conservó el ranking anterior: reshares +13,0 % y comentarios entre usuarios +7,9 % en el mundo; usuarios activos diarios +0,14 %; ingresos +1,8 %; tiempo total en la app -0,5 %. La encuesta sobre interacciones significativas no mostró diferencias. El autor advierte que esa encuesta se hizo antes de incluir la cercanía entre amigos.", ["D7"])),
    ],
    "scenario": ticket("m10-s1", "Subamos el peso de compartir", "Marco Peralta", "propuesta de producto",
        "Quiero subir el peso de compartir de 5 a 20 para que la gente interactúe más. Antes de aprobarlo, Integridad pide ver qué pasa con el contenido marcado como riesgoso en los tres primeros lugares del feed. Tengo seis posts de prueba.",
        ["Los tres primeros con el peso actual y con el nuevo", "Cuántos de esos tres son riesgosos", "Interacción esperada de esos tres en ambos casos"],
        "Completa el ranking y las dos medidas: la que Marco quiere y la que la vigila.",
        """
        posts = [  # (nombre, P(like), P(compartir), riesgoso)
            ('receta de mote', 0.09, 0.002, False), ('cierre de vía', 0.04, 0.006, False),
            ('rumor de saqueo', 0.03, 0.014, True), ('gol de la fecha', 0.08, 0.003, False),
            ('cura milagrosa', 0.02, 0.012, True), ('feria del libro', 0.05, 0.002, False)]

        def top3(peso):
            return ⟦sorted(posts, key=lambda p: p[1] + peso * p[2], reverse=True)[:3]⟧

        for peso in [5, 20]:
            top = top3(peso)
            riesgo = ⟦sum(p[3] for p in top)⟧
            interaccion = ⟦sum(p[1] + p[2] for p in top)⟧
            print(f'peso {peso}: {[p[0] for p in top]}')
            print(f'  riesgosos: {riesgo} de 3 | interacción esperada: {interaccion:.3f}')
        """,
        "El puntaje de un post es P(like) + peso × P(compartir).",
        "p[3] es True o False: sumarlos cuenta los riesgosos. La interacción esperada suma las dos probabilidades SIN pesos.",
        "sorted(posts, key=lambda p: p[1] + peso * p[2], reverse=True)[:3]; sum(p[3] for p in top); sum(p[1] + p[2] for p in top)"),
    "exit": {
        "prompt": "Propón una alternativa a MSI: escribe su fórmula y explica cómo la manipularía alguien que quiera ganar alcance.",
        "model": "Ejemplo: puntaje = raíz del número de personas DISTINTAS que interactuaron × proporción que respondió 'valió mi tiempo' en una encuesta al azar. Ataque: redes de cuentas falsas que simulan personas distintas, o páginas amables que un día cambian a vender algo. Una buena respuesta admite que toda métrica se puede manipular y propone vigilarla con una segunda medida que no se optimice.",
    },
}
