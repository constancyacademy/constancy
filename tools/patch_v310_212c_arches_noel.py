# V310.212c · Noël lot 1, idée 4 (Rés. 6) : arches lumineuses au-dessus des grandes avenues de Constancy City
# 3 avenues dans chaque sens (routes 3, 7 et 11), une arche au milieu de chaque bloc (84 arches, ~3 400 ampoules en un seul nuage de points, 1 appel de dessin)
# rose, cyan et or, scintillement doux, allumées le soir avec le sapin (18 h → 7 h, heure du jeu), du 1/12 au 6/1 · jamais à l'intérieur · stat noel-arches
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = "function xmasSnowInit() {"
assert s.count(a) == 1
s = s.replace(a, """function xmasArches() { XM.archDone = true; const pts = [], C = [[1, 0.18, 0.58], [0.25, 0.95, 1], [1, 0.82, 0.35]], W = 11.5, Hh = 7.5, N = 48, tubes = [];
  const arch = (cx, cz, alongZ, ci) => { const y0 = GH(cx, cz); for (let k = 0; k <= N; k++) { const t = k / N, o = -W + 2 * W * t, y = y0 + 2.2 + Hh * Math.sin(t * Math.PI); pts.push(alongZ ? cx + o : cx, y, alongZ ? cz : cz + o, ...C[(k + ci) % 3]); }
    { const cv = []; for (let k = 0; k <= 24; k++) { const t = k / 24, o = -W + 2 * W * t; cv.push(new THREE.Vector3(alongZ ? cx + o : cx, y0 + 2.2 + Hh * Math.sin(t * Math.PI), alongZ ? cz : cz + o)); } cv.unshift(new THREE.Vector3(alongZ ? cx - W : cx, y0, alongZ ? cz : cz - W)); cv.push(new THREE.Vector3(alongZ ? cx + W : cx, y0, alongZ ? cz : cz + W)); tubes.push(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(cv), 40, 0.07, 4, false)); }
    for (const sd of [-1, 1]) for (let k = 0; k < 4; k++) pts.push(alongZ ? cx + sd * W : cx, y0 + 0.4 + k * 0.55, alongZ ? cz : cz + sd * W, ...C[2]); };
  for (const i of [3, 7, 11]) for (let j = 0; j < NB; j++) { arch(rc(i), bC(j), true, j); arch(bC(j), rc(i), false, j + 1); }
  const n = pts.length / 6, pos = new Float32Array(n * 3), col = new Float32Array(n * 3); for (let q = 0; q < n; q++) { for (let c = 0; c < 3; c++) { pos[q * 3 + c] = pts[q * 6 + c]; col[q * 3 + c] = pts[q * 6 + 3 + c]; } }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(pos, 3)); g.setAttribute("color", new THREE.BufferAttribute(col, 3)); g.computeBoundingSphere();
  XM.arch = new THREE.Points(g, new THREE.PointsMaterial({ size: 1.5, map: XM.lamps ? XM.lamps.material.map : glowTexture(), vertexColors: true, transparent: true, opacity: 1, depthWrite: false })); XM.arch.frustumCulled = false; XM.arch.visible = false; scene.add(XM.arch);
  try { const tg = THREE.BufferGeometryUtils.mergeBufferGeometries(tubes); tubes.forEach(t => t.dispose()); const tm = new THREE.Mesh(tg, new THREE.MeshBasicMaterial({ color: 0xffd9a8, transparent: true, opacity: 0.55, depthWrite: false })); tm.frustumCulled = false; XM.arch.add(tm); XM.arch.position.set(0, 0, 0); tm.position.set(0, 0, 0); } catch (e) {} stat("noel-arches"); } /* V310.212c */
""" + a)
b = "  if (XM.lights) { const k = Math.floor(T * 1.6) % 4;"
assert s.count(b) == 1
s = s.replace(b, """  if (!XM.archDone && performance.now() - G.playT0 > 20000) { try { xmasArches(); } catch (e) {} } if (XM.arch) { XM.arch.visible = !!XM.lit && !G.inside; if (XM.arch.visible) XM.arch.material.opacity = 0.8 + 0.2 * Math.sin(T * 2.3); } /* V310.212c */
""" + b)
open(p, "w", encoding="utf-8").write(s); print("212c ok")
