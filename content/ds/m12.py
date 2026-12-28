"""Módulo 12 · Proyecto integrador."""
from base import ex, quiz, lesson, ticket

MODULE = {
    "title": "Proyecto: el análisis de Frances, defendible",
    "question": "¿Puedes sostener tu lista frente a alguien que quiere tumbarla?",
    "learn": ["Pipeline completo", "Separar por grupo", "Análisis de sensibilidad", "Escribir para un directivo"],
    "summary": [
        "Un análisis defendible encadena todo: señales, umbral por precisión, dos o más señales, tasa por grupo, intervalo y sensibilidad.",
        "Tres repartos por grupo: uno para entrenar, otro para fijar umbrales y otro para concluir.",
        "La sensibilidad al corte se muestra primero, no en un anexo.",
        "Un directivo necesita una página: qué encontraste, a quién marcas por error, cuánto depende del corte y qué recomiendas.",
    ],
    "lessons": [
        lesson("Armar el pipeline por piezas", 40, [
            ("Tres montones, no dos", """
             En el módulo 7 separaste en entrenamiento y prueba. Aquí hay una decisión más: el **umbral**. Si lo eliges mirando los datos con los que luego concluyes, vuelves a hacer trampa. Por eso hay tres montones: **entreno** (aprende pesos), **ajuste** (elige umbrales) y **final** (se mira una sola vez).

             Y se reparten **grupos completos**, porque vas a concluir sobre grupos."""),
            ("El orden de las piezas", """
             Post → una probabilidad por señal → un umbral P80 por señal → sí o no por señal → ¿activa dos o más? → proporción por grupo → intervalo → lista. Cada flecha es algo que ya hiciste. Si algo sale raro, se depura flecha por flecha."""),
        ], [
            ex("m12-e1", "Reparte los grupos en 40 % entreno, 20 % ajuste y 40 % final, y comprueba que ningún grupo está en dos montones.",
               """
               import random
               random.seed(0)
               posts = [(g, i) for g in range(50) for i in range(random.randint(5, 40))]   # (grupo, post)

               grupos = sorted({g for g, _ in posts})
               random.shuffle(grupos)
               a, b = int(len(grupos) * 0.4), int(len(grupos) * 0.6)
               entreno = set(⟦grupos[:a]⟧)
               ajuste = set(⟦grupos[a:b]⟧)
               final = set(⟦grupos[b:]⟧)

               for nombre, gs in [('entreno', entreno), ('ajuste', ajuste), ('final', final)]:
                   n_posts = ⟦sum(g in gs for g, _ in posts)⟧
                   print(f'{nombre}: {len(gs)} grupos, {n_posts} posts')
               print('grupos repetidos:', len(entreno & ajuste) + len(entreno & final) + len(ajuste & final))
               """,
               "Ya están barajados: basta cortar la lista en a y en b.",
               "Para contar los posts de una parte, suma True por cada post cuyo grupo está en el conjunto.",
               "grupos[:a], grupos[a:b], grupos[b:]   y   sum(g in gs for g, _ in posts)"),
            ex("m12-e2", "Con las probabilidades de tres señales y su umbral, marca los posts que activan dos o más y resume por grupo. Compara con exigir solo una señal.",
               """
               import numpy as np
               import pandas as pd
               rng = np.random.default_rng(21)
               n = 1_200
               grupo = rng.integers(0, 6, n)
               fondo = np.array([0.05, 0.10, 0.20, 0.35, 0.50, 0.15])[grupo]
               prob = np.clip(rng.normal(fondo[:, None] + 0.2, 0.25, (n, 3)), 0, 1)
               umbrales = np.array([0.55, 0.60, 0.50])

               activas = ⟦(prob >= umbrales).sum(axis=1)⟧
               df = pd.DataFrame({'grupo': grupo, 'una': activas >= 1, 'dos': ⟦activas >= 2⟧})
               t = ⟦df.groupby('grupo')[['una', 'dos']].mean()⟧
               print(t.round(2).to_string())
               print('cruzan 30 % con una señal:', (t['una'] >= 0.30).sum(), '| con dos:', (t['dos'] >= 0.30).sum())
               """,
               "prob >= umbrales compara cada columna con su umbral. Suma por fila para contar señales activas.",
               "axis=1 suma a lo ancho. El promedio de una columna de True y False por grupo es la tasa.",
               "(prob >= umbrales).sum(axis=1); activas >= 2; df.groupby('grupo')[['una', 'dos']].mean()", xp=25),
        ]),
        lesson("Atacar tu propia lista", 30, [
            ("Análisis de sensibilidad", """
             ¿Por qué 30 % y no 25 %? En la película no se explica. No siempre hay un buen motivo, pero siempre puedes mostrar **cuánto importa**: recalcula la lista con varios cortes. Si casi no cambia, el corte es un detalle. Si se parte a la mitad, el corte **es** la conclusión y hay que decirlo."""),
            ("Los supuestos, uno por uno", """
             Haz lo mismo con cada decisión: número mínimo de señales, posts mínimos por grupo, precisión objetivo. Mueve una a la vez y anota el efecto. Los grupos que **sobreviven a todas** las variantes son los que puedes defender."""),
        ], [
            ex("m12-e3", "Calcula cuántos grupos quedan en la lista para cada corte, por tasa y por piso de Wilson.",
               """
               def piso(k, n, z=1.96):
                   p, base = k / n, 1 + z**2 / n
                   return ((p + z**2 / (2 * n)) - z * (p * (1 - p) / n + z**2 / (4 * n**2)) ** 0.5) / base

               grupos = [(135, 174), (137, 197), (40, 114), (48, 137), (30, 115), (9, 25), (22, 70), (60, 190), (15, 48), (12, 90)]
               for corte in [0.20, 0.25, 0.30, 0.35, 0.40]:
                   por_tasa = ⟦sum(k / n >= corte for k, n in grupos)⟧
                   por_piso = ⟦sum(piso(k, n) >= corte for k, n in grupos)⟧
                   print(f'corte {corte:.0%}: {por_tasa} por tasa, {por_piso} con seguridad')
               """,
               "Es un conteo con condición, una vez para cada medida.",
               "sum(condición for k, n in grupos).",
               "sum(k / n >= corte for k, n in grupos)   y   sum(piso(k, n) >= corte for k, n in grupos)"),
            ex("m12-e4", "Encuentra los grupos robustos: los que aparecen en la lista bajo TODAS las variantes, y los frágiles, que aparecen solo en algunas.",
               """
               variantes = {
                   'corte 25 %, 2 señales': {'Cuenca Opina', 'Alerta Total', 'Política YA', 'Vecinos'},
                   'corte 30 %, 2 señales': {'Cuenca Opina', 'Alerta Total', 'Política YA'},
                   'corte 35 %, 2 señales': {'Cuenca Opina', 'Alerta Total'},
                   'corte 30 %, mínimo 50 posts': {'Cuenca Opina', 'Política YA', 'Alerta Total'},
               }
               listas = list(variantes.values())
               robustos = ⟦set.intersection(*listas)⟧
               todos = ⟦set.union(*listas)⟧
               print('robustos:', sorted(robustos))
               for g in sorted(todos - robustos):
                   print(f'frágil: {g}, aparece en {sum(g in l for l in listas)} de {len(listas)}')
               """,
               "Robusto significa estar en todas: una intersección de conjuntos.",
               "set.intersection y set.union aceptan varios conjuntos; el asterisco reparte la lista.",
               "robustos = set.intersection(*listas); todos = set.union(*listas)"),
            quiz("m12-q1", "Tu lista tiene 39 grupos con corte de 30 % y 24 con corte de 40 %. ¿Dónde va ese dato?",
                 ["En la primera página: quien decide debe saber que la lista depende mucho del corte",
                  "En un anexo técnico, para no distraer del mensaje principal de la presentación",
                  "En ninguna parte, porque debilita el mensaje",
                  "Solo si alguien pregunta"],
                 "Si no lo dices tú, lo dirá quien quiera desacreditarte, y entonces parecerá que lo escondiste. Mostrarlo primero te da autoridad."),
        ]),
        lesson("Qué hay de real y cómo contarlo", 30, [
            ("La película contra las fuentes", """
             Aplica tu método a la propia historia. **El 64 % de las entradas a grupos extremistas**: real, de una presentación de 2016. **Un comentario = 15 likes**: coincide con el peso base de los documentos. **Un reshare = 30 likes**: simplificado; sin texto valía 5 y los 30 eran para interacciones "significativas". **MSI subió 50 % la interacción**: no coincide con el experimento interno (+13 % en reshares, +7,9 % en comentarios), aunque podría referirse a otra medición. **388 de 400 comentarios mal leídos por sarcasmo**: sin fuente que lo confirme.

             Una historia puede tener razón en lo grande y equivocarse en un número. Tu trabajo es decir cuál es cuál."""),
            ("Una página para quien decide", """
             En la película el análisis fracasa primero porque nadie entiende las tarjetas. Un directivo necesita cuatro cosas, en este orden: **qué encontré** (una frase con denominador), **a quién marco por error**, **cuánto depende de mis decisiones** y **qué recomiendo**. El método va después, para quien lo pida."""),
            ("Con datos reales", """
             Civil Comments tiene 1,8 millones de comentarios etiquetados y un `article_id` que hace de "grupo". Está en inglés y viene de sitios de noticias: practicas el método, no repites el hallazgo. El archivo es grande para el navegador, así que córrelo en tu computadora con el ejemplo de abajo."""),
        ], [
            quiz("m12-q2", "¿Cuál es la mejor primera frase para el directivo?",
                 ["De 60 grupos evaluados, 26 superan con seguridad el 30 % de posts de riesgo; otros 13 lo cruzan, pero podría ser azar",
                  "Aplicamos TF-IDF con regresión logística multietiqueta y umbrales P80 sobre una partición por grupos de los datos",
                  "La situación de los grupos es extremadamente preocupante",
                  "El 65 % de los grupos es peligroso"],
                 "Tiene denominador, separa lo seguro de lo dudoso y no usa jerga. Decir '65 % es peligroso' convierte 39 de 60 en una sentencia y esconde los 13 dudosos."),
            ex("m12-e5", "Genera el resumen ejecutivo a partir de la tabla, para que las cifras del texto nunca se separen de los datos.",
               """
               grupos = [  # (nombre, tasa observada, piso de Wilson)
                   ('Cuenca Opina', 0.44, 0.37), ('Alerta Total', 0.46, 0.36), ('Política YA', 0.32, 0.28),
                   ('Vecinos Norte', 0.36, 0.15), ('Ventas Azuay', 0.07, 0.05), ('Memes', 0.12, 0.08)]
               CORTE, PRECISION = 0.30, 0.80

               seguros = ⟦[g for g, t, p in grupos if p >= CORTE]⟧
               dudosos = ⟦[g for g, t, p in grupos if t >= CORTE and p < CORTE]⟧
               errores_de_10 = ⟦round((1 - PRECISION) * 10)⟧

               print(f'De {len(grupos)} grupos evaluados, {len(seguros)} superan con seguridad el {CORTE:.0%} de posts de riesgo.')
               print(f'Otros {len(dudosos)} lo cruzan, pero podría ser azar: {", ".join(dudosos)}.')
               print(f'De cada 10 señales que marcamos, unas {errores_de_10} son un error.')
               print(f'Recomendación: actuar sobre {", ".join(seguros)} y revisar a mano los dudosos.')
               """,
               "Seguro: el piso llega al corte. Dudoso: la tasa lo cruza y el piso no.",
               "Con precisión de 80 %, el error es 1 menos eso; por 10 da cuántos de cada 10.",
               "[g for g, t, p in grupos if p >= CORTE]; [g for g, t, p in grupos if t >= CORTE and p < CORTE]; round((1 - PRECISION) * 10)"),
        ], example={"lang": "python (en tu computadora)", "code": """
            import pandas as pd
            columnas = ['insult', 'threat', 'obscene', 'identity_attack']
            df = pd.read_csv('train.csv', usecols=['comment_text', 'article_id', *columnas], nrows=300_000)
            df = df.dropna(subset=['comment_text'])
            df[columnas] = df[columnas] >= 0.5
            df = df.rename(columns={'comment_text': 'texto', 'article_id': 'grupo'})
            """, "notes": [["train.csv", "Se descarga de la competencia 'Jigsaw Unintended Bias' de Kaggle (necesitas cuenta)."], [">= 0.5", "Cada etiqueta es la fracción de anotadores que vio esa señal: 0,5 es la mayoría."], ["corte", "Usa cerca de 5 %: el 30 % será rarísimo en estos datos."]]},
            real=("Lo que no se ha podido confirmar",
                 "Sobre el 38 % menos de desinformación que cita la película: el cambio existió y se aplicó a contenido cívico y de salud, pero la cifra no aparece en los documentos revisados, y Sorkin mencionó 34 % en una entrevista. Haugen testificó que Zuckerberg no quiso extenderlo. Con lo revisado, no se puede confirmar ni descartar.", ["D1", "5", "6"])),
    ],
    "scenario": ticket("m12-s1", "Las tarjetas de Frances", "Lucía Andrade", "comité directivo",
        "Es la reunión. Necesito el análisis completo: entrena las señales, fija umbrales P80 en datos aparte, marca posts con dos o más señales y dame cuántos grupos cruzan, con lo seguro separado de lo dudoso. Y que se vea cuánto depende del 30 %.",
        ["Reparto por grupo en tres montones", "Umbral P80 por señal, elegido en el montón de ajuste", "Grupos que cruzan y grupos seguros", "Sensibilidad al corte"],
        "Es el pipeline de los módulos 5 a 9 de punta a punta. Completa las piezas centrales.",
        """
        import numpy as np
        import pandas as pd
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.linear_model import LogisticRegression
        from sklearn.multiclass import OneVsRestClassifier
        from sklearn.pipeline import make_pipeline

        SENALES = ['falso', 'incendiario', 'insulto']
        FRASES = {'falso': ['el conteo fue inventado', 'ocultan la cura', 'todo es un montaje'],
                  'incendiario': ['ellos destruyen el país', 'hay que echarlos a todos', 'son el enemigo'],
                  'insulto': ['eres un payaso', 'pandilla de inútiles', 'qué gente tan torpe'],
                  'neutro': ['la reunión es el martes', 'gracias por venir', 'buen partido ayer', 'comparto la noticia']}
        rng = np.random.default_rng(21)
        filas = []
        for g in range(90):
            tasa = rng.beta(2, 4)
            for _ in range(rng.integers(20, 120)):
                inc = rng.random() < tasa
                y = [rng.random() < tasa, inc, rng.random() < (0.70 if inc else 0.05)]
                partes = [rng.choice(FRASES['neutro'])] + [rng.choice(FRASES[s]) for s, v in zip(SENALES, y) if v and rng.random() > 0.1]
                filas.append([g, '. '.join(partes), *y])
        df = pd.DataFrame(filas, columns=['grupo', 'texto', *SENALES])

        orden = np.random.default_rng(0).permutation(df['grupo'].unique())
        entreno, ajuste, final = [df[df['grupo'].isin(p)].copy() for p in (orden[:36], orden[36:54], orden[54:])]

        modelo = make_pipeline(TfidfVectorizer(ngram_range=(1, 2)), OneVsRestClassifier(LogisticRegression()))
        modelo.fit(⟦entreno['texto'], entreno[SENALES].astype(int)⟧)

        def p80(real, puntaje):
            o = np.argsort(-puntaje, kind='stable')
            prec = np.cumsum(real[o]) / np.arange(1, len(real) + 1)
            return puntaje[o][np.where(prec >= 0.80)[0].max()]

        pa, pf = modelo.predict_proba(ajuste['texto']), modelo.predict_proba(final['texto'])
        umbrales = np.array([⟦p80(ajuste[s].to_numpy(), pa[:, j])⟧ for j, s in enumerate(SENALES)])
        final['riesgo'] = ⟦(pf >= umbrales).sum(axis=1) >= 2⟧

        t = final.groupby('grupo').agg(n=('riesgo', 'size'), k=('riesgo', 'sum'))
        p, n, z = t['k'] / t['n'], t['n'], 1.96
        piso = (p + z**2 / (2*n) - z * np.sqrt(p*(1-p)/n + z**2 / (4*n**2))) / (1 + z**2 / n)
        cruzan, seguros = ⟦(p >= 0.30).sum(), (piso >= 0.30).sum()⟧

        print(f'grupos evaluados: {len(t)}')
        print(f'cruzan el 30 %: {cruzan}, con seguridad: {seguros}')
        for c in [0.20, 0.25, 0.30, 0.35, 0.40]:
            print(f'  corte {c:.0%}: {(p >= c).sum()} grupos')
        """,
        "Cada montón tiene su trabajo: entreno para fit, ajuste para los umbrales, final para concluir.",
        "El umbral de la señal j sale de comparar la etiqueta real de ajuste con la columna j de pa.",
        "entreno['texto'], entreno[SENALES].astype(int); p80(ajuste[s].to_numpy(), pa[:, j]); (pf >= umbrales).sum(axis=1) >= 2; (p >= 0.30).sum(), (piso >= 0.30).sum()", xp=100),
    "exit": {
        "prompt": "Entrega final: escribe la página para el directivo. Qué encontraste, a quién marcas por error, cuánto depende del corte y qué recomiendas. Si la publicaste en GitHub, pega el enlace.",
        "model": "Una página sólida abre con una frase con denominador ('de 36 grupos evaluados...'), separa los seguros de los dudosos, dice cuántas marcas son error y qué tipo de post las sufre, muestra la tabla de cortes sin que se la pidan y termina con una acción proporcional: actuar solo sobre los seguros, revisar a mano los dudosos y medir otra vez en un mes. Si alguien ajeno al tema la entiende en dos minutos, aprobaste.",
    },
}
