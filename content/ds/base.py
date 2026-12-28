"""Constructores de la Ruta de Ciencia de Datos. Reutiliza los de la Ruta FDE con otro prefijo."""
import pathlib
import sys
import textwrap

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "fde"))
import helpers  # noqa: E402

helpers.PREFIX = "ds-"


def ex(id_, prompt, src, h1, h2, h3, xp=20):
    """Ejercicio de Python: la solución se escribe una vez y ⟦…⟧ marca lo que completa el estudiante."""
    return helpers.fx("python", id_, prompt, src, [h1, h2, h3], xp=xp)


def quiz(id_, prompt, options, explain, snippet=None, lang=None):
    """La PRIMERA opción es la correcta: la app baraja el orden al mostrarla."""
    return helpers.quiz(id_, prompt, options, 0, explain, snippet=snippet, lang=lang)


def lesson(title, minutes, concepts, items, example=None, bridge=None, real=None):
    """bridge: (título, encabezado_izq, encabezado_der, filas) · real: (título, texto, [claves de SOURCES])"""
    l = helpers.lesson(title, minutes, concepts, items, example=example)
    if bridge:
        t, izq, der, filas = bridge
        l["bridge"] = {"title": t, "base": izq, "other": der, "rows": [list(f) for f in filas]}
    if real:
        t, texto, fuentes = real
        l["real"] = {"title": t, "body": textwrap.dedent(texto).strip(), "sources": fuentes}
    return l


def ticket(id_, title, quien, canal, mensaje, criterios, prompt, src, h1, h2, h3, xp=60):
    from meta import CAST
    return helpers.scenario("python", id_, title,
                            {"de": quien, "rol": CAST[quien], "canal": canal, "mensaje": mensaje, "criterios": criterios},
                            prompt, src, [h1, h2, h3], xp=xp)
