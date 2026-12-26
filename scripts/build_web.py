#!/usr/bin/env python3
"""Compacta episodes.json a la forma que consume la pagina y la inyecta en el HTML.

Los textos que build.py escribe en espanol viajan con su pareja inglesa
([espanol, ingles]) para que la pagina pueda cambiar de idioma sin reconstruir
los datos.
"""
import json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import i18n_en as en

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA, WEB = ROOT / "data", ROOT / "web"

d = json.loads((DATA / "episodes.json").read_text(encoding="utf-8"))
SRC_KEY = {"guide": "g", "plot": "p", "essential": "e", "lore": "l", "pbmarcy": "m"}
CAT_KEY = {"Required": "required", "Recommended": "recommended",
           "Esencial": "essential", "Opcional": "optional", "Trama": "plot",
           "Arco LSP": "lsp", "Arco PB/Marcy": "pbmarcy"}
KIND_KEY = {"": "", "no canónico": "nc", "nota": "note"}
ERAS = ["The Past", "The Present", "The Future", "Comic Timelines"]


def both(text):
    """Texto en los dos idiomas: [espanol, ingles], o tal cual si es igual."""
    if not text:
        return text
    translated = en.REASONS.get(text) or en.PEOPLE.get(text)
    return [text, translated] if translated else text


src = {SRC_KEY[k]: {"n": [v["name"], en.SOURCES[k]["name"]],
                    "a": [v["author"], en.SOURCES[k]["author"]],
                    "u": v["url"],
                    "d": [v["desc"], en.SOURCES[k]["desc"]]}
       for k, v in d["sources"].items()}

eps = []
for e in d["episodes"]:
    sc = e["scores"]
    eps.append({
        "s": e["season"],
        "n": e["number"],
        "t": e["title"],
        "d": e.get("airdate") or "",
        "r": e.get("runtime") or 11,
        "o": (e.get("overview") or "")[:400],
        "i": sc.get("imdb", {}).get("raw"),
        "iv": sc.get("imdb", {}).get("votes"),
        "sg": sc.get("seriesgraph", {}).get("raw"),
        "sv": sc.get("seriesgraph", {}).get("votes"),
        "oa": sc.get("overlyanimated", {}).get("raw"),
        "op": sc.get("overlyanimated", {}).get("rank"),
        "avg": e["score_avg"],
        "min": e["score_min"],
        "lc": e["lore_citations"],
        "lev": e["lore_events"],
        "lore": e["lore"],
        "f": 1 if e.get("guide_filler") else 0,
        "req": 1 if e["required"] else 0,
        "nr": e["rec_count"],
        "recs": [[SRC_KEY[r["source"]], CAT_KEY[r["category"]], both(r["reason"]), both(r["voice"])]
                 for r in e["recs"]],
    })

payload = {
    "src": src,
    # los pasajes van una sola vez y cada episodio guarda sus índices: un mismo
    # pasaje se apoya de media en dos episodios distintos
    "pas": [[p["era"], p["date"], p["event"], p["text"], p["speaker"],
             1 if p["quote"] else 0, KIND_KEY[p["kind"]]]
            for p in d["passages"]],
    "eras": ERAS,
    "eps": eps,
}
WEB.mkdir(exist_ok=True)
blob = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
(WEB / "data.json").write_text(blob, encoding="utf-8")

tpl = (WEB / "template.html").read_text(encoding="utf-8")
body = tpl.replace("/*__DATA__*/null", blob)

# artifact.html va sin doctype ni <html>: el publicador pone su propia envoltura
(WEB / "artifact.html").write_text(body, encoding="utf-8")

# index.html es el fichero que se abre en el navegador desde el disco. HTML5
# permite omitir <head> y <body>: el parser los infiere y coloca cada etiqueta
# donde toca, asi que el template sirve tal cual para las dos salidas.
head = ('<!DOCTYPE html>\n<html lang="es">\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n')
(WEB / "index.html").write_text(head + body + "\n</html>\n", encoding="utf-8")

print(f"data.json {len(blob)//1024} KB")
print(f"web/index.html {(WEB / 'index.html').stat().st_size//1024} KB")
print(f"web/artifact.html {(WEB / 'artifact.html').stat().st_size//1024} KB")
