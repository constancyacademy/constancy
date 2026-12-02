# V310.154 · départ fluide (correctif d'attente de l'expert jeu, 30/11 22h10 · mission de Thomas du 30/11 21h13 : 60 i/s dès que le jeu démarre, le centre-ville est trop chargé au départ)
# python3 tools/patch_depart_fluide.py index.html · s'arrête si un morceau attendu manque
import sys, re
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, ('introuvable ou en double', a[:90])
    s = s.replace(a, b)
rep('function hypeStart() { if (HYPE.done || G.mode !== "play") return; HYPE.done = true; HYPE.on = true; HYPE.t = 0; try { stat("hype-debut"); } catch (e) {}',
    'function hypeStart() { if (HYPE.done || G.mode !== "play") return; HYPE.done = true; HYPE.on = true; HYPE.t = 0; try { stat("hype-debut"); } catch (e) {} try { if (!G.viewK || G.viewK > 0.7) G.viewK = 0.7; const PF = loop.pf; if (PF) { PF.t = 0; PF.n = 0; PF.bad = 0; PF.good = 0; PF.up = null; } window.__depFl = performance.now(); } catch (e) {} /* V310.154 (Thomas, 30/11 21h13 : 60 i/s dès le départ, le centre-ville est trop chargé) : départ à 70 % de portée de vue, la boucle adaptative remonte toute seule quand c\'est fluide */')
rep('    if (PF.t > 2) { const fps = PF.n / PF.t, lo = PR_MIN(), hi = PR_MAX(); PF.good = fps > 58.5 ? (PF.good || 0) + 1 : 0;\n      PF.bad = fps < 52 ? (PF.bad || 0) + 1 : 0;\n      if (PF.bad >= 2) {',
    '    const dfA = window.__depFl ? now - window.__depFl : 1e9, dfF = dfA < 40000; /* V310.154 : départ fluide */ if (dfA < 1500) { PF.t = 0; PF.n = 0; }\n    if (PF.t > (dfF ? 1 : 2)) { const fps = PF.n / PF.t, lo = PR_MIN(), hi = PR_MAX(); PF.fps = fps; PF.good = fps > 58.5 ? (PF.good || 0) + 1 : 0;\n      PF.bad = fps < 52 ? (PF.bad || 0) + 1 : 0;\n      if (PF.bad >= (dfF ? 1 : 2)) {')
rep('      else if (PF.good >= 3) { PF.good = 0; // stable depuis 6 s : on remonte d\'un cran',
    '      else if (PF.good >= (dfF ? 6 : 3)) { PF.good = 0; // stable depuis 6 s : on remonte d\'un cran')
rep('for (let k = 0; k < 9; k++) { const sp = new THREE.Sprite(mat);',
    'const lowF = (loop.pf && loop.pf.fps) || 60; /* V310.154 : allégée si l\'appareil peine */ for (let k = 0, kn = lowF < 45 ? 5 : 9; k < kn; k++) { const sp = new THREE.Sprite(mat);')
rep('try { fwBurst(x, y + 9 + Math.random() * 8, z); } catch (e) {}',
    'if (lowF >= 40) try { fwBurst(x, y + 9 + Math.random() * 8, z); } catch (e) {}')
rep('HYPE.nextBoom = T + (T < 15 ? 2 : 3.5) + Math.random() * 2.5;',
    'HYPE.nextBoom = T + ((T < 15 ? 2 : 3.5) + Math.random() * 2.5) * ((((loop.pf && loop.pf.fps) || 60) < 45) ? 1.6 : 1);')
open(p, 'w', encoding='utf-8').write(s); print('OK V310.154 départ fluide')
