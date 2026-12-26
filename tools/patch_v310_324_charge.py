#!/usr/bin/env python3
"""V310.324 · TEL1 · La fin du chargement sur appareil modeste (départs entre 84 et 89 %)
Mesuré au cloud, format téléphone, processeur freiné 4 fois (tools/banc_developpeur/charge4.js) :
· 80 à 88 % = la préparation des programmes de la carte graphique. Le moteur (three r128) attend la fin de chacun avant de lancer le suivant.
Après :
· Tous les programmes sont lancés d'abord, les textures partent pendant qu'ils se préparent, puis chaque matière est terminée quand son programme est prêt (KHR_parallel_shader_compile, sinon chemin d'avant).
Essayé et retiré : étaler les premières images à 99 % (blocages plus courts, mais entrée en jeu 4 s plus tard au cloud).
Rien ne change à l'écran : mêmes programmes, mêmes pièces. Témoin : ?charge=0 · rapport : window.__charge()
Usage : python3 tools/patch_v310_324_charge.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const CHG = {" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

# 1. programmes lancés tous ensemble
rep("async function compileSliced() { const L = [], lights = [],",
"""/* V310.324 (TEL1) · fin du chargement : chgLance lance tous les programmes sans attendre (la lecture du résultat est interrompue, CHG.stop), chgAttend laisse la carte graphique finir, puis le chemin d'avant termine chaque matière sans plus rien compiler */
const CHG = { on: !/[?&]charge=0\\b/.test(location.search), ext: undefined, stop: {}, pend: new Set(), n: 0, t0: 0, ms: 0 };
window.__charge = () => ({ on: CHG.on, programmes: CHG.n, attente: CHG.pend.size, attenteMs: Math.round(CHG.ms) });
function chgExt() { if (CHG.ext === undefined) { try { CHG.ext = renderer.getContext().getExtension("KHR_parallel_shader_compile") || null; } catch (e) { CHG.ext = null; } } return CHG.ext; }
async function chgLance(L, lights) { if (!CHG.on || !chgExt()) return; const r = renderer, gl = r.getContext(), pr = r.properties, vus = new Set(), trav = scene.traverse, travV = scene.traverseVisible, own = (o, k) => Object.prototype.hasOwnProperty.call(o, k), oT = own(scene, "traverse"), oV = own(scene, "traverseVisible"), ids = new WeakMap(); let nid = 0, i = 0, t = performance.now(); CHG.t0 = CHG.t0 || t;
  const cle = o => { let k = (o.isInstancedMesh ? (o.instanceColor ? "c" : "i") : "") + (o.isSkinnedMesh ? "k" + (o.skeleton && o.skeleton.bones ? o.skeleton.bones.length : 0) : "") + (o.geometry && o.geometry.attributes && o.geometry.attributes.color && o.geometry.attributes.color.itemSize === 4 ? "a" : ""); for (const m of Array.isArray(o.material) ? o.material : [o.material]) { if (!m) continue; let q = ids.get(m); if (!q) ids.set(m, q = ++nid); k += "|" + q; } return k; };
  while (i < L.length) { const gp = gl.getProgramParameter, cp = gl.createProgram, oG = own(gl, "getProgramParameter"), oC = own(gl, "createProgram"), dbg = r.debug.checkShaderErrors;
    try { r.debug.checkShaderErrors = false; gl.createProgram = function () { const p = cp.call(gl); CHG.pend.add(p); CHG.n++; return p; };
      gl.getProgramParameter = function (p, q) { if ((q === 35718 || q === 35721) && CHG.pend.has(p)) throw CHG.stop; return gp.call(gl, p, q); };
      scene.traverse = cb => { while (i < L.length) { const o = L[i++], k = cle(o); if (vus.has(k)) continue; vus.add(k); try { cb(o); } catch (e) { if (e !== CHG.stop) CHG.err = (CHG.err || 0) + 1; } if (performance.now() - t > 60) break; } }; scene.traverseVisible = cb => { for (const o of lights) cb(o); }; r.compile(scene, camera); }
    catch (e) { CHG.err = (CHG.err || 0) + 1; }
    finally { if (oG) gl.getProgramParameter = gp; else delete gl.getProgramParameter; if (oC) gl.createProgram = cp; else delete gl.createProgram; r.debug.checkShaderErrors = dbg; if (oT) scene.traverse = trav; else delete scene.traverse; if (oV) scene.traverseVisible = travV; else delete scene.traverseVisible; }
    await new Promise(ok => setTimeout(ok, 0)); t = performance.now(); } }
async function chgAttend(max, cb) { if (!CHG.pend.size) return; const gl = renderer.getContext(), t0 = performance.now(), n0 = CHG.pend.size; try { gl.flush(); } catch (e) {}
  while (CHG.pend.size && performance.now() - t0 < max) { let q = 0; for (const p of CHG.pend) { let ok = true; try { ok = gl.getProgramParameter(p, CHG.ext.COMPLETION_STATUS_KHR) !== false; } catch (e) {} if (ok) CHG.pend.delete(p); if (++q >= 40) break; } if (cb) cb(1 - CHG.pend.size / n0); if (CHG.pend.size) await new Promise(ok => setTimeout(ok, 30)); }
  CHG.pend.clear(); CHG.ms += performance.now() - t0; }
async function compileSliced() { const L = [], lights = [],""")
rep("scene.traverse(o => { if (o.material) L.push(o); }); scene.traverseVisible(o => { if (o.isLight) lights.push(o); }); let i = 0;",
    "scene.traverse(o => { if (o.material) L.push(o); }); scene.traverseVisible(o => { if (o.isLight) lights.push(o); }); let i = 0; if (CHG.on && chgExt()) { await chgLance(L, lights); bwp(0.88, 0.9); try { await upNear(); CHG.up = 1; } catch (e) {} await chgAttend(12000, k => bwp(0.89 + 0.06 * k, 0.95)); }")
rep("while (i < L.length) { bwp(0.86 + 0.08 * i / L.length, 0.94); const lot", "while (i < L.length) { bwp(CHG.up ? 0.95 + 0.04 * i / L.length : 0.86 + 0.08 * i / L.length, CHG.up ? 0.99 : 0.94); const lot")
rep("bwp(0.95 + 0.04 * q++ / Math.max(1, T.length), 0.99); const pr = renderer.properties.get(t);", "if (!CHG.on || !CHG.ext || CHG.up) bwp(0.95 + 0.04 * q++ / Math.max(1, T.length), 0.99); else bwp(0.88 + 0.02 * q++ / Math.max(1, T.length), 0.91); const pr = renderer.properties.get(t);")
rep("try { await upNear(); } catch (e) {} bwp(1);", "if (!CHG.up) try { await upNear(); } catch (e) {} bwp(1);")
# 2. même chose pour les objets posés par l'accueil et le départ
rep("let i = 0, t = performance.now(); window.__plWarmN = L.length;", "let i = 0, t = performance.now(); window.__plWarmN = L.length; window.__plWarmF = 0.02; if (CHG.on && chgExt()) { await chgLance(L, lights); await chgAttend(8000, k => { window.__plWarmF = 0.05 + 0.25 * k; }); t = performance.now(); }")
open(f, "w", encoding="utf-8").write(s)
print("posé")
