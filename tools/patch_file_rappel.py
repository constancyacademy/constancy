#!/usr/bin/env python3
# FILE · L1f point c · Le rappel « Reste appuyé… Suis la flèche violette » ne s'affiche plus pendant un tonneau
# Usage : python3 tools/patch_file_rappel.py index.html
# Défaut vu dans du validé, oui de Thomas du 23.12 à 10h04 (« oui à tout », point D du bilan).
# Avant : Pendant un tonneau la vitesse est tenue à 0 (jusqu'à 8,6 s), le jeu croyait le joueur à l'arrêt et affichait
# le rappel des 2e et 3e commandes (8 s à l'arrêt) au milieu du tonneau.
# Après : Le temps à l'arrêt repart de zéro tant que la voiture fait un tonneau. Rien d'autre ne change.
# Témoin : ?rappelroll=0 remet l'ancien comportement. 0 dessin, 0 texte neuf.
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "FILE · L1f c" in s:
    print("L1f c : déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

rep('if (!still || !R3A.i0) R3A.i0 = nw; R3A.idle = (nw - R3A.i0) / 1000;',
    r'if (R3A.rr == null) R3A.rr = !/[?&]rappelroll=0\b/.test(location.search); /* FILE · L1f c : un tonneau n' + "'" + r'est pas un arrêt, le rappel attend que la voiture soit retombée · ?rappelroll=0 remet l' + "'" + r'ancien comportement */ if (!still || !R3A.i0 || (R3A.rr && window.__ROLL && window.__ROLL.on)) R3A.i0 = nw; R3A.idle = (nw - R3A.i0) / 1000;')

open(p, "w", encoding="utf-8").write(s)
print("L1f c : posé (1 remplacement) · témoin ?rappelroll=0")
