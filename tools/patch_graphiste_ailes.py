#!/usr/bin/env python3
# • Graphiste · Modèles 3D · PAP portières en ailes de papillon [Collection de prestige, 600 Néons, prix validé par Thomas le 23.12.2026 à 14h07]
#   python3 tools/patch_graphiste_ailes.py index.html
# Aucun fichier à fournir. Demande les portières de la 323 (GDOOR, gdOpen). Textes ajoutés dans assets/i18n (de, es, pt, ru).
# Témoin : ?pap=0 les retire · ?pap=1 les montre sans achat, pour essai. Rejoué, le script ne change rien (« déjà posé »).
import json, os, sys
if len(sys.argv) < 2:
    sys.exit("usage : patch_graphiste_ailes.py index.html")
p = sys.argv[1]
ici = os.path.dirname(os.path.abspath(__file__))
js = open(os.path.join(ici, "graphiste_ailes.js"), encoding="utf-8").read().rstrip("\n")
s = open(p, encoding="utf-8").read()
b0, b1 = "/* PAP:debut */\n", "/* PAP:fin */\n"
bloc = b0 + js + "\n" + b1
for besoin in ("function gdOpen(h0, mesh) {", "function gdSet(D, k) {", "function gdEnd(D) {", "function gstTick(dt) {", "function* gdCutJ(w, b, key) {", "function makeDoor(mesh) {", "function gadgetOnCar(id, car, tk, ctx) {", "function gFits(id, V) {"):
    assert s.count(besoin) == 1, "fonction attendue absente ou en double : " + besoin
assert '"g34"' not in s.replace(s[s.index(b0):s.index(b1)] if b0 in s else "\0", ""), "l'identifiant g34 est déjà pris"
if b0 in s or b1 in s:
    assert s.count(b0) == 1 and s.count(b1) == 1, "bloc PAP en double ou incomplet"
    a, b = s.index(b0), s.index(b1) + len(b1)
    etat = "déjà posé" if s[a:b] == bloc else "remplacé"
    s = s[:a] + bloc + s[b:]
else:
    anc = "function shopApply(which) {"
    assert s.count(anc) == 1, "ancre shopApply introuvable ou en double"
    k = s.index(anc)
    s = s[:k] + bloc + s[k:]
    etat = "posé"
if etat != "déjà posé":
    open(p, "w", encoding="utf-8").write(s)
N, D = "Butterfly doors", "Both doors lift like wings when you walk up to your car."
T = {"de": ("Schmetterlingstüren", "Beide Türen heben sich wie Flügel, wenn du zu deinem Auto gehst."),
     "es": ("Puertas de mariposa", "Las dos puertas se levantan como alas cuando te acercas a tu coche."),
     "pt": ("Portas de borboleta", "As duas portas se erguem como asas quando você chega perto do carro."),
     "ru": ("Двери-бабочки", "Обе двери поднимаются, как крылья, когда ты подходишь к машине.")}
dico = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
n = 0
for l, (a, b) in T.items():
    f = os.path.join(dico, l + ".json")
    if not os.path.isfile(f):
        print("dictionnaire absent : " + f)
        continue
    t = open(f, encoding="utf-8").read()
    d = json.loads(t)
    ajout = [(k, v) for k, v in ((N, a), (D, b)) if k not in d]
    if ajout:
        k = t.rindex("}")
        t = t[:k].rstrip() + "".join("," + json.dumps(x, ensure_ascii=False) + ":" + json.dumps(y, ensure_ascii=False) for x, y in ajout) + t[k:]
        json.loads(t)
        open(f, "w", encoding="utf-8").write(t)
        n += len(ajout)
print("PAP : %s · %d textes ajoutés" % (etat, n))
