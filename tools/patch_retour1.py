#!/usr/bin/env python3
# RETOUR1 · Un paiement donne ses Néons une seule fois, constancy.fr seulement (défaut trouvé par le • Testeur le 01.01.2027)
#   python3 tools/patch_retour1.py index.html     (relançable) · La correction seule, sans l'écran d'achat ni les pages de la vente (tools/patch_vente1.py les contient toutes)
# tools/vente/retour.js prend la place du retour de Stripe. L'ancien code, gardé dans tools/vente/retour.ancien.js, est remis par tools/mkportail.py dans tous les zips.
import sys, os
f = sys.argv[1]; s = open(f, encoding="utf-8").read(); V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vente")
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:120]); s = s.replace(a, b)
if "/*@SITE-RETOUR*/" not in s:
    assert s.count("/* V310.251b · retour de Stripe") == 1; a = s.index("/* V310.251b · retour de Stripe"); b = s.index("/*@SANS-ACHAT:", a); assert b - a < 6000
    open(V + "/retour.ancien.js", "w", encoding="utf-8").write(s[a:b]); s = s[:a] + "/*@SITE-RETOUR*/" + open(V + "/retour.js", encoding="utf-8").read().strip() + "/*@FIN-RETOUR*/" + s[b:]
    r('localStorage.setItem("cst-pay-pend", k.id); saveNow();', 'localStorage.setItem("cst-pay-pend", k.id); /*@SITE*/localStorage.setItem("cst-pay-pid", pid); /*@SINON::@*/saveNow();')
    r('&& !CREATOR && !PORTAL) return; try { const js = JSON.stringify(d);', '&& !CREATOR && !PORTAL) return; /*@SITE*/try { payRattrape(d); } catch (e) {} /*@SINON::@*/try { const js = JSON.stringify(d);')
    r('const js = JSON.stringify(d); try { if (old) localStorage.setItem("constancy-copie", old);', '/*@SITE*/paySuit(q, d); /*@SINON::@*/const js = JSON.stringify(d); try { if (old) localStorage.setItem("constancy-copie", old);')
    open(f, "w", encoding="utf-8").write(s)
print("RETOUR1 posé")
