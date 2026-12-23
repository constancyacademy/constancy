#!/usr/bin/env python3
# • Graphiste · Modèles 3D · ETO ciel étoilé [330 Néons] et TAP tapis de lumière [200 Néons], collection de prestige, prix validés par Thomas le 23.12.2026 à 14h07
#   python3 tools/patch_graphiste_prestige.py index.html
# Aucun fichier à fournir. Textes ajoutés dans assets/i18n (de, es, pt, ru). Marche avec et sans les habitacles détaillés (HAB).
# Témoins : ?eto=0 et ?tap=0 les retirent · ?eto=1 et ?tap=1 les montrent sans achat, pour essai. Rejoué, le script ne change rien (« déjà posé »).
import json, os, sys
if len(sys.argv) < 2:
    sys.exit("usage : patch_graphiste_prestige.py index.html")
p = sys.argv[1]
ici = os.path.dirname(os.path.abspath(__file__))
js = open(os.path.join(ici, "graphiste_prestige.js"), encoding="utf-8").read().rstrip("\n")
s = open(p, encoding="utf-8").read()
b0, b1 = "/* PRESTIGE:debut */\n", "/* PRESTIGE:fin */\n"
bloc = b0 + js + "\n" + b1
for besoin in ("function updateCamera(dt, follow) {", "function gadgetOnCar(id, car, tk, ctx) {", "function gFits(id, V) {", "function carBox("):
    assert s.count(besoin) == 1, "fonction attendue absente ou en double : " + besoin
reste = s.replace(s[s.index(b0):s.index(b1)], "") if b0 in s and b1 in s else s
for g in ('"g35"', '"g36"'):
    assert g not in reste, "l'identifiant " + g + " est déjà pris"
if b0 in s or b1 in s:
    assert s.count(b0) == 1 and s.count(b1) == 1, "bloc PRESTIGE en double ou incomplet"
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
N, D = "Starry ceiling", "Hundreds of stars light up your car's ceiling. See it in the interior view."
N2, D2 = "Carpet of light", "A carpet of light rolls out on the ground when you step out of your car."
T = {"de": ("Sternenhimmel", "Hunderte Sterne leuchten am Dachhimmel deines Autos. Zu sehen in der Innenansicht.", "Lichtteppich", "Ein Lichtteppich rollt sich am Boden aus, wenn du aus deinem Auto steigst."),
     "es": ("Techo estrellado", "Cientos de estrellas se encienden en el techo de tu coche. Míralo en la vista interior.", "Alfombra de luz", "Una alfombra de luz se despliega en el suelo cuando bajas de tu coche."),
     "pt": ("Teto estrelado", "Centenas de estrelas se acendem no teto do seu carro. Veja na visão interna.", "Tapete de luz", "Um tapete de luz se desenrola no chão quando você sai do carro."),
     "ru": ("Звёздный потолок", "Сотни звёзд загораются на потолке твоей машины. Смотри в виде из салона.", "Ковёр из света", "Ковёр из света раскатывается по земле, когда ты выходишь из машины.")}
dico = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
n = 0
for l, (a, b, c, e) in T.items():
    f = os.path.join(dico, l + ".json")
    if not os.path.isfile(f):
        print("dictionnaire absent : " + f)
        continue
    t = open(f, encoding="utf-8").read()
    d = json.loads(t)
    ajout = [(k, v) for k, v in ((N, a), (D, b), (N2, c), (D2, e)) if k not in d]
    if ajout:
        k = t.rindex("}")
        t = t[:k].rstrip() + "".join("," + json.dumps(x, ensure_ascii=False) + ":" + json.dumps(y, ensure_ascii=False) for x, y in ajout) + t[k:]
        json.loads(t)
        open(f, "w", encoding="utf-8").write(t)
        n += len(ajout)
print("ETO et TAP : %s · %d textes ajoutés" % (etat, n))
