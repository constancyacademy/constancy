#!/usr/bin/env python3
"""V310.208d · CONCESSION DU TÉLÉPHONE : UNE CATÉGORIE PAR TYPE (bug 18 du gameplay de Thomas, 7/12 16h49 : bateaux et voitures mélangés)
Titre « Voitures » au-dessus des voitures (avant : les voitures sans titre, puis Deux-roues, Bateaux, Avions) · les 4 titres traduits (en, es, pt, de, ru : ils sortaient en français sur les plateformes).
Usage : python3 tools/patch_v310_208d_concession_categories.py index.html
"""
import sys, json, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html"); s = p.read_text(encoding="utf-8")
old = 'show(phoneFrame("Concession", `<h3>Concession · $${fmt(P.cash)}</h3>` + CARS.map('
new = 'show(phoneFrame("Concession", `<h3>Concession · $${fmt(P.cash)}</h3><h3 style="margin-top:10px">Voitures</h3>` + CARS.map('
assert s.count(old) == 1; s = s.replace(old, new); p.write_text(s, encoding="utf-8")
base = p.parent / "assets" / "i18n"
add = {"en": {"Voitures": "Cars", "Deux-roues": "Two-wheelers", "Bateaux": "Boats", "Avions": "Planes"},
       "es": {"Cars": "Coches", "Two-wheelers": "Dos ruedas", "Boats": "Barcos", "Planes": "Aviones"},
       "pt": {"Cars": "Carros", "Two-wheelers": "Duas rodas", "Boats": "Barcos", "Planes": "Aviões"},
       "de": {"Cars": "Autos", "Two-wheelers": "Zweiräder", "Boats": "Boote", "Planes": "Flugzeuge"},
       "ru": {"Cars": "Машины", "Two-wheelers": "Двухколёсные", "Boats": "Лодки", "Planes": "Самолёты"}}
for l, kv in add.items():
    f = base / f"{l}.json"; t = f.read_text(encoding="utf-8"); d = json.loads(t)
    new_ = {k: v for k, v in kv.items() if k not in d}
    if not new_: continue
    if t.startswith("{\n "): t = "{\n" + "".join(" " + json.dumps(k, ensure_ascii=False) + ": " + json.dumps(v, ensure_ascii=False) + ",\n" for k, v in new_.items()) + t[2:]
    else: t = "{" + "".join(json.dumps(k, ensure_ascii=False) + ":" + json.dumps(v, ensure_ascii=False) + "," for k, v in new_.items()) + t[1:]
    assert all(json.loads(t)[k] == v for k, v in new_.items()); f.write_text(t, encoding="utf-8")
print("OK V310.208d")
