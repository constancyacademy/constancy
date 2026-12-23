#!/usr/bin/env python3
# PR13 · « Le Rex s'échappe » en 4e mission du Jour 1 au lieu de la 8e (oui de Thomas du 23.12.2026 à 10h04).
#   Si le Rex n'est pas prêt à la 4e (modèle, distance), il est retenté aux suivantes. ?pr13=0 = en 8e, comme avant.
# usage : python3 tools/patch_missions_pr13.py index.html
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "missions"))
from commun import poser

poser("PR13", "const M13 =", [
    ("""if (J1S.k === J1S.N - 1 && j1sCan("rex", now)) return "rex";""", """if (J1S.k >= M13 && j1sCan("rex", now)) return "rex"; /* PR13 */"""),
    ("const J1S_ROT = [", """const M13 = /[?&]pr13=0\\b/.test(location.search) ? J1S.N - 1 : 3; /* PR13 (Thomas, 23.12.2026) : le Rex s'échappe dès la 4e mission de la suite du Jour 1 */
const J1S_ROT = ["""),
])
