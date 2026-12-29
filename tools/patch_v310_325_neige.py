#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · NEIGE2 : en avion, la neige et la terre se voient en entier, d'un seul coup (Thomas, 27.12, capture [3]).
· Cause : caméra à plus de 60 m, au téléphone, les dalles du sol ne sont dessinées que jusqu'à 520 + 1,7 × hauteur (1 350 m au plus). Au-delà, on voyait la mer noire.
· Un seul sol lointain (1 dessin, maille de 40 m) prend le relais au-delà de cette distance : même matière que les dalles, donc même neige, même lumière, même rendu.
  Tant que les terres ne sont pas toutes posées, il couvre aussi le proche : plus de carte qui apparaît par morceaux.
· Fabriqué par tranches de 3 ms pendant le jeu, jamais dessiné sur l'accueil. Entre 30 et 60 m, il sort peu à peu de la brume. Au sol, il prend la place des silhouettes lointaines (vertes) quand il y a de la neige.
· Les flocons ne s'arrêtent plus à 90 m de haut pendant la partie.
?sol325=0 pour couper. Usage : python3 tools/patch_v310_325_neige.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const SOLN = {" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("function farTick(dt) { const F = FARW;", r"""/* V310.325 (NEIGE2) · en altitude, au téléphone, la terre et sa neige jusqu'à l'horizon : un seul dessin au-delà des dalles · ?sol325=0 */
const SOLN = { on: PHONE && !/[?&]sol325=0\b/.test(location.search), m: null, B: null, u: { value: 0 }, f: { value: 1 }, c: { value: 5600 } };
function solPas() { const F = FARW, cs = 40; let B = SOLN.B;
  if (!B) { const nx = Math.ceil(F.nx * F.cs / cs) + 1, nz = Math.ceil(F.nz * F.cs / cs) + 1, n = nx * nz; B = SOLN.B = { nx, nz, H: new Float32Array(n), pos: new Float32Array(n * 3), col: new Uint8Array(n * 3), nor: new Int8Array(n * 3), idx: [], a: 0, b: 0 }; }
  const { nx, nz, H, pos, col, nor, idx } = B, t0 = performance.now(), ss = (a, b, t) => { t = Math.min(1, Math.max(0, (t - a) / (b - a))); return t * t * (3 - 2 * t); }, mx = (A, C, t) => [A[0] + (C[0] - A[0]) * t, A[1] + (C[1] - A[1]) * t, A[2] + (C[2] - A[2]) * t];
  while (B.a < nz && performance.now() - t0 < 3) { const iz = B.a++, z = F.z0 + iz * cs; for (let ix = 0; ix < nx; ix++) { const x = F.x0 + ix * cs, k = ix + iz * nx; let h = -6; try { h = landH(x, z); } catch (e) {} H[k] = h;
      pos[k * 3] = x; pos[k * 3 + 1] = h - Math.min(2.5, 0.35 + Math.max(0, h) * 0.4); pos[k * 3 + 2] = z;   /* sous les vraies dalles, au-dessus de la mer */
      const nn = 0.5 + 0.5 * Math.sin(x * 0.013 + Math.sin(z * 0.011) * 2.1) * Math.cos(z * 0.017 + x * 0.004), j = 0.95 + 0.1 * Math.sin(x * 0.031 + z * 0.027); let r = mx([0.83, 0.78, 0.62], mx([0.38, 0.52, 0.3], [0.2, 0.34, 0.19], nn * 0.85), ss(1.2, 6, h)); r = mx(r, [0.56, 0.52, 0.36], ss(55, 115, h) * (0.4 + 0.4 * nn)); r = mx(r, [0.6, 0.58, 0.55], ss(120, 200, h)); for (let q = 0; q < 3; q++) col[k * 3 + q] = Math.min(255, r[q] * j * 255); } }
  if (B.a < nz) return;
  while (B.b < nz && performance.now() - t0 < 3) { const iz = B.b++; for (let ix = 0; ix < nx; ix++) { const k = ix + iz * nx, x0 = H[k - (ix ? 1 : 0)], x1 = H[k + (ix < nx - 1 ? 1 : 0)], z0 = H[k - (iz ? nx : 0)], z1 = H[k + (iz < nz - 1 ? nx : 0)], a = x0 - x1, c = z0 - z1, l = Math.hypot(a, 2 * cs, c); nor[k * 3] = a / l * 127; nor[k * 3 + 1] = 2 * cs / l * 127; nor[k * 3 + 2] = c / l * 127;
      if (ix < nx - 1 && iz < nz - 1 && Math.max(H[k], H[k + 1], H[k + nx], H[k + nx + 1]) > -0.3) idx.push(k, k + nx, k + 1, k + 1, k + nx, k + nx + 1); } }
  if (B.b < nz) return;
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(pos, 3)); g.setAttribute("color", new THREE.BufferAttribute(col, 3, true)); g.setAttribute("normal", new THREE.BufferAttribute(nor, 3, true)); g.setIndex(new THREE.BufferAttribute(new Uint16Array(idx), 1)); g.userData.farw = 1;
  const m = new THREE.MeshLambertMaterial({ vertexColors: true }), k0 = m.customProgramCacheKey; m.onBeforeCompile = sh => { sh.uniforms.uSolMin = SOLN.u; sh.uniforms.uSolF = SOLN.f; sh.uniforms.uSolC = SOLN.c;
    /* au-delà de 80 % de la portée de la caméra, ramené vers l'œil le long du même rayon, comme les silhouettes (V310.48) */
    sh.vertexShader = "uniform float uSolF;\nuniform float uSolC;\nvarying float vSolD;\n" + sh.vertexShader.replace("#include <project_vertex>", "#include <project_vertex>\nfloat solD = length(mvPosition.xyz), solZ = -mvPosition.z, solK = uSolC * 0.8;\nif (solD > solK) { mvPosition.xyz *= (solK + uSolC * 0.18 * (1.0 - exp(-(solD - solK) / (uSolC * 0.6)))) / solD; gl_Position = projectionMatrix * mvPosition; }").replace("#include <fog_vertex>", "#include <fog_vertex>\nfogDepth = solZ * uSolF;\nvSolD = distance((modelMatrix * vec4(transformed, 1.0)).xz, cameraPosition.xz);"); sh.fragmentShader = "uniform float uSolMin;\nvarying float vSolD;\n" + sh.fragmentShader.replace("#include <clipping_planes_fragment>", "#include <clipping_planes_fragment>\nif (vSolD < uSolMin) discard;"); };
  farFog(m, 0.25); m.customProgramCacheKey = function () { return "sol325" + k0.call(this); };
  const o = SOLN.m = new THREE.Mesh(g, m); o.name = "sol-lointain"; o.frustumCulled = false; o.matrixAutoUpdate = false; o.userData.dyn = 1; o.visible = false; scene.add(o); SOLN.B = null; if (typeof chgLance === "function") try { chgLance([o], undefined, 5); } catch (e) {} }
function solTick() { if (!SOLN.on || !G.started || !camera) return; if (!SOLN.m) { if (G.mode === "play") try { solPas(); } catch (e) { SOLN.on = false; console.warn("sol lointain", e); } return; }
  /* entre 30 et 60 m, la brume du lointain se lève peu à peu · au ras du sol, il remplace les silhouettes seulement quand il y a de la neige */
  const y = camera.position.y, F = FARW, v = (y > 30 || (F.on && SNOW.u.value > 0)) && !G.inside && !(G.mode === "map" && G.map3d) && !(CINE && CINE.on) && !window.__nofar; SOLN.m.visible = v; if (!v) return;
  const t = clamp((y - 30) / 30, 0, 1); SOLN.f.value = 4 - 3 * t * t * (3 - 2 * t); SOLN.c.value = camera.far;
  SOLN.u.value = y > 60 ? (RGNL.r && !RGNL.done ? 0 : Math.min(1350, 520 + y * 1.7) - 15) : FOGC.far * 1.06 + 20; if (F.mT) F.mT.visible = false; }
{ const ft = farTick; farTick = function (dt) { ft(dt); solTick(); }; }
function farTick(dt) { const F = FARW;""")

# les flocons suivent l'avion
rep("hi = cp.y - Math.max(0, GH(cp.x, cp.z)) > 90; sn.visible", "hi = cp.y - Math.max(0, GH(cp.x, cp.z)) > (G.mode === \"play\" && !/[?&]sol325=0\\b/.test(location.search) ? 900 : 90); sn.visible")
open(f, "w", encoding="utf-8").write(s); print("posé")
