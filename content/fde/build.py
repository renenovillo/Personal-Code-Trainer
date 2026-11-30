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
import importlib  # noqa: E402

# Fundamentos (v2): lecciones por semana. Cada archivo exporta WEEKS = {n: {"lessons": [...], "scenario": ...}}
FUND = {}
for nombre in ("fund0", "fund1", "fund_c", "fund2", "fund3", "fund4"):
    try:
        mod = importlib.import_module(nombre)
    except ModuleNotFoundError:
        continue
    for n, w in mod.WEEKS.items():
        assert n not in FUND, f"fundamentos de la semana {n} duplicados"
        FUND[n] = w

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
    lesson = LESSONS.get(n, {"theory": [], "items": []})
    old = {it["id"]: it for it in lesson["items"]}
    fund = FUND.get(n)
    if fund:
        lessons, usados = [], set()
        for l in fund["lessons"]:
            items = []
            for it in l["items"]:
                if "_take" in it:
                    assert it["_take"] in old, f"semana {n}: take({it['_take']}) no existe en esa semana"
                    usados.add(it["_take"]); items.append(old[it["_take"]])
                else:
                    items.append(it)
            lessons.append({**l, "items": items})
        sobrantes = [it for i, it in old.items() if i not in usados]
        assert not sobrantes, f"semana {n}: ítems sin ubicar en una lección: {[it['id'] for it in sobrantes]}"
        scen = fund.get("scenario")
    else:
        lessons = [{"title": "Práctica", "minutes": 0, "concepts": [], "items": lesson["items"]}] if lesson["items"] else []
        scen = None
    flat = [it for l in lessons for it in l["items"]] + ([scen] if scen else [])
    assert flat, f"semana {n} sin práctica"
    for item in flat:
        assert item["id"] not in ids, f"id repetido: {item['id']}"
        ids.add(item["id"])
    weeks.append({
        "n": n,
        "phase": phase_of(n),
        "theme": theme,
        "learn": learn,
        "deliverable": deliverable,
        "theory": (fund or {}).get("summary") or lesson["theory"],
        "lessons": lessons,
        "scenario": scen,
        "items": flat,
    })

assert [w["n"] for w in weeks] == list(range(0, 25)), "deben ser la semana 0 y las 24 semanas"

data = {**META, "phases": PHASES, "weeks": weeks, "cInterlude": C_INTERLUDE}
destino = AQUI.parent.parent / "src" / "fde" / "content.json"
destino.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# Resumen mínimo que la app carga siempre (el contenido completo se carga bajo demanda).
resumen = {"weeks": len(weeks), "items": len(ids), "lessons": sum(len(w["lessons"]) for w in weeks), "start": META["start"], "title": META["title"]}
(destino.parent / "summary.json").write_text(json.dumps(resumen, ensure_ascii=False) + "\n", encoding="utf-8")

kinds = {}
for w in weeks:
    for it in w["items"]:
        k = it["kind"] if it["kind"] == "quiz" else f"{it['kind']}:{it['runner']}"
        kinds[k] = kinds.get(k, 0) + 1
print(f"OK → {destino.relative_to(AQUI.parent.parent)} · {resumen['lessons']} lecciones · {len(ids)} ítems · " + ", ".join(f"{k}={v}" for k, v in sorted(kinds.items())))
