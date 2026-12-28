"""Genera src/ds/content.json a partir de los archivos de esta carpeta.

Uso (desde la raíz del repo):  python3 content/ds/build.py
Luego verifica que cada solución corre y valida:  npm run verify:ds
"""
import importlib
import json
import pathlib
import re
import sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))

from meta import META, PHASES, SOURCES  # noqa: E402
import m00_04  # noqa: E402

MODULES = {**m00_04.MODULES, **{n: importlib.import_module(f"m{n:02d}").MODULE for n in range(5, 13)}}
assert sorted(MODULES) == list(range(13)), "deben ser los módulos 0 a 12"

# Librerías que Pyodide descarga la primera vez (la app avisa antes de ejecutar).
LIBS = {"numpy": "NumPy", "pandas": "pandas", "sklearn": "scikit-learn"}


def libs(codigo):
    return [n for m, n in LIBS.items() if re.search(rf"^\s*(import|from) {m}\b", codigo, re.M)]


ids, modules = set(), []
for n in range(13):
    m = MODULES[n]
    items = [it for l in m["lessons"] for it in l["items"]] + [m["scenario"]]
    for it in items:
        assert it["id"].startswith(f"ds-m{n:02d}-"), it["id"]
        assert it["id"] not in ids, f"id repetido: {it['id']}"
        ids.add(it["id"])
        if it["kind"] != "quiz" and libs(it["solution"]):
            it["libs"] = libs(it["solution"])
    for l in m["lessons"]:
        for s in l.get("real", {}).get("sources", []):
            assert s in SOURCES, f"fuente desconocida: {s}"
    modules.append({"n": n, "phase": next(p["id"] for p in PHASES if p["from"] <= n <= p["to"]), **m, "items": items})

raiz = AQUI.parent.parent
data = {**META, "sources": SOURCES, "phases": PHASES, "modules": modules}
(raiz / "src/ds/content.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
resumen = {"title": META["title"], "modules": len(modules), "lessons": sum(len(m["lessons"]) for m in modules), "items": len(ids)}
(raiz / "src/ds/summary.json").write_text(json.dumps(resumen, ensure_ascii=False) + "\n", encoding="utf-8")
print("OK → src/ds/content.json ·", resumen)
