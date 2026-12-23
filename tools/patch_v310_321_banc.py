# V310.321 (L0c) · banc ?diag=1 : un étalon de vitesse dit si la machine tournait à sa vitesse normale pendant la mesure · base V310.320, GAME_V inchangé
#   Mesure du • Testeur sur l'iMac le 23.12 à 8h25 : 13 à 16 ms de calcul par image, contre 3,2 ms au cloud sur la même version. Sans repère, impossible de savoir si la machine était prise ailleurs.
#   L'étalon est un calcul fixe, sans rapport avec le jeu (160 000 pas d'objets et 400 000 racines), le meilleur de 5 passes : 6,5 ms au cloud (Xeon 2,3 GHz).
#   Il tourne une fois au départ du banc et une fois à la fin, s'affiche dans l'en-tête du banc et part avec les résultats (événement « diag-etalon-… », window.__diagMeta.etalon).
#   Rien ne change hors du banc : aucun appel sans ?diag=1.
# usage : python3 tools/patch_v310_321_banc.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

rep('function diagShow(t) { if (!DIAG.el) {',
    '''/* V310.321 (L0c) : étalon de vitesse du banc · un calcul fixe, sans rapport avec le jeu, le meilleur de 5 passes · repère : 6,5 ms sur le serveur du cloud (Xeon 2,3 GHz) · un résultat bien au-dessus de celui des autres bancs de la même machine dit qu'elle était prise ailleurs */
function diagEtalon() { try { const o = []; for (let i = 0; i < 4000; i++) o.push({ x: i, z: i * 2, h: i * 0.001, v: 1 }); const a = new Float32Array(400000); let best = 1e9, s = 0; for (let r = 0; r < 5; r++) { const t = performance.now(); for (let k = 0; k < 40; k++) for (let i = 0; i < 4000; i++) { const q = o[i]; q.h += 0.01; q.x += Math.sin(q.h) * q.v; q.z += Math.cos(q.h) * q.v; s += Math.hypot(q.x, q.z); } for (let i = 0; i < 400000; i++) a[i] = Math.sqrt(i) * 0.5 + s * 1e-12; best = Math.min(best, performance.now() - t); } return +best.toFixed(1); } catch (e) { return 0; } }
function diagShow(t) { if (!DIAG.el) {''')
rep('(S.bq ? shT(" · constructions de fond encore en cours au départ", " · background builds still running at start") : "") + "\\n"; }',
    '(S.bq ? shT(" · constructions de fond encore en cours au départ", " · background builds still running at start") : "") + (DIAG.et0 ? shT(" · étalon ", " · speed check ") + DIAG.et0.toFixed(1) + (DIAG.et1 ? " → " + DIAG.et1.toFixed(1) : "") + " ms" : "") + "\\n"; }')
rep('c.x = DIAG.X; c.z = DIAG.Z; c.h = DIAG.H; c.v = 0; G.snapCam = true; DIAG.st = 1; DIAG.i = -1; DIAG.pf = 0; diagApply("prep"); return; }',
    'c.x = DIAG.X; c.z = DIAG.Z; c.h = DIAG.H; c.v = 0; G.snapCam = true; DIAG.et0 = diagEtalon(); /* V310.321 : vitesse de la machine au départ du banc */ DIAG.st = 1; DIAG.i = -1; DIAG.pf = 0; diagApply("prep"); return; }')
rep('function diagEnd() { const S = DIAG.snap, hr = hourNow(), head = diagHead(1),',
    'function diagEnd() { DIAG.et1 = diagEtalon(); /* V310.321 : et à la fin */ const S = DIAG.snap, hr = hourNow(), head = diagHead(1),')
rep('window.__diagMeta = { x: DIAG.X, z: DIAG.Z, h: DIAG.H, heure: +hr.toFixed(1),',
    'window.__diagMeta = { etalon: [DIAG.et0 || 0, DIAG.et1 || 0], x: DIAG.X, z: DIAG.Z, h: DIAG.H, heure: +hr.toFixed(1),')
rep('fpsSend("diag-fin-" + Math.round(innerWidth)',
    'fpsSend("diag-etalon-" + Math.round((DIAG.et0 || 0) * 10) + "-" + Math.round((DIAG.et1 || 0) * 10) + "-" + diagGpu()); fpsSend("diag-fin-" + Math.round(innerWidth)')
open(p, "w", encoding="utf-8").write(s)
print("ok")
