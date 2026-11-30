"""Constructores compactos para el contenido de la Ruta FDE.

Cada función devuelve un dict con la misma forma que usa la app (ver SCHEMA_SPEC en
src/App.jsx), más `kind` (ex | case | quiz) y `runner` (python | sql | ts | none).
Los ids se prefijan con "fde-" para no chocar con el contenido SQL/Python existente.
"""
import textwrap


def code(s: str, trailing_newline: bool = True) -> str:
    s = textwrap.dedent(s).strip("\n")
    return s + "\n" if trailing_newline and s else s


def _ex(kind, runner, id_, prompt, starter, solution, hints, xp, setup=None, title=None, context=None):
    assert len(hints) == 3, f"{id_}: las pistas van siempre en 3 fases"
    item = {
        "kind": kind,
        "runner": runner,
        "id": "fde-" + id_,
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
        "id": "fde-" + id_,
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
