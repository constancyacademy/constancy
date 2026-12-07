#!/usr/bin/env python3
"""V310.210b · RÉS. 5 DE L'EXPERT JEU : PUB BLOQUÉE · FILET DE REPRISE
Si une pub met le jeu en pause et que la plateforme ne rend jamais la main (promesse qui ne se termine pas, événement « closed » perdu),
le jeu reprend tout seul : 20 s pour une pub plein écran, 35 s pour une pub récompensée (jamais de récompense sans confirmation de la plateforme),
son rallumé, verrous des pubs libérés (Playgama, GamePush, Y8, bouton +$500) au bout de 40 s. Stats : pub-debut, pub-fin, pub-filet.
Usage : python3 tools/patch_v310_210b_filet_pub.py index.html
"""
import sys, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html"); s = p.read_text(encoding="utf-8")
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
rep('try { hideScreen(); if (G.mode === "play" || G.mode === "menu") { setMode("menu"); adRewarded.pz = 1; } } catch (e) {} }',
    'try { hideScreen(); if (G.mode === "play" || G.mode === "menu") { setMode("menu"); adRewarded.pz = 1; adRewarded.t0 = performance.now(); adRewarded.rw = !!pgAdBtn.busy; stat("pub-debut"); } } catch (e) {} }')
rep('function adUnpause() { if (!adRewarded.pz) return; adRewarded.pz = 0;',
    'function adUnpause() { if (!adRewarded.pz) return; adRewarded.pz = 0; try { stat("pub-fin"); } catch (e) {}')
rep('const GPS = { t: 0, js: null };',
    '''setInterval(() => { try { const now = performance.now(); /* V310.210b · filet de reprise : une pub qui ne rend jamais la main ne bloque plus le jeu */
  if (adRewarded.pz && adRewarded.t0 && now - adRewarded.t0 > (adRewarded.rw ? 35000 : 20000)) { adRewarded.t0 = 0; adRewarded.msg = 0; stat("pub-filet"); adUnpause(); try { const c = SND.ctx; if (c && c.state === "suspended" && SND.on !== false) c.resume(); } catch (e) {} }
  const old = t => Date.now() - (t || 0) > 40000; if (pgInter.busy && old(pgInter.t)) { pgInter.busy = 0; stat("pub-filet-verrou"); } if (y8Ad.busy && old(y8Ad.t)) y8Ad.busy = 0; if (pgAdBtn.busy && !adRewarded.pz && old(pgAdBtn.t0)) pgAdBtn.busy = 0; } catch (e) {} }, 1000);
const GPS = { t: 0, js: null };''')
assert s.count("pgAdBtn.busy = 1;") == 2; s = s.replace("pgAdBtn.busy = 1;", "pgAdBtn.busy = 1; pgAdBtn.t0 = Date.now();")
p.write_text(s, encoding="utf-8"); print("OK V310.210b")
