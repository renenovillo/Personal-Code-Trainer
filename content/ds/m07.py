"""Módulo 7 · Construir señales de riesgo."""
from base import ex, quiz, lesson, ticket

MODULE = {
    "title": "Construir señales de riesgo",
    "question": "¿Cómo aprende una máquina a leer 'esto es incendiario'?",
    "principle": "Un modelo aprende tu definición, no la verdad.",
    "learn": ["TF-IDF a mano", "Regresión logística desde cero", "Entrenar y evaluar sin trampa", "Kappa", "Evaluar por segmento"],
    "summary": [
        "Un texto se vuelve números contando palabras; TF-IDF le baja el volumen a las que aparecen en todos lados.",
        "La regresión logística suma pesos por palabra y aplasta el total entre 0 y 1. Aprende corrigiendo cada peso según su error.",
        "Un modelo se evalúa con datos que nunca vio. Si no, mides memoria.",
        "Kappa descuenta el acuerdo que habría por azar. Si las personas no coinciden, el modelo tampoco podrá.",
        "Dos señales correlacionadas no son dos evidencias, y un buen promedio puede esconder un idioma donde el modelo no ve nada.",
    ],
    "lessons": [
        lesson("Del texto a los números", 30, [
            ("Una bolsa de palabras", """
             Un modelo solo sabe multiplicar y sumar, así que primero hay que convertir el texto en números. La idea más simple: una columna por palabra del vocabulario y, en cada fila, cuántas veces aparece. Se llama **bolsa de palabras** porque tira el orden: "el perro muerde al hombre" y "el hombre muerde al perro" quedan iguales."""),
            ("TF-IDF: no todas las palabras informan", """
             "La" aparece en casi todos los posts y no distingue nada. "Montaje" aparece en pocos y dice mucho. **IDF** mide esa rareza: `log(total de documentos / documentos que la contienen)`. Si está en todos, el logaritmo de 1 es 0 y la palabra desaparece.

             **TF-IDF** multiplica cuántas veces aparece la palabra en *este* texto por lo rara que es en *todos*. (scikit-learn usa una variante suavizada, por eso sus números no son idénticos.)"""),
        ], [
            ex("m07-e1", "Construye la bolsa de palabras de tres posts: el vocabulario ordenado y una fila de conteos por post.",
               """
               posts = ['todo es un montaje', 'un buen partido', 'es un montaje un montaje total']

               vocabulario = ⟦sorted({p for post in posts for p in post.split()})⟧
               print(vocabulario)
               for post in posts:
                   palabras = post.split()
                   fila = ⟦[palabras.count(v) for v in vocabulario]⟧
                   print(fila)
               """,
               "Un conjunto (set) elimina las palabras repetidas; sorted lo ordena.",
               "Por cada palabra del vocabulario, cuenta cuántas veces está en el post.",
               "sorted({p for post in posts for p in post.split()})   y   [palabras.count(v) for v in vocabulario]"),
            ex("m07-e2", "Calcula el IDF de cada palabra y el TF-IDF del tercer post. Observa qué pasa con la palabra que está en todos.",
               """
               from math import log
               posts = ['todo es un montaje', 'un buen partido', 'es un montaje un montaje total']
               docs = [p.split() for p in posts]

               def idf(palabra):
                   con_ella = ⟦sum(palabra in d for d in docs)⟧
                   return ⟦log(len(docs) / con_ella)⟧

               for palabra in ['un', 'es', 'montaje', 'total']:
                   tf = docs[2].count(palabra)
                   tfidf = ⟦tf * idf(palabra)⟧
                   print(f'{palabra:8s} tf={tf} idf={idf(palabra):.2f} tf-idf={tfidf:.2f}')
               """,
               "Cuenta en cuántos documentos aparece, no cuántas veces en total.",
               "log(total de documentos / documentos con la palabra).",
               "con_ella = sum(palabra in d for d in docs); return log(len(docs) / con_ella); tfidf = tf * idf(palabra)"),
        ]),
        lesson("Regresión logística desde cero", 40, [
            ("Sumar votos", """
             Cada palabra tiene un **peso**: positivo si empuja hacia "dañino", negativo si empuja hacia "sano". El puntaje de un post es la suma de los pesos de sus palabras más una constante. Es un número sin límites: puede ser -7 o 12.

             La función **sigmoide**, `1 / (1 + e^(-x))`, lo aplasta entre 0 y 1. Un puntaje de 0 da 0,5; uno muy alto, casi 1. A eso se le llama **regresión logística**."""),
            ("Aprender es corregir", """
             ¿De dónde salen los pesos? Empieza con todos en 0. Mira un post, predice p y compara con la etiqueta y. El **error** es `p - y`. Si el modelo dijo 0,8 y era sano (0), el error es +0,8: las palabras presentes empujaron de más, así que bájales el peso un poquito, en proporción al error.

             `peso = peso - paso × error × conteo_de_la_palabra`. Repite muchas veces. Eso es **descenso de gradiente**, la misma idea con la que se entrenan los modelos enormes de hoy."""),
            ("El modelo no entiende nada", """
             Mira los pesos al final: son correlaciones entre palabras y **las etiquetas que tú pusiste**. Si tus etiquetadores marcaban como dañina cualquier crítica al alcalde, "alcalde" tendrá peso positivo. El modelo no descubrió la verdad; copió tu criterio."""),
        ], [
            ex("m07-e3", "Escribe la sigmoide y la predicción: suma los pesos de las palabras presentes, agrega la constante y aplasta el total.",
               """
               from math import exp

               def sigmoide(x):
                   return ⟦1 / (1 + exp(-x))⟧

               pesos = {'montaje': 2.0, 'enemigo': 1.5, 'gracias': -1.8, 'partido': -0.7}
               constante = -1.0

               def predecir(texto):
                   puntaje = ⟦constante + sum(pesos.get(p, 0) for p in texto.split())⟧
                   return sigmoide(puntaje)

               for t in ['todo es un montaje', 'el enemigo hizo un montaje', 'gracias por venir', 'hola']:
                   print(f'{predecir(t):.2f}  {t}')
               """,
               "Una palabra desconocida no vota: su peso es 0. dict.get acepta un valor por defecto.",
               "Suma constante + pesos.get(p, 0) para cada palabra del texto.",
               "return 1 / (1 + exp(-x))   y   constante + sum(pesos.get(p, 0) for p in texto.split())"),
            ex("m07-e4", "Entrena el modelo: recorre los ejemplos 200 veces y corrige cada peso según el error. Al final mira qué aprendió.",
               """
               from math import exp
               datos = [('todo es un montaje', 1), ('son el enemigo', 1), ('el enemigo miente', 1),
                        ('gracias por venir', 0), ('el partido es hoy', 0), ('gracias a todo el equipo', 0)]
               pesos, constante, paso = {}, 0.0, 0.5

               def predecir(texto):
                   x = constante + sum(pesos.get(p, 0) for p in texto.split())
                   return 1 / (1 + exp(-x))

               for vuelta in range(200):
                   for texto, y in datos:
                       error = ⟦predecir(texto) - y⟧
                       constante -= paso * error
                       for p in texto.split():
                           pesos[p] = ⟦pesos.get(p, 0) - paso * error⟧

               for texto, y in datos:
                   print(f'real {y}, modelo {predecir(texto):.2f}  {texto}')
               orden = sorted(pesos, key=pesos.get)
               print('más dañina:', orden[-1], '| más sana:', orden[0])
               print(f'texto nuevo: {predecir("el enemigo es todo montaje"):.2f}')
               """,
               "El error es lo que dijo el modelo menos lo que era.",
               "Si el error es positivo, el modelo se pasó y hay que BAJAR el peso: resta paso * error.",
               "error = predecir(texto) - y   y   pesos[p] = pesos.get(p, 0) - paso * error", xp=30),
            quiz("m07-q1", "El modelo da 0,95 de 'incendiario' al post: 'Rechazo a quienes dicen que ellos destruyen el país'. ¿Por qué falla?",
                 ["Suma pesos de palabras sueltas: ve 'destruyen' y 'país', pero no que la frase las rechaza",
                  "Porque la sigmoide está mal calculada y exagera los puntajes",
                  "Porque tiene demasiados datos",
                  "No falla: el post es incendiario"],
                 "Citar o rechazar un discurso usa las mismas palabras que promoverlo. Es una causa clásica de falsos positivos contra activistas y periodistas. Usar pares de palabras o un transformer ayuda; no lo elimina."),
        ]),
        lesson("Evaluar sin hacer trampa", 30, [
            ("Memorizar no es aprender", """
             Un modelo con suficientes pesos puede **memorizar** los ejemplos: 100 % de acierto en lo que vio y desastre en lo nuevo. Eso es **sobreajuste**. La cura es simple y estricta: aparta una parte de los datos **antes** de empezar, no la mires y evalúa solo ahí."""),
            ("La fuga", """
             A veces la respuesta se cuela por la ventana. Si un grupo repite el mismo texto cien veces y pones cincuenta copias en entrenamiento y cincuenta en prueba, el modelo parece brillante y solo reconoce copias. Por eso, si vas a decidir sobre **grupos**, se separa por **grupo**: todos sus posts van a un lado o al otro."""),
            ("scikit-learn hace lo que ya hiciste", """
             `TfidfVectorizer` es tu ejercicio de TF-IDF y `LogisticRegression` es el modelo que acabas de entrenar, con detalles mejor resueltos. `OneVsRestClassifier` entrena uno por señal: así un post puede ser falso **e** incendiario a la vez. Eso se llama clasificación **multietiqueta**."""),
        ], [
            ex("m07-e5", "Demuestra la fuga con un modelo que solo memoriza textos exactos. Compara su acierto separando filas al azar contra separar por grupo.",
               """
               import random
               random.seed(5)
               # cada grupo repite sus propios 3 textos; la etiqueta depende del grupo
               datos = [(g, f'grupo{g} frase{random.randrange(3)}', g % 2) for g in range(40) for _ in range(30)]

               def acierto(entreno, prueba):
                   memoria = {texto: y for _, texto, y in entreno}
                   return sum(memoria.get(t, 0) == y for _, t, y in prueba) / len(prueba)

               mezcla = random.sample(datos, len(datos))
               corte = len(mezcla) // 2
               print(f'separando filas:  {acierto(mezcla[:corte], mezcla[corte:]):.0%}')

               grupos_prueba = set(range(20, 40))
               entreno = ⟦[d for d in datos if d[0] not in grupos_prueba]⟧
               prueba = ⟦[d for d in datos if d[0] in grupos_prueba]⟧
               print(f'separando grupos: {acierto(entreno, prueba):.0%}')
               """,
               "El grupo es el primer elemento de cada tupla: d[0].",
               "Ningún grupo puede aparecer en los dos lados.",
               "entreno = [d for d in datos if d[0] not in grupos_prueba]; prueba = [d for d in datos if d[0] in grupos_prueba]"),
            ex("m07-e6", "Entrena un clasificador multietiqueta con scikit-learn y mide precisión y recall de cada señal en datos que no vio.",
               """
               import numpy as np
               from sklearn.feature_extraction.text import TfidfVectorizer
               from sklearn.linear_model import LogisticRegression
               from sklearn.multiclass import OneVsRestClassifier
               from sklearn.pipeline import make_pipeline

               SENALES = ['falso', 'incendiario']
               FRASES = {'falso': ['el conteo fue inventado', 'ocultan la cura', 'todo es un montaje'],
                         'incendiario': ['ellos destruyen el país', 'hay que echarlos a todos', 'son el enemigo'],
                         'neutro': ['la reunión es el martes', 'gracias por venir', 'buen partido ayer']}
               rng = np.random.default_rng(3)
               textos, Y = [], []
               for _ in range(2000):
                   y = [rng.random() < 0.2, rng.random() < 0.2]
                   partes = [rng.choice(FRASES['neutro'])]
                   # el 10 % de las veces la señal no deja rastro en el texto
                   partes += [rng.choice(FRASES[s]) for s, v in zip(SENALES, y) if v and rng.random() > 0.10]
                   textos.append('. '.join(partes))
                   Y.append(y)
               Y = np.array(Y)

               modelo = make_pipeline(TfidfVectorizer(ngram_range=(1, 2)), OneVsRestClassifier(LogisticRegression()))
               modelo.fit(⟦textos[:1400], Y[:1400].astype(int)⟧)
               prob = modelo.predict_proba(⟦textos[1400:]⟧)
               for j, s in enumerate(SENALES):
                   real, marca = Y[1400:, j], prob[:, j] >= 0.5
                   precision = ⟦real[marca].mean()⟧
                   recall = ⟦marca[real].mean()⟧
                   print(f'{s}: precisión {precision:.0%}, recall {recall:.0%}')
               """,
               "Las primeras 1.400 filas entrenan; las demás evalúan.",
               "Precisión: entre lo marcado, cuánto era real. Recall: entre lo real, cuánto se marcó. Las dos son promedios de una máscara filtrada por la otra.",
               "modelo.fit(textos[:1400], Y[:1400].astype(int)); predict_proba(textos[1400:]); real[marca].mean(); marca[real].mean()", xp=30),
            quiz("m07-q2", "El ejercicio anterior da una precisión casi perfecta. ¿Lo pondrías en producción?",
                 ["No: los textos son sintéticos y salen de nueve frases; la cifra no dice nada sobre posts reales",
                  "Sí, porque se evaluó con datos separados que el modelo nunca vio durante el entrenamiento",
                  "Sí, pero con un umbral más alto",
                  "No, porque el recall no llega a 100 %"],
                 "Separar entrenamiento y prueba protege del sobreajuste, no de unos datos que no se parecen al mundo. Y ese recall cercano a 90 % tampoco es mala suerte: el 10 % de las señales no deja rastro en el texto, y ningún modelo de texto puede verlo."),
        ]),
        lesson("Las personas también son un instrumento", 35, [
            ("¿Cuánto coinciden dos etiquetadores?", """
             Ana y Luis etiquetan los mismos posts y coinciden en el 85 %. ¿Es bueno? Si lo dañino es raro, los dos dicen "sano" casi siempre y coinciden mucho **por pura costumbre**.

             **Kappa** descuenta eso: `(acuerdo observado - acuerdo por azar) / (1 - acuerdo por azar)`. 1 es acuerdo total; 0, lo que daría el azar. Una guía común pide al menos 0,6 para confiar en las etiquetas."""),
            ("Kappa bajo: arregla la definición", """
             Si dos personas atentas no coinciden en qué es "incendiario", el problema es la **definición**. Más datos o un modelo más grande no lo arreglan. Escribe la regla, agrega ejemplos límite, vuelve a etiquetar y mide otra vez."""),
            ("Señales correlacionadas", """
             "Activa dos señales de riesgo" suena a doble confirmación. Pero si *incendiario* e *insulto* casi siempre aparecen juntas, la segunda repite a la primera. Antes de exigir dos señales, mira su **correlación**."""),
            ("El promedio esconde", """
             Un recall global de 80 % puede ser 94 % en inglés y 3 % en árabe. Quien lee solo el promedio cree que protege a todos. **Evalúa siempre por segmento**: idioma, país, tipo de grupo."""),
        ], [
            ex("m07-e7", "Calcula kappa a mano. El acuerdo por azar es la probabilidad de que los dos digan 'sí' más la de que los dos digan 'no', si cada uno etiquetara por su cuenta.",
               """
               ana  = [1] * 12 + [0] * 8 + [1] * 7 + [0] * 73
               luis = [1] * 12 + [1] * 8 + [0] * 7 + [0] * 73

               def kappa(a, b):
                   n = len(a)
                   observado = ⟦sum(x == y for x, y in zip(a, b)) / n⟧
                   pa, pb = sum(a) / n, sum(b) / n
                   azar = ⟦pa * pb + (1 - pa) * (1 - pb)⟧
                   return observado, azar, ⟦(observado - azar) / (1 - azar)⟧

               o, z, k = kappa(ana, luis)
               print(f'acuerdo simple {o:.0%}, por azar {z:.0%}, kappa {k:.2f}')
               """,
               "Observado: proporción de posts donde dijeron lo mismo.",
               "Por azar: los dos sí (pa * pb) más los dos no ((1 - pa) * (1 - pb)).",
               "return observado, azar, (observado - azar) / (1 - azar)"),
            ex("m07-e8", "Mide la correlación entre señales con pandas y calcula cuánto cambia la probabilidad de 'insulto' cuando ya hay 'incendiario'.",
               """
               import numpy as np
               import pandas as pd
               rng = np.random.default_rng(3)
               n = 6_000
               incendiario = rng.random(n) < 0.15
               df = pd.DataFrame({'falso': rng.random(n) < 0.15, 'incendiario': incendiario,
                                  'insulto': rng.random(n) < np.where(incendiario, 0.70, 0.05)})

               correlacion = ⟦df.astype(float).corr()⟧
               p_general = df['insulto'].mean()
               p_dado = ⟦df.loc[df['incendiario'], 'insulto'].mean()⟧
               print(correlacion.round(2).to_string())
               print(f'P(insulto) = {p_general:.0%}; P(insulto | incendiario) = {p_dado:.0%}')
               """,
               "corr() necesita números: convierte primero con astype(float).",
               "La condicional es un filtro: quédate con las filas donde incendiario es True y promedia insulto.",
               "df.astype(float).corr()   y   df.loc[df['incendiario'], 'insulto'].mean()"),
            ex("m07-e9", "Evalúa por segmento: calcula el recall global y el de cada idioma. ¿Qué escondía el promedio?",
               """
               import pandas as pd
               df = pd.DataFrame({
                   'idioma':  ['español'] * 80 + ['kichwa'] * 15 + ['shuar'] * 5,
                   'marcado': [1] * 74 + [0] * 6 + [1] * 3 + [0] * 12 + [0] * 5,
               })   # todos estos posts son realmente dañinos

               print(f"recall global: {df['marcado'].mean():.0%}")
               por_idioma = ⟦df.groupby('idioma')['marcado'].agg(['mean', 'size'])⟧
               for idioma, f in por_idioma.sort_values('mean').iterrows():
                   print(f"{idioma}: {f['mean']:.0%} (n = {f['size']:.0f})")
               """,
               "Como todos los posts de la tabla son dañinos, el recall es la proporción de marcados.",
               "Agrupa por idioma y pide dos resúmenes: 'mean' y 'size'.",
               "df.groupby('idioma')['marcado'].agg(['mean', 'size'])"),
        ], real=("94 % en inglés, 3 % en árabe",
                 "El mismo clasificador de Covid de Facebook, con la precisión fijada en 80 %, encontraba 94 % de los casos en inglés, 81 % en español, 25 % en francés, 6 % en hindi, 4 % en urdu y 3 % en árabe. Un promedio lo habría escondido.", ["D4"])),
    ],
    "scenario": ticket("m07-s1", "¿Qué definición está rota?", "Lucía Andrade", "documento compartido",
        "Dos moderadores etiquetaron los mismos 60 posts en tres categorías. El modelo que entrenamos con esas etiquetas anda mal en una de ellas y nadie sabe por qué. Antes de culpar al modelo, revisa a las personas.",
        ["Kappa por categoría", "Marca las que no llegan a 0,6", "Muestra también el acuerdo simple para que se vea por qué engaña"],
        "Calcula el kappa de cada categoría e indica cuáles necesitan una definición mejor.",
        """
        etiquetas = {   # (moderador 1, moderador 2)
            'spam':        ([1] * 20 + [0] * 40, [1] * 18 + [0] * 42),
            'insulto':     ([1] * 15 + [0] * 45, [1] * 12 + [0] * 3 + [1] * 2 + [0] * 43),
            'incendiario': ([1] * 9 + [0] * 51, [1] * 3 + [0] * 6 + [1] * 5 + [0] * 46),
        }

        def kappa(a, b):
            n = len(a)
            obs = sum(x == y for x, y in zip(a, b)) / n
            pa, pb = sum(a) / n, sum(b) / n
            azar = ⟦pa * pb + (1 - pa) * (1 - pb)⟧
            return obs, ⟦(obs - azar) / (1 - azar)⟧

        for cat, (a, b) in etiquetas.items():
            obs, k = kappa(a, b)
            estado = ⟦'ok' if k >= 0.6 else 'REVISAR DEFINICIÓN'⟧
            print(f'{cat:12s} acuerdo {obs:.0%}, kappa {k:.2f} -> {estado}')
        """,
        "Es la misma función del ejercicio, aplicada tres veces.",
        "azar = pa * pb + (1 - pa) * (1 - pb); kappa = (obs - azar) / (1 - azar).",
        "estado = 'ok' if k >= 0.6 else 'REVISAR DEFINICIÓN'"),
    "exit": {
        "prompt": "Redacta una definición de 'contenido incendiario' que dos personas puedan aplicar igual. Incluye un caso límite que SÍ cuente y uno que NO.",
        "model": "Una buena definición describe lo observable y no la intención: 'Post que pide o celebra un daño, expulsión o exclusión contra un grupo de personas por lo que son'. SÍ: 'hay que sacarlos a todos del barrio'. NO: 'este alcalde es un inútil' (insulto a una persona por su gestión). Prueba real: pide a alguien que etiquete contigo 50 posts y calcula kappa. Si no llega a 0,6, corrige la definición antes que el modelo.",
    },
}
