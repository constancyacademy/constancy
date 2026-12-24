#!/usr/bin/env python3
# V310.324 · CAMP (• Développeur · Campagne, R96 et R97) · parcelles clôturées avec leurs animaux, fleurs, potagers, petite ferme à visiter, fermiers et éoliennes en bois le long de la nationale et des chemins.
# Usage : python3 tools/patch_campagne.py index.html assets/i18n      (rejouable : « déjà posé », le module est remis à jour s'il a changé)
# Fichiers : assets/3d/campagne_veau.glb, campagne_poules.glb, campagne_epouvantail.glb. Témoin : ?campagne=0.
import json, os, re, sys

p = sys.argv[1]
I = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
ICI = os.path.dirname(os.path.abspath(__file__))
# français : anglais, allemand, espagnol, portugais, russe
T = {
    "LA PETITE FERME": ["THE LITTLE FARM", "DER KLEINE BAUERNHOF", "LA PEQUEÑA GRANJA", "A PEQUENA FAZENDA", "МАЛЕНЬКАЯ ФЕРМА"],
    "On entre, on regarde, on caresse": ["Come in, look around, say hello", "Reinkommen, schauen, streicheln", "Entra, mira y acaricia", "Entre, olhe e faça carinho", "Заходи, смотри, погладь"],
}


def dic():
    if not os.path.isdir(I):
        print("dictionnaires absents :", I)
        return
    for n, lg in enumerate(["en", "de", "es", "pt", "ru"]):
        f = os.path.join(I, lg + ".json")
        raw = open(f, encoding="utf-8").read()
        d = json.loads(raw)
        k = 0
        for fr, tr in T.items():
            key = fr if lg == "en" else tr[0]
            if key not in d:
                d[key] = tr[n]
                k += 1
        if k:  # même mise en forme que le fichier d'origine
            m = re.match(r"\{\n( +)", raw)
            t = json.dumps(d, ensure_ascii=False, indent=len(m.group(1))) if m else json.dumps(d, ensure_ascii=False, separators=(",", ":"))
            open(f, "w", encoding="utf-8").write(t + ("\n" if raw.endswith("\n") else ""))
        print(lg, ":", k, "textes ajoutés")


s = open(p, encoding="utf-8").read()
JS = open(os.path.join(ICI, "campagne.js"), encoding="utf-8").read()
A, Z = "/* CAMP:debut */\n", "/* CAMP:fin */\n"
assert JS.startswith(A) and JS.endswith(Z)
if A in s:
    assert s.count(A) == 1 and s.count(Z) == 1
    a, z = s.index(A), s.index(Z) + len(Z)
    if s[a:z] == JS:
        print("déjà posé")
    else:
        open(p, "w", encoding="utf-8").write(s[:a] + JS + s[z:])
        print("CAMP mis à jour")
    dic()
    sys.exit(0)
ANCRE = "// ---------- papiers qui s'envolent au passage des voitures\n"
assert s.count(ANCRE) == 1, "ancre des papiers introuvable ou en double"
for besoin in ("function updateCountry(dt) {", "function obstBar(x, z, w, d, a) {", "function obstNear(x, z, r) {", "function pk2Bag() {", "function crowdPerson(", "function glowTexture() {"):
    assert s.count(besoin) == 1, "attendu absent : " + besoin
s = s.replace(ANCRE, JS + ANCRE)
open(p, "w", encoding="utf-8").write(s)
print("CAMP posé : la campagne a ses parcelles et ses animaux (témoin ?campagne=0)")
dic()
