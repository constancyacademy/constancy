# • Graphiste · Modèles 3D · Pose d'un lot M3D dans index.html [Commun à tous les scripts patch_graphiste_m3d_*.py]
# Trois points touchés, rien d'autre :
#   1. le socle commun entre /* M3D:debut */ et /* M3D:fin */ (tools/graphiste_m3d.js), après le bloc LG6 s'il est posé, sinon après le bloc du rendu
#   2. le bloc du lot entre /* <LOT>:debut */ et /* <LOT>:fin */, juste après le socle
#   3. l'appel try { m3dTick(); } catch (e) {} dans renderFrame0x, juste après camShield()
# Chaque ancre doit exister une seule fois (assert). Rejoué, le script ne change rien et écrit « déjà posé ». Si un bloc a changé, il est remplacé.
import os


def _bloc(s, tag, js, ancres):
    b0, b1 = "/* %s:debut */" % tag, "/* %s:fin */" % tag
    bloc = b0 + "\n" + js + "\n" + b1 + "\n"
    if b0 in s or b1 in s:
        assert s.count(b0) == 1 and s.count(b1) == 1, "bloc %s en double ou incomplet" % tag
        a, b = s.index(b0), s.index(b1) + len(b1) + 1
        if s[a:b] == bloc:
            return s, "déjà posé"
        return s[:a] + bloc + s[b:], "remplacé"
    for anc in ancres:
        if s.count(anc) == 1:
            k = s.index(anc) + len(anc)
            return s[:k] + bloc + s[k:], "posé"
    raise AssertionError("ancre introuvable (ou en double) pour le bloc %s : %s" % (tag, " | ".join(a.strip() for a in ancres)))


def pose(path, tag, fichier_js, fichiers):
    here = os.path.dirname(os.path.abspath(__file__))
    lire = lambda n: open(os.path.join(here, n), encoding="utf-8").read().rstrip("\n")
    s = open(path, encoding="utf-8").read()
    s0 = s
    s, e1 = _bloc(s, "M3D", lire("graphiste_m3d.js"), ["/* LG6:fin */\n", "/* GFX:fin */\n"])
    s, e2 = _bloc(s, tag, lire(fichier_js), ["/* M3D:fin */\n"])
    appel = "try { m3dTick(); } catch (e) {}"
    if appel in s:
        assert s.count(appel) == 1, "appel m3dTick en double"
        e3 = "déjà posé"
    else:
        a = "camShield(); /* V310.249b */"
        assert s.count(a) == 1, "ancre de renderFrame0x introuvable (ou en double)"
        k = s.index(a) + len(a)
        s = s[:k] + " " + appel + s[k:]
        e3 = "posé"
    if s != s0:
        open(path, "w", encoding="utf-8").write(s)
    racine = os.path.dirname(os.path.abspath(path))
    manque = [f for f in fichiers if not os.path.isfile(os.path.join(racine, f))]
    poids = sum(os.path.getsize(os.path.join(racine, f)) for f in fichiers if f not in manque)
    print("%s : socle %s · bloc %s · appel %s · %d fichiers, %d Ko" % (tag, e1, e2, e3, len(fichiers) - len(manque), round(poids / 1024)))
    if manque:
        print("FICHIERS MANQUANTS à côté de index.html : " + ", ".join(manque))
    return s != s0
