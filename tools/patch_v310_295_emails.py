#!/usr/bin/env python3
# V310.295 · plan adresses e-mail de constancy.fr (Marketeur, demande de Thomas du 17/12 23h54)
#  · point 3 : une raison de Noël sur la carte de l'adresse : la case de demain, avec son montant qui grandit chaque jour (rien sur le 24)
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        raise SystemExit("compte %d au lieu de %d pour : %s" % (c, n, a[:90]))
    s = s.replace(a, b)

rep("""if (xd >= 1 && xd <= 24) setTimeout(() => { try { const b = document.querySelector("#screen .egbig"); if (b && !b.__av) { b.__av = 1; b.innerHTML = "+5\\u202f000\\u202f$ offerts.<span>Reçois ta case de l'Avent chaque matin.</span>"; stat("mur-raison-avent"); } } catch (e) {} }, 0); }""",
    """if (xd >= 1 && xd <= 24) setTimeout(() => { try { const b = document.querySelector("#screen .egbig"); if (b && !b.__av) { b.__av = 1; const nx = xd < 23 ? shT(` Demain : +${fmtSp(advGift(xd + 1))}\\u202f$, un peu plus chaque jour.`, ` Tomorrow: +$${fmt(advGift(xd + 1))}, a little more every day.`) : ""; b.innerHTML = shT("+5\\u202f000\\u202f$ offerts.<span>Reçois ta case de l'Avent chaque matin." + nx + "</span>", "+$5,000 free.<span>Get your Advent box every morning." + nx + "</span>"); stat("mur-raison-avent"); } } catch (e) {} }, 0); } /* V310.295 : montant de la case de demain */""")
# point 4 (première pierre) : les animations de salle, plage et rue (0,9 Mo) ne se téléchargent plus pendant « La ville se construit » sur constancy.fr (comme sur Poki depuis la V310.143) : elles arrivent au début du rêve
rep("""const mx = (PORTAL === "pk" ? new Promise(r_ => cgAfter(r_)) : Promise.resolve())""", """const mx = (PORTAL === "pk" || CGL.on ? new Promise(r_ => cgAfter(r_)) : Promise.resolve())""")
open(P, "w", encoding="utf-8").write(s)
print("ok 295 emails")
