#!/usr/bin/env python3
# V310.322.2 · Mesure ?fps=1 : lignes entières dans les 40 caractères gardés par la feuille (demande du coordinateur, 23.12.2026 17h16)
#
# Constat : avec un numéro en « .1 » ou « .2 », l'étiquette passait de « iph322 » à « iph322_1 » et la ligne des dessins perdait son dernier
# champ. Même avec « iph322 », cette ligne faisait 41 caractères dans le cas courant (dernier chiffre coupé).
#   1. Étiquette : appareil + chiffres de la version, sans séparateur. 310.322.2 donne « iph3222 » (7 caractères au lieu de 8).
#   2. Lignes fpsd et fpsh : plus de tiret entre les champs (chaque champ reste une lettre suivie de chiffres, dans le même ordre).
#        fpsd-iph3222-w1d650p160l35v55t850f10   36 caractères dans le cas courant, 41 au pire (tous les champs à leur longueur maximale)
#        fpsh-iph3222-w1m412g7p3t2e4q0o1        31 caractères dans le cas courant, 39 au pire
#      La ligne fpsq ne change pas de forme : fpsq-iph3222-jeu-min15-moy45-w1-c8-r6-applegpu (40 caractères au pire avant le nom de la puce).
# Liens d'essai ?fps=1 seulement. Rien ne change dans le jeu ni dans le panneau affiché.
#
# usage : python3 tools/patch_v310_322_2_mesure.py index.html   (après tools/patch_v310_322_mesure.py)
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:100])
    s = s.replace(a, b)


rep('return d + String(GAME_V).replace(/^\\d+\\./, "").replace(/[^0-9]+/g, "_"); }',
    'return d + String(GAME_V).replace(/^\\d+\\./, "").replace(/[^0-9]+/g, ""); /* V310.322.2 : chiffres seuls, étiquette plus courte */ }')
rep('d: w + "-d" + Math.round(FPSL.ds / n) + "-p" + Math.round(pr * 100) + "-l" + Math.round(FPSL.nl / n * 100) + "-v" + Math.round((G.viewK || 1) * 100) + "-t" + Math.round((FPSL.ts || 0) / n / 1000) + "-f" + fx + ng,',
    'd: w + "d" + Math.round(FPSL.ds / n) + "p" + Math.round(pr * 100) + "l" + Math.round(FPSL.nl / n * 100) + "v" + Math.round((G.viewK || 1) * 100) + "t" + Math.round((FPSL.ts || 0) / n / 1000) + "f" + fx + ng, /* V310.322.2 : champs collés, la ligne tient dans les 40 caractères gardés */')
rep('h: w + "-m" + Math.round(FPSL.mx || 0) + "-g" + (FPSL.hg || 0) + "-p" + (FPSL.hp || 0) + "-t" + (FPSL.ht || 0) + "-e" + (FPSL.he || 0) + "-q" + (FPSL.hq || 0) + "-o" + (FPSL.ho || 0) };',
    'h: w + "m" + Math.round(FPSL.mx || 0) + "g" + (FPSL.hg || 0) + "p" + (FPSL.hp || 0) + "t" + (FPSL.ht || 0) + "e" + (FPSL.he || 0) + "q" + (FPSL.hq || 0) + "o" + (FPSL.ho || 0) };')

open(p, "w", encoding="utf-8").write(s)
print("mesure 322.2 : étiquette courte, lignes fpsd et fpsh collées")
