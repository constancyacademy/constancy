#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · JOUR1 : le Jour 1 est réussi dès les 3 livraisons (retouche du validé, limitée à ce point, 27.12 à 17h27).
Avant : « Objectif manqué » avec 3 livraisons sur 3, à cause d'un Mentor jamais annoncé. Jour 1 seulement, les jours suivants ne changent pas.
?jour1=0 pour revenir. Usage : python3 tools/patch_v310_325_jour1.py index.html · rejouable."""
MARQUE = "const J1OK = "
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("""function goalsDone() { if (restDay()) return true; const t = OBJ[P.objective].t;""", """/* V310.325 (JOUR1) · au Jour 1, les 3 livraisons suffisent, et le Mentor n'est plus compté sans avoir été annoncé · ?jour1=0 */
const J1OK = !/[?&]jour1=0\\b/.test(location.search);
function objJour() { const t = OBJ[P.objective].t; if (!J1OK || !P || P.day !== 1) return t; return P.objective === "cash" || (P.counts.livraison || 0) >= 3 ? { livraison: 3 } : t; }
function goalsDone() { if (restDay()) return true; const t = objJour();""")
rep("const t = OBJ[P.objective].t", "const t = objJour()", 5)
s = s.replace("function objJour() { const t = objJour();", "function objJour() { const t = OBJ[P.objective].t;")
assert s.count("OBJ[P.objective].t") == 1 and s.count("const t = objJour()") == 5, (s.count("OBJ[P.objective].t"), s.count("const t = objJour()"))
open(f, "w", encoding="utf-8").write(s); print("posé")
