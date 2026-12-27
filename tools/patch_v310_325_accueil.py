#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · REVE1, 2e partie : l'écran blanc rose à l'entrée du jeu (Thomas, 27.12 : chargement trop long, écran rose). ?acc325=0 pour couper.
Mesuré au banc : la première image de l'accueil envoyait d'un bloc environ 230 textures et 1 500 pièces à la carte graphique, pendant que le flash blanc rose couvrait l'écran.
Après : dès que « Touchez pour entrer » s'affiche, et pendant l'intro, ces pièces partent par tranches de 6 ms dans une petite image cachée. Rien ne change à l'écran.
Téléphones seulement, constancy.fr seulement (les plateformes n'ont pas ce flash).
Usage : python3 tools/patch_v310_325_accueil.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const ACP = {" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("function titleScreen() {", r"""/* V310.325 (REVE1) · l'accueil prêt avant le flash · ?acc325=0 · rapport : window.__acp() */
const ACP = { on: !/[?&]acc325=0(&|$)/.test(location.search), fin: false, n: 0, faits: 0, ms: 0, max: 0, err: 0 };
window.__acp = () => Object.assign({}, ACP);
async function accPret() { if (!ACP.on || PORTAL || !TOUCH_DEV() || !renderer || SOCIAL_DIRECT()) return; const pas = () => new Promise(ok => requestAnimationFrame(ok)); await pas(); if (ACP.fin) return;
  const r = renderer, tc = TCAM.t; try { titleCam(0); } catch (e) { return; } TCAM.t = tc; camera.updateMatrixWorld(); const cam = camera.clone(); cam.matrixWorld.copy(camera.matrixWorld); cam.matrixWorldInverse.copy(camera.matrixWorldInverse); cam.projectionMatrix.copy(camera.projectionMatrix); cam.matrixAutoUpdate = false;
  const F = new THREE.Frustum().setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse)), L = [], N = [], vus = new WeakSet();
  const liste = () => { L.length = N.length = 0; try { for (let k = DCULL.k ? Math.ceil(DCULL.list.length / 900) : 1; k > 0; k--) distCull(0); } catch (e) {} /* les petits objets lointains s'éteignent avant la première image */ scene.updateMatrixWorld(); scene.traverseVisible(o => { if (o.isLight) { N.push(o); return; } if (vus.has(o) || !(o.isMesh || o.isPoints || o.isLine) || !o.material || !o.geometry || !o.layers.test(cam.layers)) return; try { if (o.frustumCulled === false || F.intersectsObject(o)) { L.push(o); vus.add(o); } } catch (e) {} }); ACP.n += L.length; };
  const src = FXR.on && FXR.comp ? FXR.comp.renderTarget1 : null, rt = src ? src.clone() : new THREE.WebGLRenderTarget(64, 32); rt.setSize(64, 32); if (src && src.samples) rt.samples = src.samples;
  const rien = () => {}; for (let tour = 0; tour < 60 && !ACP.fin; tour++) { if (tour) await new Promise(ok => setTimeout(ok, 400)); if (ACP.fin) break; if (tour === 1 && !ACP.touche) { try { updateWorldLife(0.016); titleCam(0); TCAM.t = tc; ACP.vie = 1; } catch (e) { ACP.err++; } await pas(); } /* un premier tour de vie de la ville (affiches, passants de la vue), seulement tant que le joueur n'a pas touché */ liste(); if (!L.length) continue; /* les terres se posent encore : on repasse */
  if (CHG.on && chgExt()) { await chgLance(L, N, 6); await chgAttend(4000); }
  let i = 0;
  while (i < L.length && !ACP.fin) { await pas(); if (ACP.fin) break; const i0 = i, t0 = performance.now(), K = scene.children, au = scene.autoUpdate, sm = r.shadowMap, sa = sm.autoUpdate, sn = sm.needsUpdate, ob = scene.onBeforeRender, oa = scene.onAfterRender, bg = scene.background, T = r.getRenderTarget();
    try { scene.autoUpdate = false; sm.autoUpdate = false; sm.needsUpdate = false; scene.onBeforeRender = rien; scene.onAfterRender = rien; r.setRenderTarget(rt); /* une pièce à la fois, sans ses enfants */
      do { const lot = L.slice(i, i + 6), E = lot.map(o => o.children); i += lot.length; lot.forEach(o => { o.children = []; }); scene.children = N.concat(lot); try { r.render(scene, cam); } catch (e) { ACP.err++; } finally { lot.forEach((o, k) => { o.children = E[k]; }); } } while (i < L.length && performance.now() - t0 < 6); }
    finally { scene.children = K; scene.autoUpdate = au; sm.autoUpdate = sa; sm.needsUpdate = sn; scene.onBeforeRender = ob; scene.onAfterRender = oa; scene.background = bg; r.setRenderTarget(T); }
    ACP.faits += i - i0; const d = performance.now() - t0; ACP.ms += d; if (d > ACP.max) ACP.max = d; } }
  try { rt.dispose(); } catch (e) {} }
function titleScreen() { ACP.fin = true;""")
rep("""built.then(() => { bootReady = true; G.villeOk = 1;""", """built.then(() => { bootReady = true; G.villeOk = 1; accPret().catch(e => { ACP.err++; console.warn("accueil prêt", e); });""")
rep("  const introPlayed = gate.then(", "  gate.then(() => { ACP.touche = 1; }).catch(() => {});\n  const introPlayed = gate.then(")
open(f, "w", encoding="utf-8").write(s); print("posé")
