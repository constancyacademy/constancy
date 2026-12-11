# V310.244a · TÉLÉPHONES À 1-3 I/S (tâche 2 de l'Expert jeu, 10/12 15h25 · chez Y8 : 1, 3, 9, 10, 15 i/s sur des téléphones)
# Téléphone seulement. 5 s de mesure dès que la ville est finie (terres comprises, pour ne pas punir un téléphone correct pendant qu'il construit), au plus tôt à 10 s, au plus tard à 30 s, et tout de suite à 10 s si on est sous 8 i/s (aucun téléphone correct ne tombe si bas en construisant) :
#  · sous 20 i/s → palier 1 : définition 0,6, lueur coupée (elle ne revient pas)
#  · sous 12 i/s → palier 2 : définition 0,5 (aussi 10 s plus tard si on reste sous 12 après le palier 1)
# Rien ne disparaît (routes, mesas, Mont, palmiers, décor : tout reste) · la qualité automatique ne remonte pas au-dessus du palier · stat qualite-auto-<palier>.
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
a = '    if (!BUD.t15 && t >= 15) {'
b = ('    if (ph) { const avg = BUD.fps.length ? BUD.fps.reduce((a, b) => a + b, 0) / BUD.fps.length : 99, ready = !(typeof RGNL !== "undefined" && RGNL.r && !RGNL.done); if (ready && BUD.rdyT == null) BUD.rdyT = t; /* V310.244a */\n'
     '      if (!BUD.q1 && ((BUD.rdyT != null && t >= Math.max(10, BUD.rdyT + 5)) || t >= 30 || (t >= 10 && avg < 8))) { BUD.q1 = 1; BUD.q1t = t; if (avg < 20) qualBas(avg < 12 ? 2 : 1); else try { stat("qualite-auto-0"); } catch (e) {} }\n'
     '      else if (BUD.qual === 1 && !BUD.q2 && t >= BUD.q1t + 10) { BUD.q2 = 1; if (avg < 12) qualBas(2); } }\n'
     + a)
rep(a, b)
a = 'const BUDH = { list: [], t: 0, hid: new Set(), v: new WeakMap(), st: 0 };'
b = ('function qualBas(n) { try { const pr = n >= 2 ? 0.5 : 0.6; renderer.setPixelRatio(Math.min(renderer.getPixelRatio(), pr)); const PF = loop.pf; if (PF) { PF.pr = renderer.getPixelRatio(); PF.cap = PF.pr; PF.up = null; } if (FXR.on || !FXR.fail) { FXR.on = false; FXR.auto = true; FXR.fail = true; } fxSize(); BUD.qual = n; stat("qualite-auto-" + n); } catch (e) {} } /* V310.244a : palier des téléphones lents, rien ne disparaît */\n'
     + a)
rep(a, b)
open(p, "w", encoding="utf-8").write(s); print("244a ok")
