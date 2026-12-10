# V310.239f (Thomas, 9/12 14h27, capture sur portable : écran noir, l'interface reste là · « écrans noirs réguliers, sur portable comme sur téléphone »)
# · cause : quand un rendu à part (lueur de nuit, vue de l'appartement, miroir, photo, vignettes) plante en cours de route, la carte graphique reste branchée sur une image cachée · ensuite chaque image du jeu se dessine dans cette image cachée et l'écran reste noir pour toujours (l'interface, elle, continue)
# · voiture et joueur jamais à NaN (repli sur la dernière bonne position, sinon la caméra suit NaN et rien ne se dessine : écran noir) · chaque image du jeu se dessine maintenant à l'écran quoi qu'il arrive avant · caméra jamais à NaN (repli sur la dernière bonne position) · perte de la carte graphique détectée même sans l'événement du navigateur · 4 reprises en 3 min au lieu de 2
import sys
f = sys.argv[1]; s = open(f, encoding="utf-8").read()
if "V310.239f" in s: print("déjà appliqué"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('  if (window.__hideMe && meMesh) meMesh.visible = false; try { pedsOffCar(); } catch (e) {} titleOnlyNacre();',
    '  try { ecranGarde(); } catch (e) {} /* V310.239f */\n  if (window.__hideMe && meMesh) meMesh.visible = false; try { pedsOffCar(); } catch (e) {} titleOnlyNacre();')
rep('  try { renderer.render(scene, camera); } catch (e) { renderHeal(e); } }\n/* V310.137',
    '  try { if (renderer.getRenderTarget()) renderer.setRenderTarget(null); renderer.render(scene, camera); } catch (e) { renderHeal(e); } }\n'
    '/* V310.239f : garde de l\'écran noir · image toujours dessinée à l\'écran, caméra jamais à NaN, carte graphique perdue détectée sans attendre l\'événement */\n'
    'const ECG = { p: null, q: null, t: 0, n: 0 };\n'
    'function ecranGarde() { if (!renderer) return; if (renderer.getRenderTarget()) { renderer.setRenderTarget(null); if (!ECG.n++) try { stat("ecran-noir-cible"); } catch (e) {} }\n'
    '  const p = camera.position, q = camera.quaternion; if (isFinite(p.x) && isFinite(p.y) && isFinite(p.z) && isFinite(q.x) && isFinite(q.w)) { if (!ECG.p) { ECG.p = p.clone(); ECG.q = q.clone(); } else { ECG.p.copy(p); ECG.q.copy(q); } }\n'
    '  else if (ECG.p) { p.copy(ECG.p); q.copy(ECG.q); camera.updateMatrixWorld(true); try { stat("ecran-noir-nan"); } catch (e) {} }\n'
    '  try { for (const [o, k] of [[G.car, "c"], [G.me, "m"]]) { if (!o) continue; const ok = isFinite(o.x) && isFinite(o.z) && isFinite(o.h) && (o.jy == null || isFinite(o.jy)) && (o.v == null || isFinite(o.v)); if (ok) ECG[k] = [o.x, o.z, o.h, o.jy]; else if (ECG[k]) { o.x = ECG[k][0]; o.z = ECG[k][1]; o.h = ECG[k][2]; if (o.jy != null) o.jy = ECG[k][3] || 0; if (o.v != null) o.v = 0; if (o._lx != null) { o._lx = o.x; o._lz = o.z; } try { stat("ecran-noir-nan-" + k); } catch (e) {} } } } catch (e) {}\n'
    '  const now = performance.now(); if (now - ECG.t > 2000) { ECG.t = now; try { const gl = renderer.getContext(); if (gl && gl.isContextLost && gl.isContextLost() && typeof glLost === "function") glLost(); } catch (e) {} } }\n'
    '/* V310.137')
rep('    try { FXR.comp.render(); return; } catch (e) { if (renderHeal(e) && RHEAL.n < 3) return; FXR.on = false; FXR.fail = true; } }',
    '    try { FXR.comp.render(); noirTest(); return; } catch (e) { if (renderHeal(e) && RHEAL.n < 3) return; FXR.on = false; FXR.fail = true; } }')
rep('renderer.setRenderTarget(null); renderer.render(scene, camera); } catch (e) { renderHeal(e); } }',
    'renderer.setRenderTarget(null); renderer.render(scene, camera); noirTest(); } catch (e) { renderHeal(e); } }\n'
    '/* V310.239f : détecteur d\'image noire · toutes les 3 s, un pixel au centre juste après le rendu · noir pur deux fois de suite en jeu (la nuit n\'est jamais noire pure : brouillard violet) → lueur coupée, matériaux recompilés, caméra recalée · si ça revient trois fois : sauvegarde et reprise de la ville */\n'
    'const NOIR = { t: 0, k: 0, fix: 0, px: new Uint8Array(4) };\n'
    'function noirTest() { const now = performance.now(); if (now - NOIR.t < 3000 || G.mode !== "play" || G.inside || (typeof PHOTO !== "undefined" && PHOTO.on)) return; NOIR.t = now; try { const gl = renderer.getContext(), c = renderer.domElement; gl.readPixels(c.width >> 1, c.height >> 2, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, NOIR.px); const b = NOIR.px[0] + NOIR.px[1] + NOIR.px[2]; if (b > 2) { NOIR.k = 0; return; } if (++NOIR.k < 2) return; NOIR.k = 0; NOIR.fix++; try { stat("ecran-noir-detecte-" + Math.min(NOIR.fix, 3)); } catch (e) {} if (NOIR.fix >= 3 && typeof glLost === "function") { glLost(); return; } try { FXR.on = false; } catch (e) {} RHEAL.t = 0; renderHeal(new Error("image noire")); G.snapCam = true; renderer.setRenderTarget(null); } catch (e) {} }')
rep('  if (n.length < 2) { n.push(Date.now());', '  if (n.length < 4) { n.push(Date.now()); /* V310.239f : 4 reprises en 3 min */')
open(f, "w", encoding="utf-8").write(s); print("V310.239f appliqué", f)
