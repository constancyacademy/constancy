# V310.234a (Thomas, 8/12 17h13 : « pour le 25, il faut que toute la ville soit enneigée ») · neige posée sur tout ce qui regarde vers le ciel (toits, routes, trottoirs, pelouses, arbres, relief)
# · dans le shader (aucun modèle en plus, aucun appel de dessin en plus) : la couleur tire vers le blanc selon la pente de la surface
# · progressive : 20/12 25 % · 21/12 40 % · 22/12 55 % · 23/12 70 % · 24, 25 et 26/12 100 % · 27/12 au 6/1 70 % · avant le 20 : rien
# · ?neige=0 à 1 pour forcer (aperçus, réels, visuels des fiches) · jamais sur les personnages, voitures, vitres, eau, néons (matériaux transparents, lumineux ou d'objets de moins de 3,5 m)
# · stat neige-<pourcentage> une fois
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "SNOWC" not in s
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
F = r'''/* V310.234a · ville enneigée (Noël) */
const SNOWC = { k: 0, done: new Set(), small: new Set(), t: 0, st: 0 };
(function () { try { const C = THREE.ShaderChunk; if (C.__snow) return; C.__snow = 1;
  C.common = C.common + "\n#ifdef SNOW_K\nvarying float vSnow;\n#endif\n";
  C.project_vertex = C.project_vertex + "\n#ifdef SNOW_K\n{ vec3 snN = objectNormal;\n#ifdef USE_INSTANCING\nsnN = mat3(instanceMatrix) * snN;\n#endif\nvSnow = smoothstep(0.42, 0.82, normalize(mat3(modelMatrix) * snN).y) * SNOW_K; }\n#endif\n";
  C.color_fragment = C.color_fragment + "\n#ifdef SNOW_K\ndiffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.9, 0.93, 0.98), vSnow);\n#endif\n"; } catch (e) {} })();
function snowLevel() { const q = /[?&]neige=([\d.]+)/.exec(location.search); if (q) return clamp(+q[1], 0, 1); let d = 0; try { d = xmasDay(); } catch (e) {} if (!d || d < 20) return 0; if (d >= 24 && d <= 26) return 1; if (d > 26) return 0.7; return [0.25, 0.4, 0.55, 0.7][d - 20]; }
function snowApply() { const k = SNOWC.k; if (!(k > 0)) return; const big = [], lit = m => m && !m.transparent && (m.isMeshLambertMaterial || m.isMeshPhongMaterial || m.isMeshStandardMaterial) && !(m.emissive && (m.emissive.r + m.emissive.g + m.emissive.b) > 0.9);
  scene.traverse(o => { if (!o.isMesh || o.isSkinnedMesh) return; const ms = [].concat(o.material); let r = 0; try { if (!o.geometry.boundingSphere) o.geometry.computeBoundingSphere(); r = o.geometry.boundingSphere.radius * Math.max(o.scale.x, o.scale.y, o.scale.z); } catch (e) {} const ok = o.isInstancedMesh ? o.count > 12 : r >= 3.5; ms.forEach(m => { if (!m) return; if (ok) big.push(m); else SNOWC.small.add(m); }); });
  let n = 0; big.forEach(m => { if (SNOWC.done.has(m) || SNOWC.small.has(m) || !lit(m)) return; SNOWC.done.add(m); m.defines = Object.assign({}, m.defines, { SNOW_K: k.toFixed(2) }); m.needsUpdate = true; n++; }); return n; }
function snowCoverTick() { if (!G.playT0 || SNOWC.k < 0) return; const now = performance.now(); if (now - SNOWC.t < (SNOWC.t ? 12000 : 0)) return; SNOWC.t = now; if (!SNOWC.k) { SNOWC.k = snowLevel(); if (!SNOWC.k) { SNOWC.k = -1; return; } } const n = snowApply(); if (n && !SNOWC.st) { SNOWC.st = 1; try { stat("neige-" + Math.round(SNOWC.k * 100)); } catch (e) {} } }
setInterval(() => { try { snowCoverTick(); } catch (e) {} }, 1500); window.__SNOWC = () => SNOWC; /* pour tests/ville_enneigee.js */
'''
rep('function snowPouf(k) {', F + 'function snowPouf(k) {')
open(p, "w", encoding="utf-8").write(s); print("234a ok")
