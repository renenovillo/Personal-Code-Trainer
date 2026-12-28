"""Módulo 5 · Medir cuando lo dañino es raro."""
from base import ex, quiz, lesson, ticket

MODULE = {
    "title": "Medir cuando lo dañino es raro",
    "question": "¿Cómo sabes si un detector sirve?",
    "principle": "Una etiqueta es una medición, y toda medición tiene error.",
    "learn": ["Matriz de confusión", "Precisión y recall", "Posts contra vistas", "Estimar lo que no viste"],
    "summary": [
        "Hay cuatro casos: acierto al marcar, falsa alarma, daño que se escapó y sano que dejaste en paz.",
        "Precisión: de lo que marqué, cuánto lo merecía. Recall: de lo que había, cuánto encontré.",
        "La exactitud engaña con eventos raros: con 1 % de daño, no marcar nada acierta el 99 %.",
        "Contar vistas en lugar de posts puede partir la precisión por la mitad si los errores caen en posts muy vistos.",
    ],
    "lessons": [
        lesson("Las cuatro casillas", 25, [
            ("Todo resultado cae en una de cuatro", """
             Cruza lo que el post **es** con lo que el detector **dijo** y salen cuatro casos. **Verdadero positivo** (VP): dañino y marcado. **Falso positivo** (FP): sano y marcado; una persona inocente afectada. **Falso negativo** (FN): dañino sin marcar; el daño siguió. **Verdadero negativo** (VN): sano y en paz.

             Todas las métricas de un clasificador son divisiones entre esas casillas. Si las tienes, no necesitas memorizar nada."""),
            ("La trampa de la exactitud", """
             La **exactitud** es la suma de aciertos entre el total: `(VP + VN) / todo`. Suena razonable. Pero si solo 1 de cada 100 posts es dañino, un detector que **nunca marca nada** acierta el 99 %.

             La casilla VN es tan enorme que tapa a las otras tres. Por eso, cuando lo que buscas es raro, las métricas útiles la dejan fuera."""),
        ], [
            ex("m05-e1", "Cuenta las cuatro casillas y calcula la exactitud. Luego calcula la exactitud de un detector perezoso que nunca marca.",
               """
               reales  = [1] * 10 + [0] * 990
               marcado = [1] * 7 + [0] * 3 + [1] * 40 + [0] * 950

               pares = list(zip(reales, marcado))
               vp = ⟦sum(r == 1 and m == 1 for r, m in pares)⟧
               fp = ⟦sum(r == 0 and m == 1 for r, m in pares)⟧
               fn = ⟦sum(r == 1 and m == 0 for r, m in pares)⟧
               vn = ⟦sum(r == 0 and m == 0 for r, m in pares)⟧
               perezoso = ⟦reales.count(0) / len(reales)⟧
               print(f'VP={vp} FP={fp} FN={fn} VN={vn}')
               print(f'exactitud del detector:     {(vp + vn) / len(pares):.1%}')
               print(f'exactitud de no hacer nada: {perezoso:.1%}')
               """,
               "La primera letra dice si el detector acertó (V o F); la segunda, si marcó (P) o no (N).",
               "FP: era 0 y se marcó 1. FN: era 1 y se marcó 0. El perezoso acierta en todos los sanos.",
               "fp = sum(r == 0 and m == 1 for r, m in pares); perezoso = reales.count(0) / len(reales)"),
            quiz("m05-q1", "Según el ejercicio, el detector perezoso tiene mejor exactitud que el real. ¿Qué concluyes?",
                 ["Que la exactitud es una mala métrica aquí: el perezoso deja pasar los 10 dañinos",
                  "Que hay que apagar el detector y ahorrarse el costo",
                  "Que los datos están mal etiquetados",
                  "Que el detector necesita más datos hasta superar el 99 %"],
                 "El real encontró 7 de 10. El perezoso, cero. La exactitud premia al segundo porque casi todo es sano. Cuando una métrica prefiere no hacer nada, cambia la métrica."),
        ]),
        lesson("Precisión y recall", 30, [
            ("Dos preguntas con el mismo numerador", """
             **Precisión** = `VP / (VP + FP)`: de lo que marqué, ¿cuánto lo merecía? Es la pregunta de la persona a la que le bajaron el post. **Recall** = `VP / (VP + FN)`: de lo que había, ¿cuánto encontré? Es la pregunta de quien sufrió el daño.

             Son las dos condicionales del módulo 2: `P(dañino | marcado)` y `P(marcado | dañino)`."""),
            ("Se puede tener una sin la otra", """
             Marca **todo**: recall de 100 % y precisión igual a la tasa base. Marca **un solo post**, el más obvio: precisión de 100 % y recall casi cero. Por eso un número suelto no dice nada. Si alguien te muestra una, pide la otra."""),
            ("¿Un voto por post o por vista?", """
             Un post marcado por error que vieron 10 personas no cuesta lo mismo que uno que vieron 100.000. Si ponderas por vistas, precisión y recall describen el **efecto en la gente** y no la cantidad de decisiones."""),
        ], [
            ex("m05-e2", "Escribe precisión y recall con un peso opcional. Sin peso, cada post vale 1; con peso, vale lo que indique el arreglo.",
               """
               import numpy as np

               def precision(real, marcado, peso=None):
                   peso = np.ones(len(real)) if peso is None else peso
                   return ⟦peso[real & marcado].sum() / peso[marcado].sum()⟧

               def recall(real, marcado, peso=None):
                   peso = np.ones(len(real)) if peso is None else peso
                   return ⟦peso[real & marcado].sum() / peso[real].sum()⟧

               real    = np.array([1, 1, 1, 0, 0, 0, 0, 0], dtype=bool)
               marcado = np.array([1, 1, 0, 1, 1, 0, 0, 0], dtype=bool)
               vistas  = np.array([50, 30, 20, 900, 100, 10, 40, 60])
               print(f'por posts:  precisión {precision(real, marcado):.0%}, recall {recall(real, marcado):.0%}')
               print(f'por vistas: precisión {precision(real, marcado, vistas):.0%}, recall {recall(real, marcado, vistas):.0%}')
               """,
               "El numerador es el mismo en las dos: el peso de lo dañino Y marcado.",
               "La precisión divide para el peso de lo marcado; el recall, para el peso de lo realmente dañino.",
               "peso[real & marcado].sum() / peso[marcado].sum()   y   peso[real & marcado].sum() / peso[real].sum()"),
            ex("m05-e3", "Reproduce la brecha entre posts y vistas. Las vistas tienen cola larga y los posts sanos marcados por error son 2,5 veces más vistos. Mide la precisión con ese factor y sin él.",
               """
               import numpy as np
               rng = np.random.default_rng(7)
               n = 200_000
               danino = rng.random(n) < 0.01
               marcado = np.where(danino, rng.random(n) < 0.90, rng.random(n) < 0.05)
               vistas = rng.lognormal(mean=3, sigma=1.5, size=n)

               def precision(peso):
                   return peso[danino & marcado].sum() / peso[marcado].sum()

               error = ⟦marcado & ~danino⟧
               infladas = ⟦np.where(error, vistas * 2.5, vistas)⟧
               print(f'por posts:                 {precision(np.ones(n)):.1%}')
               print(f'por vistas, sin el factor: {precision(vistas):.1%}')
               print(f'por vistas, con el factor: {precision(infladas):.1%}')
               """,
               "Los errores son los posts marcados que NO eran dañinos.",
               "np.where multiplica por 2.5 solo donde hubo error y deja igual al resto.",
               "error = marcado & ~danino; infladas = np.where(error, vistas * 2.5, vistas)", xp=25),
            quiz("m05-q2", "'Acertamos en el 95 % de lo que borramos.' ¿Qué te falta para saber si la plataforma está limpia?",
                 ["El recall: cuánto daño quedó sin borrar",
                  "La exactitud, que combina todos los casos",
                  "Nada: 95 % es excelente",
                  "La cantidad de moderadores"],
                 "Eso es precisión. Se puede acertar casi siempre que se actúa y no ver casi nada. Documentos internos de Facebook estimaban que se actuaba sobre apenas el 3 a 5 % del discurso de odio."),
        ], real=("6,2 % por posts, 3 % por vistas",
                 "Un equipo de Facebook halló que sus degradaciones por desinformación tenían una precisión de 6,2 % contando posts y de 3 % contando vistas. De cada 100 vistas afectadas, unas 97 eran de contenido que no debía degradarse.", ["D2", "9"])),
        lesson("Estimar lo que no viste", 25, [
            ("El recall tiene un problema: nadie conoce el total", """
             Para calcular el recall necesitas saber cuánto daño **había**, incluido el que no encontraste. Fuera de un ejercicio, eso no lo sabe nadie, y etiquetar todos los posts es imposible.

             La salida es la del módulo 3: una **muestra al azar** de lo que *no* marcaste, revisada por personas. De ahí estimas cuánto daño se escapó y con eso reconstruyes el total."""),
            ("Prevalencia", """
             La **prevalencia** es la proporción de vistas que son de contenido dañino. Responde a "de cada 10.000 veces que alguien ve algo, ¿cuántas es dañino?". Se mide con muestras al azar de **vistas**, no contando lo que el detector atrapó.

             La diferencia importa: si el detector mejora, encuentra más, y el número de "detectados" sube aunque el daño baje."""),
        ], [
            ex("m05-e4", "Marcaste 5.000 posts y revisas 200 al azar: 160 eran dañinos. No marcaste 995.000 y revisas 2.000 al azar: 30 eran dañinos. Estima el daño total y el recall.",
               """
               marcados, no_marcados = 5_000, 995_000

               danino_en_marcados = ⟦marcados * 160 / 200⟧
               danino_escapado = ⟦no_marcados * 30 / 2_000⟧
               recall = ⟦danino_en_marcados / (danino_en_marcados + danino_escapado)⟧

               print(f'precisión estimada: {160 / 200:.0%}')
               print(f'dañinos marcados: {danino_en_marcados:.0f}, escapados: {danino_escapado:.0f}')
               print(f'recall estimado: {recall:.0%}')
               """,
               "Cada muestra te da una tasa. Aplícala al montón de donde salió.",
               "En los marcados: 5.000 × 160/200. En los no marcados: 995.000 × 30/2.000.",
               "recall = danino_en_marcados / (danino_en_marcados + danino_escapado)"),
            quiz("m05-q3", "Este trimestre el detector encontró el doble de posts dañinos. Un directivo pregunta si la red empeoró. ¿Qué respondes?",
                 ["No se puede saber con ese número: pudo haber más daño o pudo mejorar el detector; hay que medir la prevalencia con una muestra al azar",
                  "Sí, porque hay el doble de contenido dañino en circulación, y conviene avisar cuanto antes",
                  "No, porque el detector es mejor",
                  "Hay que esperar otro trimestre"],
                 "Lo detectado depende del daño que hay y de lo bien que buscas. La muestra al azar no depende del detector, por eso sirve para comparar en el tiempo."),
        ]),
    ],
    "scenario": ticket("m05-s1", "Auditoría de degradaciones", "Lucía Andrade", "documento compartido",
        "Un autor se quejó de que le bajamos el alcance sin motivo, y tiene razón. Quiero saber si es un caso aislado. Te paso una muestra de posts degradados, ya revisados por personas, con sus vistas y el tema.",
        ["Precisión por posts y por vistas", "La misma cuenta para cada tema", "Los temas ordenados de peor a mejor precisión por vistas"],
        "Calcula las dos precisiones globales y luego por tema. Todos los posts de la tabla fueron marcados, así que la precisión es la proporción de dañinos.",
        """
        import pandas as pd
        df = pd.DataFrame({
            'tema':   ['salud'] * 5 + ['politica'] * 5 + ['humor'] * 4,
            'danino': [1, 1, 0, 1, 1,   1, 0, 0, 1, 0,   0, 0, 1, 0],
            'vistas': [100, 80, 40, 60, 120,   50, 900, 400, 70, 30,   3000, 1500, 90, 800],
        })
        df['vistas_ok'] = ⟦df['danino'] * df['vistas']⟧
        print(f"global: posts {df['danino'].mean():.0%}, vistas {df['vistas_ok'].sum() / df['vistas'].sum():.0%}")

        t = df.groupby('tema').agg(por_posts=('danino', 'mean'), ok=('vistas_ok', 'sum'), total=('vistas', 'sum'))
        t['por_vistas'] = ⟦t['ok'] / t['total']⟧
        t = ⟦t.sort_values('por_vistas')⟧
        for tema, f in t.iterrows():
            print(f"{tema:9s} posts {f['por_posts']:.0%}, vistas {f['por_vistas']:.0%}")
        """,
        "Para ponderar por vistas, multiplica la marca de dañino (0 o 1) por las vistas.",
        "Por tema: suma de vistas bien degradadas entre suma de vistas del tema.",
        "df['danino'] * df['vistas']; t['ok'] / t['total']; t.sort_values('por_vistas')"),
    "exit": {
        "prompt": "¿Por qué 'acertamos el 95 % de lo que borramos' no dice cuánto daño queda? ¿Contarías posts o vistas, y por qué?",
        "model": "Porque es precisión: solo mira lo borrado. El daño que queda depende del recall, que exige revisar una muestra de lo que NO se borró. Vistas, si la pregunta es cuánto afecta a la gente, porque unos pocos posts concentran casi toda la atención. Posts, si la pregunta es cuántas decisiones injustas se tomaron contra autores. Lo ideal es dar las dos y decir cuál responde a qué.",
    },
}
