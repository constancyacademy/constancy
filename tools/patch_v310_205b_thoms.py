#!/usr/bin/env python3
"""V310.205b (expert jeu, 7/12 10h45) · Règle de Thomas : jamais son vrai prénom affiché en jeu (« Thoms » ou rien).
Remplace les 4 textes visibles (panneau « THOMAS · LE DÉVELOPPEUR », sous-titre « Je suis Thomas. », talkie « Thomas · Canal 1 »,
« Thomas t'a laissé son talkie-walkie. ») dans index.html et dans les clés ET valeurs des 4 fichiers assets/i18n.
Les noms de stats (« Message de Thomas »), les commentaires et les noms de variables ne s'affichent pas et restent.
Usage (racine du dépôt) : python3 tools/patch_v310_205b_thoms.py
"""
import sys, json, os
root = sys.argv[1] if len(sys.argv) > 1 else "."
H = [("THOMAS · LE DÉVELOPPEUR", "THOMS · LE DÉVELOPPEUR", 1), ("Je suis Thomas.", "Je suis Thoms.", 1),
     ("<b>Thomas · Canal 1</b>", "<b>Thoms · Canal 1</b>", 1), ("Thomas t'a laissé son talkie-walkie.", "Thoms t'a laissé son talkie-walkie.", 1)]
p = os.path.join(root, "index.html"); s = open(p, encoding="utf-8").read()
for a, b, n in H:
    c = s.count(a)
    if c != n: sys.exit("ECHEC index.html : %d occurrence(s) de %s (attendu %d)" % (c, a, n))
    s = s.replace(a, b)
open(p, "w", encoding="utf-8").write(s)
J = [("Je suis Thomas.", "Je suis Thoms."), ("I'm Thomas.", "I'm Thoms."), ("Soy Thomas.", "Soy Thoms."), ("Eu sou o Thomas.", "Eu sou o Thoms."),
     ("Ich bin Thomas.", "Ich bin Thoms."), ("Thomas t'a laissé", "Thoms t'a laissé"), ("Thomas left you", "Thoms left you"),
     ("Thomas te dejó", "Thoms te dejó"), ("Thomas deixou", "Thoms deixou"), ("Thomas hat dir", "Thoms hat dir"),
     ("Thomas · ", "Thoms · "), ("THOMAS · ", "THOMS · ")]
for l in ("en", "es", "pt", "de"):
    f = os.path.join(root, "assets", "i18n", l + ".json"); t = open(f, encoding="utf-8").read(); n0 = 0
    for a, b in J:
        n0 += t.count(a); t = t.replace(a, b)
    json.loads(t)  # le fichier reste du JSON valide
    open(f, "w", encoding="utf-8").write(t); print(l, n0, "remplacements")
print("OK index.html", len(H))
