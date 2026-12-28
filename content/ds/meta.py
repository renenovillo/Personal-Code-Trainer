"""Metadatos de la Ruta de Ciencia de Datos.
Fuente: "Plan de aprendizaje: la ciencia de datos detrás de The Social Reckoning" (René, dic-2026)."""

CAST = {
    "Lucía Andrade": "Jefa de Integridad · defiende la lista ante el comité",
    "Marco Peralta": "Gerente de Producto · quiere que el feed crezca",
    "Sofía Calle": "Política pública y legal · habla con prensa y proveedores",
    "Tomás Vera": "Ingeniero de datos · cuida las tablas y los incidentes",
}

GIZMODO = "https://gizmodo.com/facebook-papers-how-to-read-1848702919"
SOURCES = {
    "D1": ["D1 · Replacing share downstream value for Civic and Health, Phase 3 (2020)", GIZMODO],
    "D2": ["D2 · Demotions from CR continue to have low accuracy in prevalence", GIZMODO],
    "D3": ["D3 · Civic Groups SEV: Cause, Mitigation and Prevention Plan (2021)", GIZMODO],
    "D4": ["D4 · A Covid multi-language FB post classifier (2020)", GIZMODO],
    "D5": ["D5 · A First Look at the Minimal Integrity Holdout (2019)", GIZMODO],
    "D6": ["D6 · The MSI Metric Revisited: Part 2 (2019)", GIZMODO],
    "D7": ["D7 · The MSI Metric Revisited: Part 4 (2019)", GIZMODO],
    "D8": ["D8 · The MSI Metric Revisited: Part 5 (2019)", GIZMODO],
    "1": ["Transcripción no oficial de The Social Reckoning", "https://scrapsfromtheloft.com/movies/the-social-reckoning-2026-transcript/"],
    "3": ["WSJ sobre los grupos, archivo del Congreso de EE. UU.", "https://www.congress.gov/118/meeting/house/115561/documents/HHRG-118-IF16-20230328-SD073.pdf"],
    "5": ["Testimonio de Haugen ante el Senado (2021)", "https://www.congress.gov/117/chrg/CHRG-117shrg54110/CHRG-117shrg54110.pdf"],
    "6": ["Entrevista a Sorkin en The Daily", "https://podcasts.happyscribe.com/the-daily/aaron-sorkin-goes-off-script"],
    "9": ["Erin Kissane: Meta in Myanmar, Part III", "https://erinkissane.com/meta-in-myanmar-part-iii-the-inside-view"],
    "11": ["CBS News: puntos de MSI y cambios al emoji", "https://www.cbsnews.com/news/facebook-algorithm-news-feed-conservatives-liberals-india"],
    "12": ["Nieman Lab: el algoritmo y el enojo", "https://niemanlab.org/2021/10/more-internal-documents-show-how-facebooks-algorithm-prioritized-anger-and-posts-that-triggered-it"],
    "16": ["Reshares on social media… (Science, 2023)", "https://collaborate.princeton.edu/en/publications/reshares-on-social-media-amplify-political-news-but-do-not-detect/"],
}

META = {
    "id": "ds",
    "title": "Ciencia de datos: Integridad Cívica",
    "subtitle": "13 módulos a tu ritmo · de qué es un dato a defender un análisis ante un comité",
    "summary": (
        "Aprende ciencia de datos reconstruyendo el trabajo técnico que muestra la película The Social Reckoning: detectar "
        "contenido dañino, decidir cuándo actuar, señalar grupos de riesgo y medir si un algoritmo causa daño. Empieza por qué "
        "es un dato, y las ideas centrales se construyen a mano antes de usar una librería."
    ),
    "client": {
        "name": "Plaza",
        "desc": "Una red social ficticia con grupos de barrio, ventas y política en Ecuador. Trabajas en su equipo de Integridad. Cada módulo termina con un pedido de alguien de la empresa, con datos incómodos y criterios de aceptación. Las personas, los grupos y los datos de los ejercicios son inventados.",
        "cast": [[k, v] for k, v in CAST.items()],
    },
    "assumptions": [
        ["Punto de partida", "Python y SQL básicos. No necesitas estadística: los módulos 0 a 4 la construyen desde contar."],
        ["Cómo avanzar", "En orden y a tu ritmo, sin fechas. El módulo en curso es el primero cuya prueba de salida no has registrado."],
        ["Prueba de salida", "Respondes con tus palabras y sin mirar. Después comparas con una respuesta modelo y decides si estás listo."],
        ["Si tienes poco tiempo", "Haz los cimientos (0 a 4) y luego los módulos 5, 8 y 10."],
        ["Fuentes y límites", "Los datos de los ejercicios son simulados. Los casos reales citan documentos internos filtrados de Facebook, leídos en fotos de pantalla con partes tachadas, y los diálogos vienen de una transcripción no oficial de la película."],
    ],
    "resources": [
        ["Módulo 5", "Google ML Crash Course: clasificación", "https://developers.google.com/machine-learning/crash-course/classification"],
        ["Módulo 6", "scikit-learn: ajuste del umbral de decisión", "https://scikit-learn.org/stable/modules/classification_threshold.html"],
        ["Módulo 7", "Hugging Face, capítulo 3: clasificar texto con transformers", "https://huggingface.co/learn/llm-course/en/chapter3/1"],
        ["Módulo 9", "Introduction to Empirical Bayes, David Robinson (libro)", None],
        ["Módulo 10", "Preserving Integrity in Online Social Networks", "https://arxiv.org/abs/2009.10311"],
        ["Módulo 11", "Causal Inference for the Brave and True", "https://github.com/matheusfacure/python-causality-handbook"],
        ["Módulo 12", "Civil Comments: datos en Kaggle", "https://www.kaggle.com/c/jigsaw-unintended-bias-in-toxicity-classification/data"],
        ["Documentos", "FBarchive, de Harvard: archivo de documentos con buscador", "https://fbarchive.org/"],
    ],
}

PHASES = [
    {"id": "cimientos", "title": "Cimientos: del dato al azar", "from": 0, "to": 4, "color": "#5B6B80",
     "intro": "Lo que muchos cursos dan por sabido: qué es un dato, cómo resumirlo, qué es el azar y cuánto puedes saber con una muestra. Primero en Python puro y, al final, las herramientas."},
    {"id": "detectar", "title": "Detectar: clasificadores y decisiones", "from": 5, "to": 7, "color": "#0E7C66",
     "intro": "Medir un detector, elegir cuándo actuar y construir uno desde cero: de contar palabras a una regresión logística que entrenas a mano."},
    {"id": "grupos", "title": "Señalar: de posts a grupos", "from": 8, "to": 9, "color": "#7A4FB5",
     "intro": "El corazón de la escena de Frances: cuándo un 30 % es evidencia y cuándo es mala suerte, y cómo hacer una lista que no cambie cada mañana."},
    {"id": "sistema", "title": "Entender el sistema: ranking y causas", "from": 10, "to": 11, "color": "#96690A",
     "intro": "Quién decide qué se ve, qué produce esa decisión y cómo demostrar que algo causó un cambio."},
    {"id": "proyecto", "title": "Proyecto integrador", "from": 12, "to": 12, "color": "#C94A1F",
     "intro": "Todo junto: el análisis de Frances, con respuesta a las preguntas que la película deja abiertas."},
]
