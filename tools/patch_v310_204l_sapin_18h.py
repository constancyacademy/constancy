#!/usr/bin/env python3
"""V310.204l · Noël lot 1, idée 5 : le grand sapin s'allume chaque soir à 18 h (heure du jeu) avec des clochettes,
s'éteint à 7 h · un seul message par jour, seulement si le joueur est à moins de 600 m.
+ dictionnaires : l'annonce du sapin dit « à l'est du Dépôt » depuis 204h (la traduction suivait l'ancienne phrase « au sud »)."""
import sys, json, os
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
R = os.path.dirname(os.path.abspath(p))
s = open(p, encoding="utf-8").read()
a = 'if (XM.lights) { const k = Math.floor(T * 1.6) % 4; XM.lights.forEach((m, i) => { m.visible = i !== k || Math.sin(T * 9) < 0.5; }); }'
b = ('{ const h = hourNow(), lit = h >= 18 || h < 7, o0 = G.onFoot ? G.me : G.car; if (lit !== XM.lit) { const was = XM.lit; XM.lit = lit; if (lit && was === false && !G.inside && !CINE.on && Math.hypot(o0.x - XM.X, o0.z - XM.Z) < 600) { try { beep([[1568, .09], [1318, .09], [1568, .09], [1318, .09], [2093, .32]], "triangle", .045); } catch (e) {} stat("noel-allumage"); if (P && !CREATOR && P.xmasL !== todayStr()) { P.xmasL = todayStr(); notify("gold", "🎄 <b>18 h : le grand sapin s\'allume.</b> Il est dans le parc à l\'est du Dépôt.", 6); } } } } /* V310.204l : allumage à 18 h, extinction à 7 h */\n'
     '  if (XM.lights) { const k = Math.floor(T * 1.6) % 4; XM.lights.forEach((m, i) => { m.visible = !!XM.lit && (i !== k || Math.sin(T * 9) < 0.5); }); }')
if b not in s:
    assert s.count(a) == 1, "lumières du sapin"; s = s.replace(a, b)
open(p, "w", encoding="utf-8").write(s)
if os.path.basename(p) == "index.html" and os.path.isdir(os.path.join(R, "assets", "i18n")):
    D = os.path.join(R, "assets", "i18n")
    def upd(f, fn):
        q = os.path.join(D, f); d = json.load(open(q, encoding="utf-8")); fn(d); json.dump(d, open(q, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    def en(d):
        d.pop("est dans le parc juste au sud du Dépôt. Un cadeau t'attend dessous chaque jour.", None)
        d["est dans le parc juste à l'est du Dépôt. Un cadeau t'attend dessous chaque jour."] = "is in the park just east of the Depot. A gift waits under it every day."
        d["# h : le grand sapin s'allume."] = "#:00: the big tree lights up."
        d["Il est dans le parc à l'est du Dépôt."] = "It's in the park east of the Depot."
    T = {"es": ("está en el parque, justo al este del Depósito. Cada día te espera un regalo debajo.", "#:#: se enciende el gran árbol.", "Está en el parque al este del Depósito."),
         "pt": ("está no parque, logo a leste do Depósito. Todo dia tem um presente te esperando embaixo.", "#:#: a grande árvore acende.", "Fica no parque a leste do Depósito."),
         "de": ("steht im Park gleich östlich vom Depot. Jeden Tag wartet ein Geschenk darunter.", "#:# Uhr: Der große Baum leuchtet auf.", "Er steht im Park östlich vom Depot.")}
    upd("en.json", en)
    for l, (t1, t2, t3) in T.items():
        def f2(d, t1=t1, t2=t2, t3=t3):
            d.pop("is in the park just south of the Depot. A gift waits under it every day.", None)
            d["is in the park just east of the Depot. A gift waits under it every day."] = t1
            d["#:#: the big tree lights up."] = t2
            d["It's in the park east of the Depot."] = t3
        upd(l + ".json", f2)
    for l, v in {"es": "Misión #", "pt": "Missão #"}.items():
        upd(l + ".json", lambda d, v=v: d.setdefault("Mission #", v))
# index.html : la 2e langue (es, pt, de) traduit aussi par morceaux (« Mission 2 · Change cars. » → « Misión 2 · Cambiar de coche. ») · fait à la main dans trText, marqué V310.204l
print("204l ok")
