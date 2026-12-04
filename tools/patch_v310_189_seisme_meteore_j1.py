# V310.189 · tâche 4 de l'expert (4/12) : séisme à 6 min, météore à 9 min du Jour 1 (plateformes)
# Le séisme (?seisme=1) et le météore (?meteore=1) existaient pour les réels et au Jour 2 et plus. Au Jour 1 sur les plateformes :
#  après 6 min de jeu (temps réellement joué, page visible), jamais pendant une mission, une carte ou une cinématique, le séisme avec « Rejoins la zone sûre » (+2 000 $)
#  puis après 9 min le météore avec « Va voir le cratère » (+1 000 $). Une annonce à la fois : la suite des missions du Jour 1 attend la fin du séisme,
#  et pendant le météore la traversée du ciel puis 60 s au plus (le cratère reste à voir ensuite, la chaîne reprend). Le Rex et le cyclone restent au Jour 2.
# Stats : j1-seisme-6min, j1-meteore-9min (+ seisme-debut, seisme-abri, meteore-ciel, meteore-cratere existants).
import re, sys
P = 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit('introuvable (%d) : %s' % (c, a[:90]))
    s = s.replace(a, b)

# la chaîne du Jour 1 attend le séisme et le météore (une annonce à la fois)
rep('function j1sBusy() { return !!(G.mission || G.race || CINE.on ||',
    'function j1evBusy() { try { return (typeof QK !== "undefined" && QK.on && QK.st !== "fin") || (typeof MET !== "undefined" && MET.on && MET.st !== "fin" && (MET.st === "ciel" || performance.now() - (J1EV.mt || 0) < 60000)); } catch (e) { return false; } } /* V310.189 */\nfunction j1sBusy() { return !!(j1evBusy() || G.mission || G.race || CINE.on ||')
rep('function j1Tick() { if (!G.j1Arm || G.mode !== "play" || G.mission || G.inside || CINE.on ||',
    'function j1Tick() { if (!G.j1Arm || G.mode !== "play" || G.mission || G.inside || CINE.on || j1evBusy() ||')

CODE = r'''
/* V310.189 (tâche 4 de l'expert, 4/12) : au Jour 1 des plateformes, le séisme à 6 min de jeu et le météore à 9 min, jamais pendant une mission, une carte ou une cinématique */
const J1EV = { sq: 0, met: 0, mt: 0 };
function j1evTick() { try { if (!PORTAL || CREATOR || !P || P.dream || (P.day || 1) !== 1 || G.mode !== "play" || !G.started || document.hidden) return;
  const pm = (CJ2.play || 0) / 1000, dejaSq = !!(P.sqE && P.sqE.d === todayStr()), dejaMet = !!(P.metE && P.metE.d === todayStr()); if (dejaSq) J1EV.sq = 1; if (dejaMet) J1EV.met = 1;
  if (J1EV.sq && J1EV.met) return; const t6 = window.__j1evT ? window.__j1evT[0] : 360, t9 = window.__j1evT ? window.__j1evT[1] : 540;
  if (pm < t6 || j1sBusy() || G.inside || G.entering || (FIRE.on && FIRE.st !== "done") || REXE.on || CY.on || VOL.on || (CT.on && CT.fin == null) || (typeof TX !== "undefined" && TX.on) || document.querySelector(".chestc, #lookCard, #guide, #aidC")) return;
  if (!J1EV.sq) { const o = G.onFoot ? G.me : G.car; if (!(Math.abs(o.x) < HALF - 60 && Math.abs(o.z) < HALF - 60)) return; /* en ville seulement (le séisme cherche sa zone sûre dans les rues) */ J1EV.sq = 1; let ok = false; try { ok = sqStart(true); } catch (e) { console.warn("séisme", e); } if (ok) stat("j1-seisme-6min"); return; }
  if (!J1EV.met && pm >= t9) { J1EV.met = 1; let ok = false; try { ok = metStart(true); } catch (e) { console.warn("météore", e); } if (ok) { J1EV.mt = performance.now(); stat("j1-meteore-9min"); } } } catch (e) {} }
setInterval(j1evTick, 1000);
'''
a = s.index('\nfunction j1sTick() {')
s = s[:a] + CODE.rstrip('\n') + s[a:]
rep('const GAME_V = "310.188";', 'const GAME_V = "310.189";')
open(P, 'w', encoding='utf-8').write(s)
w = open('sw.js', encoding='utf-8').read(); w = re.sub(r"constancy-\d{12}", 'constancy-202612041700', w, count=1); open('sw.js', 'w', encoding='utf-8').write(w)
print('V310.189 appliqué')
