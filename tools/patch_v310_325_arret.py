#!/usr/bin/env python3
"""• Développeur · Missions, 27.12.2026 · ARRET1 : jamais de changement de voiture en roulant (règle de Thomas du 27.12, demandé par le • Planificateur).
· Coupé néon gagnée, voiture livrée depuis le téléphone, Constancy City prêtée 10 minutes : La voiture freine d'elle-même, s'arrête, puis on change sous un fondu.
· Fin du prêt : On attend que le joueur s'arrête, il n'est jamais freiné ni changé en route.
· « Ramène la Constancy City » abandonnée au volant : On s'arrête avant de retrouver sa voiture.
· Concession et Garage : Rien à changer, on y est déjà à l'arrêt.
· L'incendie de Mamie Josette : Jamais pendant un autre but, jamais dans les 45 s après une mission d'histoire (il part alors après la commande suivante).
À poser après patch_v310_325_propose.py. Aucun dessin en plus.
?arret=0 pour revenir. Usage : python3 tools/patch_v310_325_arret.py index.html assets/i18n · rejouable."""
MARQUE = "const ARR = "
import json, os, sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
d18 = sys.argv[2] if len(sys.argv) > 2 else "assets/i18n"
s = open(f, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

JS = r'''/* ---------- V310.325 · ARRET1 · ON S'ARRÊTE AVANT DE CHANGER DE VOITURE · ?arret=0 ---------- */
const ARR = { on: !/[?&]arret=0\b/.test(location.search), f: null, va: 0, ok: 0, dit: 0, pret: 0 };
function arrSien() { return !G.onFoot && !!carMesh && !!G.ride && G.ride.kind === "own"; }
function arrStop() { return Math.abs(G.car.v || 0) < 0.8 && !(G.car.air > 0); }
/* vrai : le changement attend l'arrêt, f sera appelée à ce moment-là · faux : il peut se faire tout de suite */
function arrVeut(f) { if (!ARR.on || CREATOR || ARR.va || G.onFoot || (!arrSien() && G.parked)) return false; if (ARR.f) return true; ARR.f = f; if (!arrStop()) help("<b>On s'arrête d'abord.</b> Ensuite, tu changes de voiture.", 4); return true; }
/* le changement, sous un fondu · la voiture reste à l'arrêt */
function arrFondu(f) { ARR.ok = 1; fade(() => { ARR.ok = 0; ARR.va = 1; try { f(); } finally { ARR.va = 0; } }); }
function arrTick(dt) { if (ARR.ok) { G.car.v = 0; return; } const f = ARR.f; if (!f || G.mode !== "play" || G.entering || G.saut || CINE.on || SCN.on) return;
  if (G.onFoot) { ARR.f = null; f(); return; } if (!arrSien() || G.car.air > 0) return; if (cvsFrein(dt)) { ARR.f = null; arrFondu(f); } }
'''
if MARQUE in s: print("déjà posé")
else:
    rep("/* le prêt de la Constancy City */\n", JS + "/* le prêt de la Constancy City */\n")
    # la coupé néon gagnée
    rep("if (P.cash + rem < c.price) return; /* V310.139", "if (P.cash + rem < c.price) return; if (arrVeut(coupeBuy)) return; /* V310.139")
    # une voiture du garage livrée depuis le téléphone
    rep("""if (!c || !P.cars.includes(c.id)) return;
    P.car = c.id; if (G.onFoot && G.parked)""", """if (!c || !P.cars.includes(c.id)) return; const livre = () => {
    P.car = c.id; if (G.onFoot && G.parked)""")
    rep("setCar(c.id); saveNow(); resume(); sfx.door();\n", "setCar(c.id); saveNow(); if (G.mode !== \"play\") resume(); sfx.door();\n")
    rep("""livrée ${G.onFoot ? "juste à côté de toi" : "sous tes roues"}. Bonne route.`, 5); }));""", """livrée ${G.onFoot ? "juste à côté de toi" : "sous tes roues"}. Bonne route.`, 5); }; if (arrVeut(livre)) resume(); else livre(); }));""")
    # la Constancy City prêtée : la prendre, puis la rendre
    rep("function srTake() { srOut(); if (!srDue() || G.onFoot || !G.ride || G.ride.kind !== \"own\") return;", "function srTake() { srOut(); if (!srDue() || G.onFoot || !G.ride || G.ride.kind !== \"own\") return; if (arrVeut(srTake)) return;")
    rep("!SR.el && !APL.el && !lcsHold()", "!SR.el && !ARR.f && !ARR.ok && !APL.el && !lcsHold()")
    rep("(R.t < -60 || (!G.mission && !ACT.on && !(PLX.s > 0)))) srBack();", "(R.t < -60 || (!G.mission && !ACT.on && !(PLX.s > 0)))) { if (!ARR.on) srBack(); else if (!ARR.ok && !SCN.on && G.mode === \"play\") { if (arrStop()) { if ((ARR.pret += dt) > 0.6) arrFondu(srBack); } else { ARR.pret = 0; if (!ARR.dit) { ARR.dit = 1; help(\"<b>Les 10 minutes sont passées.</b> Arrête-toi quand tu veux : On te rend ta voiture.\", 7); } } } }")
    # la mission 2 abandonnée au volant
    rep("else if (!CV.busy) { aplHide(); if (CVS.on) {", """else if (!CV.busy && ARR.on && CVS.on && CV.on === 2 && !G.onFoot && carMesh === CV.mesh) { if (G.mode === "play" && !(c.air > 0) && cvsFrein(dt)) { CV.busy = 1; aplHide(); arrFondu(() => { CV.busy = 0; if (CV.on === 2) { cvsIrisOff(); cvBack("abandon"); } }); } }
      else if (!CV.busy) { aplHide(); if (CVS.on) {""")
    rep("function cvTick(dt) { aplTick(dt);", "function cvTick(dt) { arrTick(dt); aplTick(dt);")
    # l'incendie
    rep("  if (n === 2 && !G.j1FeuDone && !(P.fire", "  if (n === 2 && !G.j1FeuDone && ARR.on && propCalme()) G.j1FeuPlus = 1; /* juste après une mission d'histoire : une commande d'abord */\n  else if ((n === 2 || G.j1FeuPlus) && !G.j1FeuDone && !(P.fire")
    rep("let ok = false; try { ok = fireStart(true); }", "let ok = false; G.j1FeuPlus = 0; try { ok = fireStart(true); }")
    rep("  if (!J1S.on) { if (!((G.j1N || 0) >= 3 && G.j1Arm))", "  if (G.j1FeuPlus && G.j1Arm) return; /* l'incendie remis passe avant la suite */\n  if (!J1S.on) { if (!((G.j1N || 0) >= 3 && G.j1Arm))")
    rep("function fireEligible() { return P &&", "function fireEligible() { return P && !(ARR.on && (REXE.on || VOL.on || actOn() || (CT.on && CT.fin == null) || (MET.on && MET.st !== \"fin\"))) &&")
    open(f, "w", encoding="utf-8").write(s); print("posé")

T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "patch_v310_325_arret.json"), encoding="utf-8"))
en = json.load(open(f"{d18}/en.json", encoding="utf-8")); n = 0
for l in ["en", "de", "es", "pt", "ru"]:
    p = f"{d18}/{l}.json"; d = json.load(open(p, encoding="utf-8")); brut = open(p, encoding="utf-8").read()
    for fr, t in T.items():
        k = fr if l == "en" else en.get(fr, t["en"]); v = en.get(fr, t["en"]) if l == "en" else t[l]
        if k not in d: d[k] = v; n += 1
    if l == "en": en = d
    ind = 1 if brut.startswith("{\n \"") else 0 if brut.startswith("{\n\"") else None
    sep = (",", ":") if '":"' in brut[:400] else None
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=ind, separators=sep) + ("\n" if brut.endswith("\n") else ""))
print("textes ajoutés", n)
