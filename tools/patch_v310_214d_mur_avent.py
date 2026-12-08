# V310.214d · Expert jeu (7/12 23h46, tâche 4) · constancy.fr, mur de l'adresse : une raison concrète, bien visible, du 1er au 24 décembre
# Le gros titre devient « +5 000 $ offerts. » avec dessous « Reçois ta case de l'Avent chaque matin. » · rien d'autre ne change (champs, cases, moteur de sauvegarde) · stat mur-raison-avent
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = """  show(`<div class="panel eg"><div class="kicker avk"><i></i>${step ?"""
assert s.count(a) == 1
s = s.replace(a, """  { let xd = 0; try { xd = xmasDay(); } catch (e) {} if (xd >= 1 && xd <= 24) setTimeout(() => { try { const b = document.querySelector("#screen .egbig"); if (b && !b.__av) { b.__av = 1; b.innerHTML = "+5\\u202f000\\u202f$ offerts.<span>Reçois ta case de l'Avent chaque matin.</span>"; stat("mur-raison-avent"); } } catch (e) {} }, 0); } /* V310.214d */
""" + a)
open(p, "w", encoding="utf-8").write(s); print("214d ok")
