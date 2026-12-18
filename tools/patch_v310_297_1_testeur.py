#!/usr/bin/env python3
# V310.297.1 · correctifs du Testeur (refus 295 du 18/12 8h31)
#  · les animations de salle, plage et rue reviennent au chargement d'avant (Poki seul en différé) : sportifs, baigneurs, salsa et street workout animés
#  · carte de l'adresse : « Demain : » passe à la ligne
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        raise SystemExit("compte %d au lieu de %d pour : %s" % (c, n, a[:90]))
    s = s.replace(a, b)

rep("""const mx = (PORTAL === "pk" || CGL.on ? new Promise(r_ => cgAfter(r_)) : Promise.resolve())""", """const mx = (PORTAL === "pk" ? new Promise(r_ => cgAfter(r_)) : Promise.resolve())""")
rep("""const nx = xd < 23 ? shT(` Demain : +${fmtSp(advGift(xd + 1))}\\u202f$, un peu plus chaque jour.`, ` Tomorrow: +$${fmt(advGift(xd + 1))}, a little more every day.`) : "";""",
    """const nx = xd < 23 ? shT(`<br>Demain : +${fmtSp(advGift(xd + 1))}\\u202f$, un peu plus chaque jour.`, `<br>Tomorrow: +$${fmt(advGift(xd + 1))}, a little more every day.`) : "";""")
open(P, "w", encoding="utf-8").write(s)
print("ok 297.1")
