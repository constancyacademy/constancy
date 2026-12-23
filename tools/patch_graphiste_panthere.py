#!/usr/bin/env python3
# • Graphiste · Modèles 3D · PANT panthère de compagnie [Collection de prestige, 600 Néons, prix validé par Thomas le 23.12.2026 à 14h07]
#   python3 tools/patch_graphiste_panthere.py index.html
# Fichier à fournir : assets/3d/lx3_panthere.glb (166 Ko, chargé seulement si le joueur la porte, l'essaie ou ouvre sa fiche). Textes ajoutés dans assets/i18n (de, es, pt, ru).
# Témoin : ?pant=0 la retire de la boutique et du jeu · ?pant=1 la montre sans achat, pour essai. Rejoué, le script ne change rien (« déjà posé »).
import json, os, sys
if len(sys.argv) < 2:
    sys.exit("usage : patch_graphiste_panthere.py index.html")
p = sys.argv[1]
ici = os.path.dirname(os.path.abspath(__file__))
js = open(os.path.join(ici, "graphiste_panthere.js"), encoding="utf-8").read().rstrip("\n")
s = open(p, encoding="utf-8").read()
b0, b1 = "/* PANT:debut */\n", "/* PANT:fin */\n"
bloc = b0 + js + "\n" + b1
for besoin in ("function shopFollowTick(t, dt) {", "function shopPreviewModel(g) {", "function pushSudBoxes(o) {", "function pushCsBoxes(o) {", "function collideBlocks(o, rad, swim) {"):
    assert s.count(besoin) == 1, "fonction attendue absente ou en double : " + besoin
assert '"g33"' not in s.replace(s[s.index(b0):s.index(b1)] if b0 in s else "\0", ""), "l'identifiant g33 est déjà pris"
if b0 in s or b1 in s:
    assert s.count(b0) == 1 and s.count(b1) == 1, "bloc PANT en double ou incomplet"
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
N, D = "Black panther", "She walks by your side, runs when you run and sits when you stop."
T = {"de": ("Schwarzer Panther", "Sie geht an deiner Seite, rennt, wenn du rennst, und setzt sich, wenn du stehen bleibst."),
     "es": ("Pantera negra", "Camina a tu lado, corre cuando corres y se sienta cuando te paras."),
     "pt": ("Pantera negra", "Ela anda ao seu lado, corre quando você corre e senta quando você para."),
     "ru": ("Чёрная пантера", "Она идёт рядом с тобой, бежит, когда ты бежишь, и садится, когда ты стоишь.")}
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
print("PANT : %s · %d textes ajoutés" % (etat, n))
if not os.path.isfile(os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "3d", "lx3_panthere.glb")):
    print("FICHIER MANQUANT à côté de index.html : assets/3d/lx3_panthere.glb")
