#!/usr/bin/env python3
"""• Graphiste, 27.12.2026 · BLANC2 : plus de voiture qui devient blanche d'un coup, plus de blanc derrière la voiture qui accélère
(Thomas, 27.12, au téléphone couché : « ce problème de souci blanc-là, de voiture qui devient blanche d'un coup et qui redevient sa couleur normale », « quand on accélère derrière, l'eau, elle est blanche »).
Causes, toutes les deux sur la Constancy City :
· Voitures : ses deux lumières (rose dessous, cyan derrière) portent à 48 et 40 m presque sans faiblir. Ensemble, elles font du blanc sur chaque voiture croisée, qui reprend sa couleur une fois passée.
  Maintenant : les autres voitures n'en reçoivent qu'un reflet. La Constancy City, les arbres, les façades et la route gardent tout leur éclat.
· Derrière elle : ses traînées colorées s'ajoutent à la lumière du sol. Sur la neige, déjà claire, la somme devient blanche.
  Maintenant : sur la neige, la traînée teinte le sol au lieu de l'éclaircir. Sans neige, rendu identique à avant.
· Les voitures vraiment blanches étaient brûlées en plein jour (plus aucune forme) : Leur peinture est un peu assombrie de jour seulement, comme la neige (NEI). Un modèle de voiture (car_city) brillait en plus de sa propre lumière, donc tout blanc jour et nuit en peinture claire : Il ne brille plus dans ce cas. La nuit, les voitures à image et la Constancy City ne changent pas.
Aucun dessin, aucun triangle en plus. ?blanc2=0 pour revenir. Usage : python3 tools/patch_graphiste_blanc2.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(f, encoding="utf-8").read()
if "const BLC2 = " in s: print("déjà posé"); sys.exit(0)
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
rep('function makeCar(def, opts = {}) { const g = makeCar0(def, opts); if (g) g.userData.isCar = true; return g; }',
 '''/* BLANC2 (• Graphiste) : les autres voitures ne reçoivent qu'un reflet des lumières de la Constancy City, voir tools/patch_graphiste_blanc2.py */
const BLC2 = { on: !/[?&]blanc2=0\\b/.test(location.search), k: 0.1, j: 0.36 };
function blc2Pose(U, m) { if (m && !m.map && U.diffuse) { const d = new THREE.Color(); d.copy = function (c) { this.r = c.r; this.g = c.g; this.b = c.b; const x = clamp((c.r * 0.3 + c.g * 0.59 + c.b * 0.11 - 0.55) / 0.35, 0, 1); if (x > 0) { const w = 1 - clamp((typeof nightK === "number" ? nightK : 0) / 0.55, 0, 1); this.multiplyScalar(1 - BLC2.j * x * w * w * (3 - 2 * w)); } return this; }; U.diffuse = { value: d.copy(m.color) }; }
  if (!U.pointLights) return; let v = U.pointLights.value; const M = []; U.pointLights = { get value() { if (!v || !AURA.hlOn) return v; M.length = v.length; for (let i = 0; i < v.length; i++) { const a = v[i], b = M[i] || (M[i] = { color: new THREE.Color() }); b.position = a.position; b.distance = a.distance; b.decay = a.decay; b.color.copy(a.color).multiplyScalar(BLC2.k); } return M; }, set value(x) { v = x; }, properties: U.pointLights.properties }; }
function blc2Voiture(g) { if (!BLC2.on) return; g.traverse(o => { if (!o.isMesh || !o.material) return; for (const m of [].concat(o.material)) { if (!m || m.userData.blc2 || !(m.isMeshPhongMaterial || m.isMeshLambertMaterial || m.isMeshStandardMaterial)) continue; if (Object.prototype.hasOwnProperty.call(m, "customProgramCacheKey")) continue; m.userData.blc2 = 1; if (m.emissive && !m.map && !m.emissiveMap) { const c = m.color, e = m.emissive, x = clamp((c.r * 0.3 + c.g * 0.59 + c.b * 0.11 - 0.55) / 0.35, 0, 1); if (x > 0 && Math.min(e.r, e.g, e.b) > 0.3) m.emissiveIntensity *= 1 - 0.9 * x; } try { if (renderer && (renderer.properties.get(m) || {}).programs) m.needsUpdate = true; } catch (e) {} } }); }
function makeCar(def, opts = {}) { const g = makeCar0(def, opts); if (g) { g.userData.isCar = true; if (!(def && def.id === "nacre")) blc2Voiture(g); } return g; }''')
rep('try { inj.call(this, sh); } catch (e) {} }; }, set(fn)', 'try { inj.call(this, sh); } catch (e) {} if (this && this.userData && this.userData.blc2 && sh.uniforms) blc2Pose(sh.uniforms, this); }; }, set(fn)')
# traînées : même somme qu'avant sans neige (ONE · ONE_MINUS_SRC_ALPHA, alpha 0), teinte du sol sous la neige
rep('pos = new Float32Array(R * N * 2 * 3), col = new Float32Array(R * N * 2 * 3), idx = [];', 'pos = new Float32Array(R * N * 2 * 3), cn = BLC2.on ? 4 : 3, col = new Float32Array(R * N * 2 * cn), idx = [];')
rep('geo.setAttribute("color", new THREE.BufferAttribute(col, 3)); geo.setIndex(idx);\n  const mesh = new THREE.Mesh(geo,', 'geo.setAttribute("color", new THREE.BufferAttribute(col, cn)); geo.setIndex(idx);\n  const mesh = new THREE.Mesh(geo, BLC2.on ? Object.assign(new THREE.MeshBasicMaterial({ color: new THREE.Color(0.5, 0.5, 0.5), vertexColors: true, transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, depthWrite: false, side: THREE.DoubleSide, toneMapped: false }), { userData: { noGfx: true } }) :')
rep('U.trail = { mesh, pos, col, N, R, h:', 'U.trail = { mesh, pos, col, cn, N, R, h:')
rep('const Tr = nfxTrail(U), cam = camera.position, life = 0.85; Tr.mesh.visible = true;', 'const Tr = nfxTrail(U), cam = camera.position, life = 0.85, cn = Tr.cn, sn = cn > 3 && typeof SNOW !== "undefined" ? SNOW.k * (0.9 - 0.3 * nk) : 0; Tr.mesh.visible = true;')
rep('const a = (r * Tr.N + i) * 2 * 3; if (i >= H.length - 1 || H.length < 2) { for (let q = 0; q < 6; q++) { Tr.pos[a + q] = 0; Tr.col[a + q] = 0; } continue; }', 'const a = (r * Tr.N + i) * 2 * 3, c = (r * Tr.N + i) * 2 * cn; if (i >= H.length - 1 || H.length < 2) { for (let q = 0; q < 6; q++) Tr.pos[a + q] = 0; for (let q = 0; q < cn * 2; q++) Tr.col[c + q] = 0; continue; }')
rep('Tr.col[a] = Tr.col[a + 3] = _nc.r * f; Tr.col[a + 1] = Tr.col[a + 4] = _nc.g * f; Tr.col[a + 2] = Tr.col[a + 5] = _nc.b * f; } });', 'Tr.col[c] = Tr.col[c + cn] = _nc.r * f; Tr.col[c + 1] = Tr.col[c + cn + 1] = _nc.g * f; Tr.col[c + 2] = Tr.col[c + cn + 2] = _nc.b * f; if (cn > 3) Tr.col[c + 3] = Tr.col[c + 7] = Math.min(1, f * sn); } });')
# three n'envoie les lumières qu'au changement de programme : ces matières ont le leur, sinon une voiture sur deux gardait la pleine lumière
rep('(this.userData && this.userData.carSnow ? "|cs" : ""); };', '(this.userData && this.userData.carSnow ? "|cs" : "") + (this.userData && this.userData.blc2 ? "|bl" : ""); };')
open(f, "w", encoding="utf-8").write(s); print("BLANC2 : posé")
