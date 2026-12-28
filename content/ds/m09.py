"""Módulo 9 · Listas estables: Bayes empírico e histéresis."""
from base import ex, quiz, lesson, ticket

MODULE = {
    "title": "Listas estables: Bayes empírico e histéresis",
    "question": "¿Por qué la lista de hoy no se parece a la de ayer?",
    "principle": "Una proporción observada es una muestra.",
    "learn": ["Shrinkage", "Bayes empírico", "Rotación", "Histéresis"],
    "summary": [
        "Un grupo con pocos datos se juzga mejor acercándolo al promedio de los demás: eso es shrinkage.",
        "La fuerza del acercamiento se aprende de los datos: si los grupos difieren mucho entre sí, se acerca poco.",
        "Ninguna regla gana en todo: el piso de Wilson casi no acusa en falso; la tasa cruda deja escapar menos.",
        "Una lista con un solo umbral parpadea por ruido. Un umbral para entrar y otro más bajo para salir la calma.",
    ],
    "lessons": [
        lesson("Pedir prestada información a los demás", 30, [
            ("Tres goles en un partido", """
             Un delantero mete 3 goles en su primer partido. ¿Dirías que su promedio es de 3 goles por partido? No: sabes que **casi nadie** pasa de uno, y ajustas. Usaste lo que sabes del conjunto para interpretar un dato escaso.

             Hazlo con los grupos. Si la mayoría ronda el 20 %, un grupo con 3 de 5 seguramente no está en 60 %."""),
            ("Posts imaginarios", """
             La cuenta es sorprendentemente simple. Regálale a cada grupo unos **posts imaginarios** que se comportan como el promedio: `ajustada = (k + media × fuerza) / (n + fuerza)`.

             Con `fuerza = 20` y media de 20 %, sumas 20 posts imaginarios con 4 de riesgo. Un grupo de 5 posts queda casi en el promedio. Uno de 2.000 ni se entera. Este acercamiento se llama **shrinkage**."""),
            ("¿Cuánta fuerza? Que lo digan los datos", """
             Las tasas observadas varían por dos razones: los grupos **son** distintos y cada tasa trae **ruido** de muestreo. El ruido se puede calcular: `media × (1 - media) / n`. Réstalo a la varianza total y queda la variación real.

             Si queda mucha, los grupos difieren de verdad: poca fuerza. Si no queda casi nada, casi todo era ruido: mucha fuerza. Como el "conocimiento previo" sale de los propios datos, se llama **Bayes empírico**."""),
        ], [
            ex("m09-e1", "Aplica shrinkage con una fuerza dada y observa a quién mueve más.",
               """
               media, fuerza = 0.20, 20

               def ajustar(k, n):
                   return ⟦(k + media * fuerza) / (n + fuerza)⟧

               for k, n in [(3, 5), (12, 20), (120, 200), (1_200, 2_000), (0, 4)]:
                   print(f'{k:>4}/{n:<5} cruda {k / n:.0%} -> ajustada {ajustar(k, n):.0%}')
               """,
               "Suma posts imaginarios arriba y abajo de la división.",
               "Arriba van los imaginarios de riesgo (media × fuerza); abajo, todos los imaginarios (fuerza).",
               "return (k + media * fuerza) / (n + fuerza)"),
            ex("m09-e2", "Aprende la fuerza de los datos: resta el ruido de muestreo a la varianza observada y conviértela en posts imaginarios.",
               """
               import numpy as np
               rng = np.random.default_rng(5)
               real = rng.beta(4, 16, 252)                # nadie ve esto en la vida real
               n = rng.integers(8, 300, 252)
               k = rng.binomial(n, real)
               cruda = k / n

               m, v = cruda.mean(), cruda.var()
               ruido = ⟦np.mean(m * (1 - m) / n)⟧
               v_real = ⟦max(v - ruido, 1e-6)⟧
               fuerza = m * (1 - m) / v_real - 1
               ajustada = ⟦(k + m * fuerza) / (n + fuerza)⟧

               print(f'media {m:.1%}, fuerza {fuerza:.0f} posts imaginarios')
               print(f'error típico de la cruda:    {np.abs(cruda - real).mean():.2%}')
               print(f'error típico de la ajustada: {np.abs(ajustada - real).mean():.2%}')
               """,
               "El ruido promedio es la varianza de una proporción, m(1-m)/n, promediada entre grupos.",
               "Lo que queda al restar es la variación real; el max evita un número negativo o cero.",
               "ruido = np.mean(m * (1 - m) / n); v_real = max(v - ruido, 1e-6); ajustada = (k + m * fuerza) / (n + fuerza)", xp=30),
            quiz("m09-q1", "¿A qué grupo mueve más el shrinkage?",
                 ["Al que tiene pocos posts y una tasa lejos del promedio",
                  "Al que tiene muchos posts y una tasa lejos del promedio",
                  "A todos por igual",
                  "Al que está justo en el promedio"],
                 "Con pocos datos pesan más los posts imaginarios; lejos del promedio hay más hacia dónde moverse. El grupo grande ya ganó el derecho a ser distinto."),
        ]),
        lesson("¿Qué regla para qué acción?", 25, [
            ("Tres reglas, un mismo umbral", """
             "Supera el 30 %" puede medirse con la **tasa cruda**, con la **ajustada** o con el **piso de Wilson**. Son cada vez más exigentes: acusan menos en falso y dejan escapar más.

             Es la tensión entre precisión y recall otra vez, ahora con grupos en lugar de posts."""),
            ("Vuelve al módulo 6", """
             No preguntes "¿cuál es la mejor?", sino "¿qué voy a hacer con la lista?". Para **cerrar** un grupo, una acusación falsa es gravísima: usa el piso. Para decidir **cuáles revisar a mano**, omitir es peor: la tasa cruda sirve y el humano filtra después."""),
        ], [
            ex("m09-e3", "Compara las tres reglas contra la verdad (que aquí sí conoces) y mide precisión y recall de cada una.",
               """
               import numpy as np
               rng = np.random.default_rng(5)
               real = rng.beta(4, 16, 252)
               n = rng.integers(8, 300, 252)
               k = rng.binomial(n, real)
               cruda = k / n
               m, v = cruda.mean(), cruda.var()
               fuerza = m * (1 - m) / (v - np.mean(m * (1 - m) / n)) - 1
               ajustada = (k + m * fuerza) / (n + fuerza)
               z = 1.96
               piso = (cruda + z**2 / (2*n) - z * np.sqrt(cruda*(1-cruda)/n + z**2 / (4*n**2))) / (1 + z**2 / n)

               supera = real >= 0.30
               print('grupos que de verdad superan el 30 %:', supera.sum())
               for nombre, x in [('cruda', cruda), ('ajustada', ajustada), ('piso', piso)]:
                   marca = ⟦x >= 0.30⟧
                   prec = ⟦supera[marca].mean()⟧
                   rec = ⟦marca[supera].mean()⟧
                   print(f'{nombre:9s} marca {marca.sum():>2}: precisión {prec:.0%}, recall {rec:.0%}')
               """,
               "La marca de cada regla es una comparación con el mismo corte.",
               "Precisión: entre los marcados, cuántos superan de verdad. Recall: entre los que superan, cuántos se marcaron.",
               "marca = x >= 0.30; prec = supera[marca].mean(); rec = marca[supera].mean()", xp=25),
            quiz("m09-q2", "Vas a enviar los grupos marcados a una cola donde una persona los revisa con calma antes de cualquier sanción. ¿Qué regla eliges?",
                 ["La tasa cruda: atrapa más y la persona corrige las falsas alarmas",
                  "El piso de Wilson, porque su precisión es la más alta de las tres",
                  "La que marque menos grupos",
                  "Cualquiera: el umbral es el mismo"],
                 "El costo de una falsa alarma aquí es media hora de revisión; el de omitir, un grupo dañino que nadie mira. Con una sanción automática la respuesta sería la contraria."),
        ]),
        lesson("La lista que parpadea", 30, [
            ("Rotación sin que nada cambie", """
             Un grupo con tasa real de 30 % y pocos posts por día verá su medición bailar: 28 %, 31 %, 29 %, 33 %. Con un solo umbral en 30 %, entra y sale de la lista cada mañana **sin haber cambiado en nada**.

             La **rotación** mide eso: de los marcados hoy, ¿qué parte deja de estarlo mañana?"""),
            ("El termostato", """
             Un termostato que encendiera y apagara la calefacción justo a 20 grados haría clic cada segundo. Por eso enciende a 19 y apaga a 21. Eso es **histéresis**: un umbral para **entrar** y otro distinto para **salir**. Entre los dos, se queda como estaba.

             La otra defensa es una ventana más larga (28 días en vez de 7). Calma más, pero tardas semanas en ver un cambio real."""),
        ], [
            ex("m09-e4", "Mide la rotación entre dos días y luego aplica histéresis a la historia de un grupo: entra con 30 % o más, sale solo si baja de 22 %.",
               """
               def rotacion(hoy, manana):
                   return ⟦len(hoy - manana) / len(hoy)⟧

               print(f"rotación: {rotacion({'a', 'b', 'c', 'd'}, {'a', 'c', 'e'}):.0%}")

               serie = [0.28, 0.31, 0.29, 0.33, 0.27, 0.30, 0.24, 0.21, 0.26, 0.29]
               un_umbral = [x >= 0.30 for x in serie]

               dentro, historia = False, []
               for x in serie:
                   ⟦if dentro:
                       dentro = x >= 0.22
                   else:
                       dentro = x >= 0.30⟧
                   historia.append(dentro)

               dibujo = lambda estados: ''.join('█' if e else '·' for e in estados)
               print('un umbral:  ', dibujo(un_umbral))
               print('histéresis: ', dibujo(historia))
               """,
               "Resta de conjuntos: hoy - manana son los que estaban y ya no están.",
               "La pregunta depende del estado: si ya está dentro, compara con 0.22; si está fuera, con 0.30.",
               "if dentro: dentro = x >= 0.22   else: dentro = x >= 0.30"),
            ex("m09-e5", "Simula 4.000 grupos durante 90 días. NINGUNO cambia de comportamiento. Mide la rotación diaria con ventana de 7 días, con ventana de 28 y con histéresis.",
               """
               import numpy as np
               rng = np.random.default_rng(9)
               G, DIAS = 4_000, 90
               tasa = rng.beta(2, 5, G)                       # fija para siempre
               posts = rng.poisson(rng.lognormal(1.5, 0.8, G)[:, None], (G, DIAS))
               riesgo = rng.binomial(posts, tasa[:, None])

               def movil(v):
                   suma = lambda x: np.cumsum(np.pad(x, ((0, 0), (1, 0))), axis=1)
                   a, b = suma(riesgo), suma(posts)
                   return (a[:, v:] - a[:, :-v]) / np.maximum(b[:, v:] - b[:, :-v], 1)

               def rotacion(marca):
                   hoy, manana = marca[:, :-1], marca[:, 1:]
                   return ⟦(hoy & ~manana).sum() / hoy.sum()⟧

               def histeresis(x, entra=0.30, sale=0.22):
                   estado = x[:, 0] >= entra
                   salida = [estado]
                   for d in range(1, x.shape[1]):
                       estado = ⟦np.where(estado, x[:, d] >= sale, x[:, d] >= entra)⟧
                       salida.append(estado)
                   return np.stack(salida, axis=1)

               x7, x28 = movil(7), movil(28)
               print(f'7 días, un umbral:        {rotacion(x7 >= 0.30):.1%}')
               print(f'28 días, un umbral:       {rotacion(x28 >= 0.30):.1%}')
               print(f'7 días, sale bajo 22 %:   {rotacion(histeresis(x7)):.1%}')
               print(f'7 días, sale bajo 28 %:   {rotacion(histeresis(x7, sale=0.28)):.1%}')
               """,
               "Los que salen: estaban hoy y no están mañana.",
               "np.where(estado, regla_para_salir, regla_para_entrar) aplica una regla distinta a cada grupo.",
               "(hoy & ~manana).sum() / hoy.sum()   y   np.where(estado, x[:, d] >= sale, x[:, d] >= entra)", xp=30),
            quiz("m09-q3", "Un equipo prohíbe recomendar los grupos de la lista, pero la lista se copia a otro sistema con hasta 48 horas de retraso. ¿Qué efecto tiene una rotación de 12 % diario?",
                 ["Cada día hay grupos recién marcados que se siguen recomendando hasta que la copia se actualiza",
                  "Ninguno, porque a la larga la lista tiene más o menos los mismos grupos",
                  "Los grupos marcados se borran dos veces",
                  "La precisión del clasificador baja 12 %"],
                 "Rotación y retraso se combinan. Un grupo que entra y sale pasa mucho tiempo en la ventana ciega. Es lo que ocurrió en el caso real de esta lección."),
        ], real=("Los grupos cívicos que se siguieron recomendando",
                 "Facebook anunció que no recomendaría grupos cívicos antes de las elecciones de 2020 y los siguió recomendando. El clasificador usaba el contenido de los últimos 7 días, cada día cambiaba cerca del 12 % de los grupos marcados y las listas se guardaban hasta 48 horas. Casi el 90 % de las impresiones indebidas vino de esos grupos que entraban y salían.", ["D3"])),
    ],
    "scenario": ticket("m09-s1", "La lista que cambia cada mañana", "Tomás Vera", "incidente",
        "Los administradores se quejan: un día no los recomendamos, al siguiente sí. Tengo la tasa de 7 días de cinco grupos durante 8 días. ¿Cuántas veces cambia de estado cada uno hoy y cuántas cambiaría con histéresis (entra en 30 %, sale por debajo de 24 %)?",
        ["Cambios de estado por grupo, antes y después", "Total de cambios antes y después", "Un grupo que llega al 30 % siempre entra"],
        "Completa la función que cuenta cambios y la que aplica histéresis.",
        """
        tasas = {
            'Cuenca Opina': [0.31, 0.29, 0.32, 0.28, 0.30, 0.27, 0.31, 0.29],
            'Política YA':  [0.41, 0.43, 0.40, 0.44, 0.42, 0.41, 0.45, 0.43],
            'Memes':        [0.12, 0.10, 0.14, 0.11, 0.13, 0.12, 0.10, 0.11],
            'Alerta Total': [0.27, 0.30, 0.26, 0.31, 0.25, 0.22, 0.20, 0.19],
            'Vecinos':      [0.29, 0.28, 0.31, 0.29, 0.30, 0.28, 0.29, 0.31],
        }

        def cambios(estados):
            return ⟦sum(a != b for a, b in zip(estados, estados[1:]))⟧

        def con_histeresis(serie, entra=0.30, sale=0.24):
            dentro, estados = False, []
            for x in serie:
                dentro = ⟦x >= (sale if dentro else entra)⟧
                estados.append(dentro)
            return estados

        antes = despues = 0
        for g, serie in tasas.items():
            a, d = cambios([x >= 0.30 for x in serie]), cambios(con_histeresis(serie))
            antes, despues = antes + a, despues + d
            print(f'{g:13s} {a} -> {d}')
        print(f'cambios de estado: {antes} -> {despues}')
        """,
        "Un cambio ocurre cuando dos días seguidos tienen estados distintos.",
        "zip(estados, estados[1:]) empareja cada día con el siguiente. El umbral a usar depende de si ya está dentro.",
        "sum(a != b for a, b in zip(estados, estados[1:]))   y   x >= (sale if dentro else entra)"),
    "exit": {
        "prompt": "Tienes que elegir entre ventana de 28 días e histéresis con 7 días. ¿Qué pierdes con cada una? ¿Cuál usarías a tres semanas de una elección?",
        "model": "La ventana de 28 días suaviza, pero tarda semanas en notar que un grupo cambió: si se radicaliza hoy, lo ves tarde. La histéresis reacciona rápido al entrar y tarda en soltar: mantiene un tiempo en la lista a un grupo que ya mejoró. A tres semanas de una elección elegiría histéresis con 7 días, porque el costo de no ver un cambio es alto, y ofrecería una vía de apelación para los que mejoraron.",
    },
}
