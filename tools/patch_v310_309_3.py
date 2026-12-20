# V310.309.3 · 60 i/s sans changement visuel (refus 309.2 : 29 i/s en ville sur l'iMac, calcul 26-33 ms)
#   MESURÉ : depuis la neige (V310.275), le shader global de la neige remplace onBeforeCompile par un accesseur qui rend une fonction neuve à chaque lecture
#   → « m.onBeforeCompile === Material.prototype.onBeforeCompile » toujours faux → la fusion par couleurs de sommets (237a) et le tri des séries hors champ (161) ne tournaient plus du tout
#   On compare désormais la fonction propre du matériau (même règle qu'avant la neige) : même rendu qu'en 237a, bien moins d'appels de dessin
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('const VCOL = { on: !/[?&]vcol=0/.test(location.search), sh: new Map(), src: new Map(), n: 0 };',
    'const VCOL = { on: !/[?&]vcol=0/.test(location.search), sh: new Map(), src: new Map(), n: 0 };\n'
    'const OBC0 = THREE.Material.prototype.onBeforeCompile; function obcOwn(m) { const o = m.__obc !== undefined ? m.__obc : Object.prototype.hasOwnProperty.call(m, "onBeforeCompile") ? m.onBeforeCompile : OBC0; return o || OBC0; } /* V310.309.3 : la fonction propre du matériau, sans l\u2019enveloppe de la neige */')
rep('&& m.onBeforeCompile === THREE.Material.prototype.onBeforeCompile && !(m.defines', '&& obcOwn(m) === OBC0 && !(m.defines')
rep('(m.onBeforeCompile === THREE.Material.prototype.onBeforeCompile || m.onBeforeCompile === farFogShader)', '(obcOwn(m) === OBC0 || obcOwn(m) === farFogShader)')
rep('const prev = m.onBeforeCompile; m.onBeforeCompile = prev && prev !== THREE.Material.prototype.onBeforeCompile ? function (sh, r) { prev.call(this, sh, r); farFogShader(sh); } : farFogShader; m.needsUpdate = true; }',
    'const prev = obcOwn(m); m.onBeforeCompile = prev && prev !== OBC0 ? function (sh, r) { prev.call(this, sh, r); farFogShader(sh); } : farFogShader; m.needsUpdate = true; } /* V310.309.3 */')
# HORS CHAMP : passants (os animés) et voitures du trafic hors du champ de la caméra ou au-delà du brouillard ne sont plus parcourus pendant le rendu
#   MESURÉ en ville : 59 groupes animés sur 75 hors champ = 3 167 objets sur 3 800 recalculés à chaque image pour rien
#   Cachés le temps du rendu seulement (rendus visibles juste après : la logique du jeu ne voit aucune différence), marge de 3 m (13 m quand les ombres du soleil sont actives) · essai seulement avec ?offh=1 (gain non mesurable sur le cloud, à mesurer sur l\u2019iMac)
rep('function renderFrame0() { if (window.__norender) return;',
    'const OFFH = { on: /[?&]offh=1/.test(location.search), L: [], hid: [], t: -1e9, i: 0, F: new THREE.Frustum(), M: new THREE.Matrix4(), B: new THREE.Box3(), S: new THREE.Sphere(), v: new THREE.Vector3(), n: 0 };\n'
    'function offList() { const old = OFFH.k || (OFFH.k = new WeakMap()), L = []; for (const o of scene.children) { if (!o.isGroup || o === carMesh || o === meMesh || (G.parked && o === G.parked.mesh)) continue; let e = old.get(o); if (!e || OFFH.t - e.k > 10000) { const u = o.userData || {}; let sk = false, bad = false; o.traverse(c => { if (c.isSkinnedMesh) sk = true; if (c.isLight || c.isCamera) bad = true; }); const ok = !bad && (sk || !!u.isCar); if (!e) { e = { o, c: new THREE.Vector3(), r: -1, t: -1e9, k: 0, ok }; old.set(o, e); } e.ok = ok; e.k = OFFH.t; } if (e.ok) L.push(e); } OFFH.L = L; }\n'
    'function offHide() { OFFH.hid.length = 0; if (!OFFH.on || G.mode !== "play" || !camera || !scene) return; const now = performance.now(); if (now - OFFH.t > 2000) { OFFH.t = now; try { offList(); } catch (e) { OFFH.L = []; } }\n'
    '  for (let k = 0, m = 0, n = OFFH.L.length; k < Math.min(n, 60) && m < 8; k++) { const e = OFFH.L[OFFH.i++ % n]; if (!e.o.visible || !e.o.parent || now - e.t < 1000) continue; e.t = now; m++; OFFH.B.setFromObject(e.o); if (OFFH.B.isEmpty()) { e.r = -1; continue; } OFFH.B.getBoundingSphere(OFFH.S); e.c.copy(OFFH.S.center).sub(e.o.position); e.r = OFFH.S.radius; }\n'
    '  camera.updateMatrixWorld(); OFFH.M.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse); OFFH.F.setFromProjectionMatrix(OFFH.M); const cp = camera.position, hi = cp.y > 60, far = fogCullFar() * 1.06 + 20, mg = 3 + (SUNSH.on && !SUNSH.cut && SUNSH.act ? 10 : 0);\n'
    '  for (const e of OFFH.L) { const o = e.o; if (!o.visible || o.parent !== scene || e.r < 0 || e.r > 400) continue; OFFH.S.center.copy(o.position).add(e.c); OFFH.S.radius = e.r + mg + e.c.length(); const d = OFFH.S.center.distanceTo(cp) - OFFH.S.radius; if ((!hi && d > far) || !OFFH.F.intersectsSphere(OFFH.S)) { o.visible = false; OFFH.hid.push(o); } } OFFH.n = OFFH.hid.length; }\n'
    'function offShow() { for (const o of OFFH.hid) { o.visible = true; if (o.matrixAutoUpdate) o.updateMatrix(); o.matrixWorld.copy(o.matrix); } OFFH.hid.length = 0; }\n'
    'function renderFrame0() { try { return renderFrame0x(); } finally { if (OFFH.hid.length) offShow(); } } /* V310.309.3 */\n'
    'function renderFrame0x() { if (window.__norender) return;')
rep('camShield(); /* V310.249b */ try { sunShadowTick(); } catch (e) {} try { cenvScan(); cenvTick(); } catch (e) {}',
    'camShield(); /* V310.249b */ try { sunShadowTick(); } catch (e) {} try { cenvScan(); cenvTick(); } catch (e) {} try { offHide(); } catch (e) { offShow(); } /* V310.309.3 */')
# ampoules des lampadaires : leur éclat suit l'heure (applySky) → elles gardent leur matériau (contrôlé : seul matériau fusionné dont la couleur bouge, de 6h à 2h, dans 4 quartiers)
rep('bulbMat = new THREE.MeshBasicMaterial({ color: 0x777066 });', 'bulbMat = new THREE.MeshBasicMaterial({ color: 0x777066 }); bulbMat.userData.noVcol = 1; /* V310.309.3 */')
rep('const GAME_V = "310.309.2";', 'const GAME_V = "310.309.3";')
open(p, "w", encoding="utf-8").write(s); print("ok")
