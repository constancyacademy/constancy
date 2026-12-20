# V310.309.8 · correctifs du Testeur sur la 309.7 (20.12 22h42)
#   1) RÉGRESSION 19-23 i/s à l'arrêt sur l'iMac (calcul 9-18 ms) : le travail de fond « sur le temps libre » (requestIdleCallback) croyait le délai du navigateur, qui peut annoncer jusqu'à 50 ms libres → images de 50 ms
#      → tout travail de fond est borné par l'image elle-même : seulement dans les 12,5 ms qui suivent le début de l'image (calcul compris), 4 ms au plus, 1 ms minimum si rien n'a avancé depuis 0,5 s
#   2) TEXTE FRANÇAIS au bilan de fin de journée en anglais (frise, bouton écran d'accueil) : clés ajoutées aux dictionnaires (assets/i18n)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep("const travQ = f => window.requestIdleCallback ? requestIdleCallback(f, { timeout: 250 }) : setTimeout(() => f(null), 30);",
    "const travQ = f => window.requestIdleCallback ? requestIdleCallback(f, { timeout: 250 }) : setTimeout(() => f(null), 30);\nfunction idleBud(dl, cap) { const b = (typeof loop !== \"undefined\" && loop.beat) || 0, since = performance.now() - b; let r = since > 1000 ? cap : 12.5 - since; if (dl && !dl.didTimeout) r = Math.min(r, dl.timeRemaining() - 1); return Math.min(cap, r); } /* V310.309.8 : le temps libre annoncé par le navigateur peut aller jusqu'à 50 ms · borné par l'image : travail de fond seulement dans les 12,5 ms qui suivent le début de l'image, 4 ms au plus */")
# parcours par morceaux
rep("function travS(root, visit, done) { const st = [root]; const run = dl => { const t0 = performance.now(), lim = dl && !dl.didTimeout ? Math.max(0.8, Math.min(3, dl.timeRemaining() - 1)) : 1.2; let k = 0;",
    "function travS(root, visit, done) { const st = [root]; let last = performance.now(); const run = dl => { const t0 = performance.now(); let lim = idleBud(dl, dl && !dl.didTimeout ? 3 : 1.2); if (lim < 0.3) { if (t0 - last < 500) { travQ(run); return; } lim = 1; } last = t0; let k = 0;")
# relevé de la silhouette lointaine
rep("function farQRun() { if (FARQ.run) return; FARQ.run = true; const step = dl => { const t0 = performance.now(), lim = dl && !dl.didTimeout ? Math.max(0.8, Math.min(3, dl.timeRemaining() - 1)) : 1.2, F = FARW, v = FARQ.v || (FARQ.v = new THREE.Vector3());",
    "function farQRun() { if (FARQ.run) return; FARQ.run = true; let last = performance.now(); const step = dl => { const t0 = performance.now(), F = FARW, v = FARQ.v || (FARQ.v = new THREE.Vector3()); let lim = idleBud(dl, dl && !dl.didTimeout ? 3 : 1.2); if (lim < 0.3) { if (t0 - last < 500) { travQ(step); return; } lim = 1; } last = t0;")
# voitures lointaines fusionnées
rep("const run = dl => { TLODC.qOn = false; const t0 = performance.now(); const idle = dl && !dl.didTimeout; for (const r of Q) { if (idle && dl.timeRemaining() < 6) break; if (!idle && performance.now() - t0 > 3) break; Q.delete(r); if (!r.parent || r.userData.tlod || r.userData.tlodNo) continue; try { tlodBuild(r); } catch (e) { r.userData.tlodNo = 1; } if (!idle) break; }",
    "const run = dl => { TLODC.qOn = false; const t0 = performance.now(); let bud = idleBud(dl, 4); if (bud < 2) bud = t0 - (TLODC.ql || 0) > 500 ? 0.01 : -1; for (const r of Q) { if (bud < 0 || performance.now() - t0 > Math.max(0.01, bud - 2)) break; Q.delete(r); if (!r.parent || r.userData.tlod || r.userData.tlodNo) continue; TLODC.ql = performance.now(); try { tlodBuild(r); } catch (e) { r.userData.tlodNo = 1; } }")
# constructions de fond
rep("if (bwPlay() && window.requestIdleCallback && !TOUCH_DEV() && ((typeof loop !== \"undefined\" && loop.cpu) || 0) < 14) { const dl = BWS.dl; if (dl && (dl.didTimeout ? performance.now() - BWS.t < 4 : dl.timeRemaining() > 3)) return null; BWS.dl = null; return bwIdle(); }",
    "if (bwPlay() && window.requestIdleCallback && !TOUCH_DEV() && ((typeof loop !== \"undefined\" && loop.cpu) || 0) < 14) { if (performance.now() < (BWS.end || 0)) return null; BWS.end = 0; return bwIdle(); }")
rep("const bwIdle = () => new Promise(ok => requestIdleCallback(dl => { BWS.dl = dl; BWS.t = performance.now(); BWS.n++; window.__bwN = BWS.n; ok(); }, { timeout: 100 }));",
    "const bwIdle = () => new Promise(ok => { const go = dl => { const now = performance.now(); let b = idleBud(dl, 4); if (b < 1) { if (now - (BWS.il || 0) < 500) { requestIdleCallback(go, { timeout: 100 }); return; } b = 1; } BWS.il = now; BWS.end = now + b; BWS.t = now; BWS.n++; window.__bwN = BWS.n; ok(); }; requestIdleCallback(go, { timeout: 100 }); }); /* V310.309.8 : borné par l'image */")
rep('const GAME_V = "310.309.7";', 'const GAME_V = "310.309.8";')
open(p, "w", encoding="utf-8").write(s); print("ok")
