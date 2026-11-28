# V310.139 (suite) · Thomas 16h01 : « s'assurer qu'on a suffisamment d'argent pour acheter la coupé néon au début… on n'est pas tout pile à 12 000… l'utilisateur va perdre patience »
# Jour 1 : à partir de 10 500 $, le bouton « Prendre ma coupé néon » apparaît ; s'il manque de l'argent, la remise du Jour 1 couvre la différence (1 500 $ au plus).
import os
R = os.getcwd(); p = os.path.join(R, "index.html"); s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    if s.count(a) != 1: raise SystemExit("REFUS : texte de départ trouvé %d fois : %s" % (s.count(a), a[:90]))
    s = s.replace(a, b); n += 1
rep('function coupeBuy() { const c = CARS.find(x => x.id === "coupe"); if (!c || !P || P.cars.includes("coupe") || P.cash < c.price) return; P.cash -= c.price;',
    'function coupeBuy() { const c = CARS.find(x => x.id === "coupe"); if (!c || !P || P.cars.includes("coupe")) return; const rem = coupeGoalOn() ? Math.min(1500, Math.max(0, c.price - P.cash)) : 0; if (P.cash + rem < c.price) return; /* V310.139 : remise du Jour 1 (1 500 $ au plus) */ if (rem > 0) { stat("coupe-remise"); setTimeout(() => help(`<b>Remise du Jour 1 :</b> −${fmtSp(rem)}\\u202f$`, 4), 600); } P.cash -= c.price - rem;')
rep('const can = P.cash >= cpr; $("coupeBtn")', 'const can = P.cash >= cpr - 1500; /* V310.139 : remise du Jour 1 */ $("coupeBtn")')
open(p, "w", encoding="utf-8").write(s); print("OK", n, "remplacements")
