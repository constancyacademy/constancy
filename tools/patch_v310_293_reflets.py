#!/usr/bin/env python3
# V310.293 · carrosseries qui reflètent le ciel et la rue (graphismes vers GTA IV)
#  · une seule carte d'environnement (cube 64 px dessiné par le jeu : ciel, horizon clair, silhouettes d'immeubles, bitume)
#  · posée sur les matériaux des voitures AVANT leur premier rendu (modèle partagé, puis voitures dessinées par le jeu) : aucune recompilation en jeu
#  · jour / nuit : on redessine la carte (envoi de texture seulement) et on règle la force du reflet
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        raise SystemExit("compte %d au lieu de %d pour : %s" % (c, n, a[:90]))
    s = s.replace(a, b)

JS = r'''/* V310.293 : reflets des carrosseries */
const CENV = { tex: null, mats: [], night: -1, on: !/[?&]noenv=1/.test(location.search), r: +((location.search.match(/[?&]envr=([\d.]+)/) || [])[1] || 0.5), add: /[?&]envadd=1/.test(location.search) };
function cenvDraw(night) { const F = CENV.faces; const side = (c, i) => { const g = c.getContext("2d"), W = 64; const gr = g.createLinearGradient(0, 0, 0, W);
    if (night) { gr.addColorStop(0, "#05060d"); gr.addColorStop(0.46, "#1a1530"); gr.addColorStop(0.5, "#3a2c55"); gr.addColorStop(0.53, "#0d0c12"); gr.addColorStop(1, "#060607"); }
    else { gr.addColorStop(0, "#5f98e0"); gr.addColorStop(0.4, "#bcd6f4"); gr.addColorStop(0.495, "#ffffff"); gr.addColorStop(0.505, "#2c2e33"); gr.addColorStop(0.7, "#3a3c41"); gr.addColorStop(1, "#1c1d20"); }
    g.fillStyle = gr; g.fillRect(0, 0, W, W);
    for (let k = 0; k < 7; k++) { const x = (k * 11 + i * 7) % 64, w = 6 + ((k * 13 + i) % 5), h = 6 + ((k * 29 + i * 3) % 17); g.fillStyle = night ? "rgba(8,8,14,.95)" : "rgba(40,46,58,.9)"; g.fillRect(x, 32 - h, w, h);
      if (night) for (let y = 32 - h + 2; y < 31; y += 3) for (let xx = x + 1; xx < x + w - 1; xx += 2) if ((xx * 7 + y * 3 + k) % 5 === 0) { g.fillStyle = (xx + y) % 3 ? "rgba(255,210,150,.9)" : "rgba(255,80,190,.9)"; g.fillRect(xx, y, 1, 1); } } };
  F.forEach((c, i) => { const g = c.getContext("2d"); if (i === 2) { g.fillStyle = night ? "#07080f" : "#86b6ee"; g.fillRect(0, 0, 64, 64); } else if (i === 3) { g.fillStyle = night ? "#050506" : "#232427"; g.fillRect(0, 0, 64, 64); } else side(c, i); });
  CENV.tex.needsUpdate = true; }
function cenvInit() { if (CENV.tex || !CENV.on) return; CENV.faces = [0, 1, 2, 3, 4, 5].map(() => { const c = document.createElement("canvas"); c.width = c.height = 64; return c; }); CENV.tex = new THREE.CubeTexture(CENV.faces); cenvDraw(false); CENV.night = 0; }
function cenvApply(root) { if (!CENV.on) return; try { cenvInit(); root.traverse(o => { if (!o.isMesh || !o.material) return; [].concat(o.material).forEach(m => { if (!m || m.userData.cenv || m.envMap || !(m.isMeshPhongMaterial || m.isMeshLambertMaterial)) return; if (m.transparent && m.opacity < 0.3) return; if (m.blending === THREE.AdditiveBlending) return; m.userData.cenv = 1; m.envMap = CENV.tex; m.combine = CENV.add ? THREE.AddOperation : THREE.MixOperation; m.userData.cenvK = m.isMeshPhongMaterial ? 1 : 0.35; m.reflectivity = CENV.r * m.userData.cenvK; if (m.isMeshPhongMaterial) { const prev = m.onBeforeCompile; m.onBeforeCompile = function (sh, r) { if (prev) prev.call(this, sh, r); sh.fragmentShader = sh.fragmentShader.replace("#include <envmap_fragment>", "float cenvF = 0.12 + 0.88 * pow(1.0 - clamp(abs(dot(normalize(normal), normalize(vViewPosition))), 0.0, 1.0), 3.0);\n#define reflectivity (reflectivity * cenvF)\n#include <envmap_fragment>\n#undef reflectivity"); }; } m.needsUpdate = true; CENV.mats.push(m); }); }); } catch (e) {} }
function cenvTick() { if (!CENV.tex) return; const nk = typeof nightK === "number" ? nightK : 0, n = nk > 0.5 ? 1 : 0; if (n !== CENV.night) { CENV.night = n; cenvDraw(!!n); } const r = CENV.r * (n ? 0.4 : 1) * (G.inside ? 0 : 1); if (Math.abs(r - (CENV.rr == null ? -1 : CENV.rr)) > 0.004) { CENV.rr = r; CENV.mats.forEach(m => { m.reflectivity = r * (m.userData.cenvK || 1); }); } }
function cenvScan() { if (!CENV.on || !scene) return; const t = performance.now(); if (t - (CENV.st || 0) < 1500) return; CENV.st = t; for (const o of scene.children) if (o.userData && o.userData.isCar && !o.userData.cenv) { o.userData.cenv = 1; cenvApply(o); } }
'''
rep("const SHAKE = { k: 0, o: new THREE.Vector3() };", JS + "const SHAKE = { k: 0, o: new THREE.Vector3() };")
# modèle partagé : avant la première copie
rep('const M = MODELS[key]; if (!M) return null; if (key === "car_city3" && !M.dfix)',
    'const M = MODELS[key]; if (!M) return null; if (!M.cenv && !M.skinned && /^(car_|bus|firetruck|ambulance|crewcar|taxi|police|truck|van)/.test(key)) { M.cenv = 1; cenvApply(M.proto); } /* V310.293 */ if (key === "car_city3" && !M.dfix)')
rep("try { sunShadowTick(); } catch (e) {}", "try { sunShadowTick(); } catch (e) {} try { cenvScan(); cenvTick(); } catch (e) {}")

open(P, "w", encoding="utf-8").write(s)
print("ok")
