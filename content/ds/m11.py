"""Módulo 11 · Experimentos y causalidad."""
from base import ex, quiz, lesson, ticket

MODULE = {
    "title": "Experimentos y causalidad",
    "question": "¿Lo causó el algoritmo o habría pasado igual?",
    "principle": "Causar es cambiar lo que habría pasado.",
    "learn": ["Contrafactual", "Confusores", "Potencia", "Auditar un resultado", "Interferencia"],
    "summary": [
        "Causar significa que, sin eso, el resultado habría sido otro. Ese otro mundo nunca se ve: hay que aproximarlo.",
        "Asignar al azar hace que los dos grupos se parezcan en todo, también en lo que no mediste.",
        "Detectar efectos pequeños exige millones de usuarios: un efecto de la mitad cuesta cuatro veces más.",
        "En una red, el grupo de control vive dentro del mundo tratado, y el experimento puede ver mucho menos efecto del que hay.",
    ],
    "lessons": [
        lesson("El mundo que no ves", 30, [
            ("Dos futuros, uno solo ocurre", """
             Ana vio una recomendación y entró a un grupo extremista. ¿La recomendación lo **causó**? Habría que saber qué hacía Ana en un mundo idéntico sin la recomendación. Ese mundo es el **contrafactual**, y es imposible de observar: Ana vivió uno solo.

             Todo el análisis causal es buscar un buen sustituto de ese mundo que falta."""),
            ("El confusor", """
             Comparar a quienes vieron recomendaciones con quienes no parece un buen sustituto, pero no lo es. El sistema recomienda grupos extremos **a quien ya mostraba interés**. Ese interés previo empuja las dos cosas: ver la recomendación y entrar. Es un **confusor**, y hace que veas una relación aunque la recomendación no haga nada."""),
            ("El azar como igualador", """
             Si una moneda decide quién ve la recomendación, el interés previo queda repartido por igual en los dos lados. También la edad, la ciudad y todo lo que ni se te ocurrió medir. **La única diferencia sistemática es la recomendación.** Por eso el experimento al azar es el estándar."""),
        ], [
            ex("m11-e1", "Aquí la recomendación NO tiene ningún efecto real. Compara la diferencia ingenua, la diferencia dentro de cada nivel de interés y la de un experimento al azar.",
               """
               import numpy as np
               rng = np.random.default_rng(10)
               n = 200_000
               interes = rng.random(n) < 0.20
               entra = rng.random(n) < np.where(interes, 0.30, 0.02)       # depende SOLO del interés

               vio = rng.random(n) < np.where(interes, 0.80, 0.10)         # el sistema elige a quién
               azar = rng.random(n) < 0.50                                  # una moneda elige a quién
               todos = np.ones(n, bool)

               def diferencia(tratado, filtro):
                   return ⟦entra[tratado & filtro].mean() - entra[~tratado & filtro].mean()⟧

               print(f'ingenua:             {diferencia(vio, todos) * 100:+.1f} puntos')
               print(f'solo interesados:    {⟦diferencia(vio, interes)⟧ * 100:+.1f} puntos')
               print(f'solo no interesados: {⟦diferencia(vio, ~interes)⟧ * 100:+.1f} puntos')
               print(f'experimento al azar: {⟦diferencia(azar, todos)⟧ * 100:+.1f} puntos')
               """,
               "La diferencia es la tasa de entrada entre los tratados menos la de los no tratados.",
               "Para comparar dentro de un nivel, pasa la máscara como filtro. ~interes son los no interesados.",
               "entra[tratado & filtro].mean() - entra[~tratado & filtro].mean(); diferencia(vio, interes); diferencia(vio, ~interes); diferencia(azar, todos)", xp=25),
            ex("m11-e2", "'El 64 % de las entradas a grupos extremistas vino de recomendaciones.' ¿Es mucho? Compáralo con dos escenarios hipotéticos de cuánto aportan las recomendaciones a CUALQUIER grupo.",
               """
               extremistas = 0.64
               for normal in [0.60, 0.20]:
                   veces = ⟦extremistas / normal⟧
                   print(f'si en cualquier grupo fuera {normal:.0%}: {veces:.2f} veces lo habitual')
               """,
               "Una cifra aislada necesita una referencia. ¿Cuántas veces la referencia es 0,64?",
               "Divide el valor observado para el valor normal.",
               "veces = extremistas / normal"),
            quiz("m11-q1", "Con ese 64 %, ¿qué puedes afirmar?",
                 ["Que la mayoría de esas entradas pasó por una recomendación; no cuántas habrían ocurrido igual sin ella",
                  "Que sin recomendaciones habría 64 % menos entradas a grupos extremistas",
                  "Que el algoritmo radicalizó al 64 % de los usuarios",
                  "Que la cifra es falsa"],
                 "Describe el camino, no la causa. Para la causa falta el contrafactual: apagar las recomendaciones a un grupo al azar y contar cuántos llegan por otra vía."),
        ], real=("El 64 % es real, con otro origen",
                 "La cifra aparece en una presentación interna de 2016, anterior a la llegada de Haugen a Facebook. Es un dato sobre el camino de entrada; la pregunta causal queda abierta.", ["3"])),
        lesson("¿Cuántos usuarios necesito?", 30, [
            ("Señal y ruido", """
             Un experimento detecta un efecto cuando la diferencia sobresale del ruido. El ruido de cada grupo es el error estándar, `desviación / raíz(n)`, y baja lento. Si el efecto es pequeño, toca subir n o usar una métrica menos variable."""),
            ("De dónde sale la fórmula", """
             Quieres dos garantías: equivocarte solo el 5 % de las veces si no hay efecto (de ahí el 1,96) y **detectarlo** el 80 % de las veces si lo hay (de ahí un 0,84 más). A lo segundo se le llama **potencia**.

             La diferencia entre dos promedios tiene error `desviación × raíz(2 / n)`. Pide que el efecto sea `1,96 + 0,84 = 2,8` veces ese error, despeja n y queda `n = 2 × (2,8 × desviación / efecto)²`."""),
            ("Todo va al cuadrado", """
             Buscar un efecto **la mitad** de grande cuesta **cuatro** veces más usuarios. También funciona a favor: reducir a la mitad la variabilidad de tu métrica divide el costo para cuatro. Por eso las empresas invierten tanto en métricas menos ruidosas."""),
        ], [
            ex("m11-e3", "Programa el tamaño de muestra. cv es la desviación dividida para la media; así el efecto se expresa en porcentaje.",
               """
               from statistics import NormalDist
               z = NormalDist().inv_cdf

               def usuarios_por_grupo(efecto, cv, alfa=0.05, potencia=0.80):
                   suma_z = ⟦z(1 - alfa / 2) + z(potencia)⟧
                   return ⟦2 * (suma_z * cv / efecto) ** 2⟧

               for efecto in [0.05, 0.01, 0.0011]:
                   print(f'detectar {efecto:.2%}: {usuarios_por_grupo(efecto, cv=2):>12,.0f} usuarios por grupo')
               print(f'0.11% con la mitad de cv: {usuarios_por_grupo(0.0011, cv=1):,.0f}')
               """,
               "Los dos z: uno deja alfa/2 en la cola; el otro deja la potencia por debajo.",
               "n = 2 × (suma de z × cv / efecto) al cuadrado.",
               "suma_z = z(1 - alfa / 2) + z(potencia); return 2 * (suma_z * cv / efecto) ** 2"),
            ex("m11-e4", "Comprueba la potencia simulando: repite 2.000 experimentos con un efecto real de 5 % y cuenta en cuántos sale significativo, con pocos y con suficientes usuarios.",
               """
               import numpy as np
               rng = np.random.default_rng(13)
               media, desv = 10, 20          # cv = 2

               def detecta(n, efecto, veces=2_000):
                   # el promedio de n usuarios se comporta como una normal con error desv / raíz(n)
                   ee = desv / n ** 0.5
                   a = rng.normal(media, ee, veces)
                   b = rng.normal(⟦media * (1 + efecto)⟧, ee, veces)
                   z = ⟦(b - a) / (ee * 2 ** 0.5)⟧
                   return ⟦(np.abs(z) > 1.96).mean()⟧

               print(f' 2.000 usuarios: lo detecta el {detecta(2_000, 0.05):.0%} de las veces')
               print(f'25.116 usuarios: lo detecta el {detecta(25_116, 0.05):.0%} de las veces')
               print(f'25.116 sin efecto: falsa alarma el {detecta(25_116, 0.0):.0%} de las veces')
               """,
               "El grupo b tiene la media aumentada en el efecto relativo.",
               "z es la diferencia dividida para su error, que es ee × raíz de 2.",
               "media * (1 + efecto); z = (b - a) / (ee * 2 ** 0.5); (np.abs(z) > 1.96).mean()", xp=25),
            quiz("m11-q2", "Un experimento con 2.000 usuarios por grupo no encontró diferencias significativas. ¿Qué concluyes?",
                 ["Que no se detectó; con tan pocos usuarios un efecto de 5 % pasaría casi siempre desapercibido",
                  "Que está demostrado que el cambio no tiene ningún efecto sobre los usuarios",
                  "Que el efecto es negativo",
                  "Que hay que repetirlo hasta que salga significativo"],
                 "No encontrar no es demostrar que no existe. Mira el intervalo de la diferencia: si incluye efectos que te importarían, el experimento no concluyó nada. Repetir hasta que salga es fabricar un falso positivo."),
        ]),
        lesson("Leer resultados con lupa", 25, [
            ("Reconstruir el error", """
             Un resultado honesto trae tamaño de muestra, efecto e intervalo. Con el reparto de respuestas puedes **recalcular** el intervalo tú mismo. Si no coincide con el publicado, pregunta."""),
            ("Significativo no es importante", """
             Son dos preguntas distintas. ¿Es compatible con cero? Lo dice el valor p. ¿Es lo bastante grande como para importar? Lo dice el **tamaño del efecto**. Con 50 millones de usuarios, un cambio de 0,1 % puede ser significativo; si vale la pena, lo decides tú."""),
            ("Métricas guardianas", """
             Nunca leas una sola métrica. Declara **antes** de empezar cuál es la principal y cuáles son las **guardianas** (*guardrails*): las que no deben empeorar. Si eliges la principal después de ver los datos, volviste a las 40 métricas del módulo 3."""),
        ], [
            ex("m11-e5", "Audita una encuesta interna de 1 a 5. Con el reparto de respuestas y n = 11.400, recalcula el margen del 95 % y compáralo con el publicado (± 0,015).",
               """
               valores = [1, 2, 3, 4, 5]
               reparto = [0.29, 0.10, 0.15, 0.12, 0.34]
               n = 11_400

               media = ⟦sum(v * r for v, r in zip(valores, reparto))⟧
               varianza = ⟦sum((v - media) ** 2 * r for v, r in zip(valores, reparto))⟧
               ee = ⟦(varianza / n) ** 0.5⟧
               print(f'media {media:.2f}, desviación {varianza ** 0.5:.2f}')
               print(f'margen del 95 %: ± {1.96 * ee:.3f} (publicado: ± 0.015)')
               print(f'un solo error estándar: ± {ee:.3f}')
               """,
               "Es un promedio ponderado: cada valor pesa lo que dice el reparto.",
               "Varianza: el promedio ponderado de las distancias al cuadrado. Error estándar: raíz(varianza / n).",
               "media = sum(v * r for v, r in zip(valores, reparto)); varianza = sum((v - media) ** 2 * r for v, r in zip(valores, reparto)); ee = (varianza / n) ** 0.5"),
            ex("m11-e6", "Con ese error, ¿es significativa una diferencia de 3,17 contra 3,14 entre dos grupos de 11.400 y 11.500 personas? Calcula z y el valor p con tu error y con el publicado.",
               """
               from statistics import NormalDist
               desv, n1, n2 = 1.65, 11_400, 11_500
               dif = 3.17 - 3.14

               def valor_p(z):
                   return ⟦2 * (1 - NormalDist().cdf(abs(z)))⟧

               ee_correcto = ⟦(desv**2 / n1 + desv**2 / n2) ** 0.5⟧
               ee_publicado = ee_correcto / 2          # intervalos la mitad de anchos
               for nombre, ee in [('correcto', ee_correcto), ('publicado', ee_publicado)]:
                   z = ⟦dif / ee⟧
                   print(f'{nombre}: z = {z:.2f}, p = {valor_p(z):.3f}')
               """,
               "Las varianzas de dos promedios independientes se suman: desv²/n1 + desv²/n2.",
               "z = diferencia / error. El valor p suma las dos colas: 2 × (1 - cdf(|z|)).",
               "2 * (1 - NormalDist().cdf(abs(z))); (desv**2 / n1 + desv**2 / n2) ** 0.5; dif / ee"),
        ], real=("Una tabla con intervalos a la mitad",
                 "En la encuesta del documento D7, los intervalos 'del 95 %' son la mitad de anchos de lo que deberían: parecen de un solo error estándar. Con los publicados la diferencia parecería significativa; con los corregidos no lo es, que es lo que concluye el propio texto. La conclusión se sostiene; la tabla, no. (Los repartos de las respuestas 2 a 4 se leyeron de un gráfico, así que la cuenta es aproximada.)", ["D7"])),
        lesson("Cuando los grupos se contagian", 30, [
            ("El supuesto escondido", """
             Todo lo anterior supone que tratar a Ana no afecta a Luis. En una red social eso es falso por definición: Ana comparte y Luis lo ve. Se llama **interferencia**."""),
            ("Una cascada es una serie", """
             Si cada vista genera en promedio `r` vistas más, una semilla produce `1 + r + r² + r³...`. Si r es menor que 1, la suma converge a `1 / (1 - r)`. Con r = 0,9 son 10 vistas; con r = 0,6 son 2,5. Bajar r un tercio reduce el total **a la cuarta parte**: los efectos en red se multiplican."""),
            ("El control contaminado", """
             Proteges al 99 % de la red y dejas un 1 % sin protección para comparar. Ese 1 % recibe poco clickbait, porque **vive rodeado de gente protegida**. La diferencia que mides es pequeña y subestima el valor de la protección.

             Salidas: asignar **comunidades enteras** o países, para que el contagio quede dentro de cada lado. El precio es tener muchas menos unidades y, por lo tanto, menos potencia."""),
        ], [
            ex("m11-e7", "Calcula el efecto que ve el experimento y el efecto real. El control vive en el mundo protegido, pero reenvía con la tasa libre.",
               """
               def efectos(r_protegido, r_libre):
                   protegido = ⟦1 / (1 - r_protegido)⟧
                   libre = ⟦1 / (1 - r_libre)⟧
                   control = 1 + r_libre * protegido       # recibe lo que circula en el mundo protegido
                   medido = ⟦protegido / control - 1⟧
                   real = ⟦protegido / libre - 1⟧
                   return medido, real

               for libre in [0.9, 0.7]:
                   m, r = efectos(0.6, libre)
                   print(f'r libre {libre}: el experimento mide {m:.0%}, el efecto real es {r:.0%}')
               """,
               "El total de una cascada con tasa r es 1 / (1 - r).",
               "Un cambio relativo es nuevo / referencia - 1. En lo medido la referencia es el control; en lo real, el mundo libre.",
               "protegido = 1 / (1 - r_protegido); libre = 1 / (1 - r_libre); medido = protegido / control - 1; real = protegido / libre - 1"),
            quiz("m11-q3", "Quieres medir una función que frena cadenas de rumores en grupos de mensajería de barrios. ¿Qué asignas al azar?",
                 ["Barrios o grupos completos, para que el rumor no cruce entre tratados y control",
                  "Personas individuales, porque así hay más unidades y más potencia",
                  "Mensajes individuales",
                  "Nada: basta comparar antes y después"],
                 "Si asignas personas, un mismo grupo mezcla tratados y control, y se contagian. Con grupos completos tienes menos unidades, pero mides lo que querías. Antes y después no basta por sí solo: el mundo también cambia."),
            quiz("m11-q4", "En 2020, unos investigadores quitaron los reshares a un grupo durante tres meses: vieron menos contenido político y poco confiable, sin efecto significativo en polarización. ¿Refuta que el ranking influya en la gente?",
                 ["No: muestra que tres meses de cambio para algunos no movieron esa medida; no dice qué hacen años de uso en toda la red",
                  "Sí, queda demostrado que las redes sociales no influyen en lo que la gente piensa ni en cómo vota",
                  "Sí, porque se publicó en Science",
                  "No, porque el estudio está mal hecho"],
                 "Un buen experimento responde exactamente su pregunta: ese cambio, ese tiempo, esas personas, esa medida. Obliga a separar 'ver menos' de 'pensar distinto', y eso ya es mucho."),
        ], real=("El grupo sin protecciones",
                 "En 2019 las protecciones de Facebook reducían el clickbait entre 20 % y 40 % y costaban entre 0,1 % y 0,3 % en las métricas principales. En los comentarios, un colega señaló el problema de la interferencia y el autor le dio la razón. En 2020, quitar parte del valor de los compartidos en cadena en contenido cívico redujo la desinformación en enlaces 8,4 % y en fotos 12,4 %, y costó 0,11 % de MSI.", ["D5", "D1", "16"])),
    ],
    "scenario": ticket("m11-s1", "¿Lo lanzamos?", "Marco Peralta", "revisión de lanzamiento",
        "Terminó el experimento de quitar el botón de compartir en cadena. Tengo promedios por usuario de los dos grupos, con 400.000 personas cada uno. La métrica principal es 'vistas de desinformación' y la guardiana es 'sesiones'. Necesito una recomendación clara.",
        ["Cambio relativo de cada métrica", "Si es significativo (|z| > 1,96)", "Lanzar solo si la principal baja de forma significativa y la guardiana no cae de forma significativa"],
        "Completa el cálculo de z y la regla de decisión que se fijó antes del experimento.",
        """
        n = 400_000
        metricas = {   # (media control, media tratamiento, desviación)
            'desinformación': (2.40, 2.21, 9.0),
            'sesiones':       (5.300, 5.296, 4.0),
            'comentarios':    (0.810, 0.795, 2.5),
        }
        z = {}
        for nombre, (control, trat, desv) in metricas.items():
            ee = ⟦desv * (2 / n) ** 0.5⟧
            z[nombre] = ⟦(trat - control) / ee⟧
            print(f'{nombre:15s} {trat / control - 1:+.1%}, z = {z[nombre]:+.1f}, significativo: {abs(z[nombre]) > 1.96}')

        lanzar = ⟦z['desinformación'] < -1.96 and z['sesiones'] > -1.96⟧
        print('recomendación:', 'lanzar' if lanzar else 'no lanzar')
        """,
        "Con dos grupos del mismo tamaño, el error de la diferencia es desv × raíz(2/n).",
        "z negativo significa que bajó. La principal debe bajar de -1.96; la guardiana NO debe bajar de ahí.",
        "ee = desv * (2 / n) ** 0.5; z[nombre] = (trat - control) / ee; lanzar = z['desinformación'] < -1.96 and z['sesiones'] > -1.96"),
    "exit": {
        "prompt": "La película afirma que un cambio de ranking bajó 38 % la desinformación. Diseña el experimento que lo probaría: unidad de asignación, métrica principal, guardianas, tamaño e interferencia.",
        "model": "Unidad: comunidades o países completos, porque los compartidos cruzan entre personas. Principal: vistas de desinformación por usuario, medidas en una muestra etiquetada por personas (no con el mismo modelo que degrada, o sería circular). Guardianas: sesiones, tiempo, contenido legítimo degradado. Tamaño: según la variabilidad ENTRE comunidades, no entre personas. Tiempo suficiente para que los autores se adapten. Y registrar el plan antes de mirar los datos.",
    },
}
