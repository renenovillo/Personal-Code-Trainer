"""Constructores compactos para el contenido de la Ruta FDE.

Cada función devuelve un dict con la misma forma que usa la app (ver SCHEMA_SPEC en
src/App.jsx), más `kind` (ex | case | quiz) y `runner` (python | sql | ts | none).
Los ids se prefijan con "fde-" para no chocar con el contenido SQL/Python existente.
"""
import textwrap

PREFIX = "fde-"  # otra ruta puede cambiarlo antes de crear sus ítems (ver content/ds/base.py)


def code(s: str, trailing_newline: bool = True) -> str:
    s = textwrap.dedent(s).strip("\n")
    return s + "\n" if trailing_newline and s else s


def _ex(kind, runner, id_, prompt, starter, solution, hints, xp, setup=None, title=None, context=None):
    assert len(hints) == 3, f"{id_}: las pistas van siempre en 3 fases"
    item = {
        "kind": kind,
        "runner": runner,
        "id": PREFIX + id_,
        "prompt": prompt,
        "starter": code(starter),
        "solution": code(solution, trailing_newline=False),
        "hints": hints,
        "check": "sqlresult" if runner == "sql" else "stdout",
        "xp": xp,
    }
    if setup:
        item["setup"] = code(setup, trailing_newline=False)
    if title:
        item["title"] = title
        item["context"] = context
    return item


def py(id_, prompt, starter, solution, hints, xp=25):
    return _ex("ex", "python", id_, prompt, starter, solution, hints, xp)


def ts(id_, prompt, starter, solution, hints, xp=25):
    return _ex("ex", "ts", id_, prompt, starter, solution, hints, xp)


def sql(id_, prompt, starter, solution, hints, setup, xp=25):
    return _ex("ex", "sql", id_, prompt, starter, solution, hints, xp, setup=setup)


def case(runner, id_, title, context, prompt, starter, solution, hints, setup=None, xp=60):
    return _ex("case", runner, id_, prompt, starter, solution, hints, xp, setup=setup, title=title, context=context)


def quiz(id_, prompt, options, answer, explain, snippet=None, lang=None, xp=15):
    assert 0 <= answer < len(options), id_
    item = {
        "kind": "quiz",
        "runner": "none",
        "id": PREFIX + id_,
        "prompt": prompt,
        "options": options,
        "answer": answer,
        "explain": explain,
        "xp": xp,
    }
    if snippet:
        item["code"] = code(snippet, trailing_newline=False)
        item["lang"] = lang or "texto"
    return item


# ───────────────────── Lecciones de fundamentos (v2) ─────────────────────
import re as _re

PLACEHOLDER = {"python": "...", "ts": "/* tu código */", "bash": "# escribe aquí", "yaml": "# completa aquí", "sql": ""}


def blank(src: str, runner: str):
    """La solución se escribe una vez con ⟦…⟧ marcando lo que el estudiante debe escribir.
    Devuelve (starter, solution): el starter reemplaza cada ⟦…⟧ por un marcador."""
    src = code(src)
    starter = _re.sub(r"⟦.*?⟧", PLACEHOLDER[runner], src, flags=_re.S)
    solution = src.replace("⟦", "").replace("⟧", "")
    return starter, solution


def fx(runner, id_, prompt, src, hints, xp=20, setup=None, files=None, after=None):
    """Ejercicio a partir de una plantilla con ⟦…⟧."""
    starter, solution = blank(src, runner)
    item = _ex("ex", runner, id_, prompt, starter, solution, hints, xp, setup=setup)
    if runner in ("bash", "yaml"):
        item["check"] = "stdout"
    if files:
        item["files"] = {k: code(v) for k, v in files.items()}
    if after:
        item["after"] = after
    return item


def scenario(runner, id_, title, ticket, prompt, src, hints, xp=60, setup=None, files=None, after=None):
    """Escenario realista: un ticket del cliente + un ejercicio. ticket = dict(de, rol, canal, mensaje, criterios)."""
    starter, solution = blank(src, runner)
    item = _ex("case", runner, id_, prompt, starter, solution, hints, xp, setup=setup,
               title=title, context=ticket["mensaje"])
    item["ticket"] = ticket
    if runner in ("bash", "yaml"):
        item["check"] = "stdout"
    if files:
        item["files"] = {k: code(v) for k, v in files.items()}
    if after:
        item["after"] = after
    return item


def lesson(title, minutes, concepts, items, bridge=None, example=None):
    """Micro-lección: conceptos desde primeros principios → puente desde Python → ejemplo resuelto → práctica.
    concepts: [(título, texto)]; el texto admite `código` y **negritas**, párrafos separados por línea en blanco.
    bridge: (encabezado_otro_lenguaje, [(python, otro, nota)])
    example: dict(lang, code, notes=[(línea, explicación)])"""
    l = {"title": title, "minutes": minutes,
         "concepts": [{"title": t, "body": textwrap.dedent(b).strip()} for t, b in concepts],
         "items": items}
    if bridge:
        l["bridge"] = {"other": bridge[0], "rows": [list(r) for r in bridge[1]]}
    if example:
        l["example"] = {"lang": example["lang"], "code": code(example["code"], trailing_newline=False),
                        "notes": [list(n) for n in example.get("notes", [])]}
    return l


def take(id_):
    """Ubica dentro de una lección un ítem ya existente (de phase*.py / interlude.py)."""
    return {"_take": "fde-" + id_}
