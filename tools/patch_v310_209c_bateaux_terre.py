#!/usr/bin/env python3
"""V310.209c · PLUS DE BATEAU DANS L'HERBE (bug 5 du gameplay de Thomas, 7/12 16h49, 7:10 : bateau de luxe posé au milieu des terres)
Les 6 bateaux près des côtes partaient d'un angle fixe, sans vérifier l'eau : depuis l'ajout des terres, certains naissaient sur l'herbe et y restaient
(seaStep les faisait seulement faire demi-tour). Ils cherchent maintenant de l'eau au départ (40 essais, sinon pas de bateau), et un bateau qui se retrouve
sur la terre est caché. Usage : python3 tools/patch_v310_209c_bateaux_terre.py index.html
"""
import sys, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html"); s = p.read_text(encoding="utf-8")
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:70]; s = s.replace(old, new)
rep('for (let k = 0; k < 6; k++) { const b = makeBoat(); scene.add(b); boats.push({ mesh: b, a: k * Math.PI / 3 + rand(0, .5), r: SHORE * 1.45 + 25 + rand(0, 80), s: rand(0.008, 0.015) * (k % 2 ? 1 : -1) }); }',
    'for (let k = 0; k < 6; k++) { const r = SHORE * 1.45 + 25 + rand(0, 80); let a = k * Math.PI / 3 + rand(0, .5); for (let t = 0; t < 40 && (!isWater(Math.cos(a) * r, Math.sin(a) * r) || onPier(Math.cos(a) * r, Math.sin(a) * r)); t++) a = rand(0, 6.28); if (!isWater(Math.cos(a) * r, Math.sin(a) * r)) continue; const b = makeBoat(); scene.add(b); boats.push({ mesh: b, a, r, s: rand(0.008, 0.015) * (k % 2 ? 1 : -1) }); } /* V310.209c : départ toujours sur l\'eau */')
rep('boats.forEach(b => { seaStep(b, dt); b.mesh.position.set(Math.cos(b.a) * b.r, -0.2 + Math.sin(performance.now() / 700 + b.r) * 0.15, Math.sin(b.a) * b.r); b.mesh.rotation.y = -b.a + (b.s > 0 ? 0 : Math.PI); });',
    'boats.forEach(b => { seaStep(b, dt); b.mesh.position.set(Math.cos(b.a) * b.r, -0.2 + Math.sin(performance.now() / 700 + b.r) * 0.15, Math.sin(b.a) * b.r); b.mesh.rotation.y = -b.a + (b.s > 0 ? 0 : Math.PI); if ((b.wk = (b.wk || 0) - dt) <= 0) { b.wk = 1; b.mesh.visible = isWater(b.mesh.position.x, b.mesh.position.z); } }); /* V310.209c : un bateau sur la terre est caché */')
p.write_text(s, encoding="utf-8"); print("OK V310.209c")
