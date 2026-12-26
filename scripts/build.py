"""Genera data/<asignatura>.json a partir de content/<asignatura>/<tema>.txt.

Uso: python3 scripts/build.py

Una ficha por línea, con los campos separados por | y \\n para los saltos de línea:
  Q|página|pregunta|correcta|incorrecta|incorrecta|explicación   pregunta de test
  X|página|pregunta|correcta|incorrecta|incorrecta|explicación   pregunta de examen real
  C|página|anverso|reverso                                       tarjeta

El progreso va ligado al id de cada ficha, que sale de su posición en el archivo:
añade siempre al final y no reordenes ni borres líneas.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREFIX = {"fisio": "fi", "psicopato": "pp", "memoria": "me"}
# PDF del que sale cada tema de Psicopatología
PDF = {1: 1, 2: 1, 3: 2, 4: 2, 5: 3, 6: 4, 7: 5, 8: 5, 9: 6, 10: 6, 11: 7}


def parse(subject, topic, path):
    count = {"Q": 0, "X": 0, "C": 0}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        where = f"{path.relative_to(ROOT)}:{number}"
        kind, page, *rest = [x.replace("\\n", "\n") for x in line.split("|")]
        if kind not in count or len(rest) != (2 if kind == "C" else 5):
            raise SystemExit(f"{where}: tipo o número de campos incorrecto")
        count[kind] += 1
        card = {"id": f"{PREFIX[subject]}{topic}{kind.lower()}{count[kind]}", "t": topic}
        if subject == "psicopato":
            card["f"] = f"PDF Tema {PDF[topic]}, diapositiva {page}"
        else:
            card["p"] = int(page)
        card["q"] = rest[0]
        if kind == "C":
            card["r"] = rest[1]
        else:
            if len(set(rest[1:4])) != 3:
                raise SystemExit(f"{where}: hay opciones repetidas")
            card["a"], card["e"] = rest[1:4], rest[4]
            if kind == "X":
                sin_fecha = subject == "psicopato" and topic == 1 and int(page) < 11
                card["x"] = "" if sin_fecha else "2025-2026"
        yield card


for folder in sorted((ROOT / "content").iterdir()):
    if not folder.is_dir():
        continue
    files = sorted(folder.glob("*.txt"), key=lambda p: int(p.stem))
    cards = [c for f in files for c in parse(folder.name, int(f.stem), f)]
    out = ROOT / "data" / f"{folder.name}.json"
    out.write_text("[\n" + ",\n".join(json.dumps(c, ensure_ascii=False) for c in cards) + "\n]\n", encoding="utf-8")
    print(f"{folder.name}: {len(cards)} fichas en {len(files)} temas")
