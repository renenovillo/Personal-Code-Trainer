"""Genera src/fde/content.json a partir de los archivos de esta carpeta.

Uso (desde la raíz del repo):  python3 content/fde/build.py
Luego verifica que cada solución corre y valida:  npm run verify:fde
"""
import json
import pathlib
import sys

AQUI = pathlib.Path(__file__).parent
sys.path.insert(0, str(AQUI))

from route import META, PHASES, WEEKS, C_INTERLUDE  # noqa: E402
import phase1, interlude, phase2, phase3, phase4  # noqa: E402

LESSONS = {}
for mod in (phase1, interlude, phase2, phase3, phase4):
    for n, lesson in mod.LESSONS.items():
        assert n not in LESSONS, f"semana {n} duplicada"
        LESSONS[n] = lesson


def phase_of(n):
    return next(p["id"] for p in PHASES if p["from"] <= n <= p["to"])


weeks = []
ids = set()
for n, theme, learn, deliverable in WEEKS:
    lesson = LESSONS.get(n)
    assert lesson, f"falta la lección de la semana {n}"
    assert 1 <= len(lesson["theory"]) <= 5, f"semana {n}: la teoría va en 1 a 5 bullets"
    for item in lesson["items"]:
        assert item["id"] not in ids, f"id repetido: {item['id']}"
        ids.add(item["id"])
    weeks.append({
        "n": n,
        "phase": phase_of(n),
        "theme": theme,
        "learn": learn,
        "deliverable": deliverable,
        "theory": lesson["theory"],
        "items": lesson["items"],
    })

assert [w["n"] for w in weeks] == list(range(1, 25)), "deben ser exactamente 24 semanas"

data = {**META, "phases": PHASES, "weeks": weeks, "cInterlude": C_INTERLUDE}
destino = AQUI.parent.parent / "src" / "fde" / "content.json"
destino.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# Resumen mínimo que la app carga siempre (el contenido completo se carga bajo demanda).
resumen = {"weeks": len(weeks), "items": len(ids), "start": META["start"], "title": META["title"]}
(destino.parent / "summary.json").write_text(json.dumps(resumen, ensure_ascii=False) + "\n", encoding="utf-8")

kinds = {}
for w in weeks:
    for it in w["items"]:
        k = it["kind"] if it["kind"] == "quiz" else f"{it['kind']}:{it['runner']}"
        kinds[k] = kinds.get(k, 0) + 1
print(f"OK → {destino.relative_to(AQUI.parent.parent)} · {len(ids)} ítems · " + ", ".join(f"{k}={v}" for k, v in sorted(kinds.items())))
