#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · REVE1 : le rêve du début fluide sur téléphone (Thomas, 27.12 : environ 15 images par seconde à la prise de la voiture, chargement trop long, écran rose). ?reve325=0 pour couper.
· Le saut d'images voulu depuis la V308 au-dessus de 18 m/s est retiré : le rêve se joue à la cadence du jeu.
· Sous le voile « La ville se construit. », complètement opaque, la scène du titre n'est plus dessinée : tout le temps va aux zones, qui s'enchaînent sans pause.
· La vue du siège est dessinée une fois sous le voile : le flash blanc rose n'attend plus sa préparation, et il est plus court.
· La qualité automatique ne juge pas les images de chargement (voile, première seconde du rêve, réveil).
· Le miroir et les programmes de la chambre se préparent pendant la conduite, par petites tranches : le blanc du réveil n'attend plus.
Usage : python3 tools/patch_v310_325_reve.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const R325 = {" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

# 1. dessin
rep("  if (DREAM.on && !DREAM.intro && !DREAM.waking && G.car && Math.abs(G.car.v) > 18) {",
    "  if (R325.on) { if (reveVoile()) return; }\n  else if (DREAM.on && !DREAM.intro && !DREAM.waking && G.car && Math.abs(G.car.v) > 18) {")
rep("function startDream() {", """/* V310.325 (REVE1) · le rêve du début · ?reve325=0 */
const R325 = { on: !/[?&]reve325=0(&|$)/.test(location.search), plein: false, sautees: 0 };
/* le voile couvre tout l'écran : rien à dessiner dessous */
function reveVoile() { const v = DREAM.veil; if (!v || !R325.plein || !v.isConnected || v.classList.contains("off")) return false; R325.sautees++; reveJuge(); return true; }
/* la qualité automatique repart à zéro après un chargement */
function reveJuge() { const PF = loop.pf; if (PF) { PF.last = performance.now(); PF.t = 0; PF.n = -1; PF.sl = 0; PF.bad = 0; } }
/* sous le voile encore opaque : trois images depuis le siège (textures, pièces et programmes partent maintenant), puis la vue du début */
function revePret(fin) { const k = window.__camK, n = i => requestAnimationFrame(() => { if (!DREAM.on) { fin(); return; } if (i) { n(i - 1); return; } G.camView = 0; G.fpv = false; G.snapCam = true; window.__camK = k; DREAM.t0 = performance.now(); fin(); }); window.__camK = null; G.camView = 3; G.fpv = true; G.snapCam = true; n(2); }
function startDream() {""")

# 2. zones enchaînées sous le voile
rep("""DREAM.tap = performance.now(); requestAnimationFrame(() => f.classList.add("on"));""",
    """DREAM.tap = performance.now(); requestAnimationFrame(() => f.classList.add("on")); R325.plein = false; if (R325.on) setTimeout(() => { R325.plein = true; }, 420);""")
rep("""if (DEFER.on && !DEFER.done) runDeferred("veil", 40);""", """if (DEFER.on && !DEFER.done) runDeferred("veil", R325.on ? 0 : 40);""")
rep("performance.now() - t0 < 8000) { setTimeout(go2, 120); return; }", "performance.now() - t0 < 8000) { setTimeout(go2, R325.on ? 30 : 120); return; }")

# 3. première image
rep("DREAM.veil = null; if (v) requestAnimationFrame(() => requestAnimationFrame(() => { DREAM.t0 = performance.now();",
    "DREAM.veil = null; if (v) (R325.on ? g => { DREAM.pret = () => revePret(() => requestAnimationFrame(() => requestAnimationFrame(g))); } : g => requestAnimationFrame(() => requestAnimationFrame(g)))((() => { reveJuge(); DREAM.t0 = performance.now();")
rep("""  const d = document.createElement("div"); d.id = "dreamUI";""",
    """  if (DREAM.pret) { const p = DREAM.pret; DREAM.pret = null; p(); }
  const d = document.createElement("div"); d.id = "dreamUI";""")

# 4. flash court pendant le rêve
rep("function xFlash(then) {", "function xFlash(then, court) {")
rep("""setTimeout(() => { then(); setTimeout(() => { f.classList.add("off"); setTimeout(() => f.remove(), 1000); }, 160); }, 300); }""",
    """setTimeout(() => { then(); setTimeout(() => { if (court) f.style.transitionDuration = ".5s"; f.classList.add("off"); setTimeout(() => f.remove(), 1000); }, court ? 90 : 160); }, court ? 260 : 300); }""")
rep("""G.camView = 3; G.fpv = true; G.snapCam = true; }); }""", """G.camView = 3; G.fpv = true; G.snapCam = true; }, R325.on); }""")

rep("""DREAM.finA = null; wakeScene(f); }, 750);""", """DREAM.finA = null; wakeScene(f); if (R325.on) { reveJuge(); setTimeout(reveJuge, 1500); } }, 750);""")

# 5. le réveil : le miroir et les matières jamais dessinées (la chambre) se préparent pendant la conduite, par petites tranches
rep("async function chgLance(L, lights) {", "async function chgLance(L, lights, tranche = 60) {")
rep("if (performance.now() - t > 60) break; } }; scene.traverseVisible = cb => { for (const o of lights) cb(o); }; r.compile(scene, camera); }", "if (performance.now() - t > tranche) break; } }; scene.traverseVisible = cb => { for (const o of lights) cb(o); }; r.compile(scene, camera); }")
rep("function startDream() {", """/* seulement les matières que la carte graphique n'a jamais vues : celles à l'écran ne bougent pas · lancées toutes d'abord, puis terminées une par une quand elles sont prêtes */
async function reveReveil() { if (!CHG.on || !chgExt() || !mirrorBuild()) return; const pr = renderer.properties, L = [], lights = [], vu = new Set(); scene.traverseVisible(o => { if (o.isLight) lights.push(o); });
  scene.traverse(o => { if (!o.material) return; const M = Array.isArray(o.material) ? o.material : [o.material]; if (M.some(m => m && !vu.has(m) && !pr.get(m).programs)) { M.forEach(m => vu.add(m)); L.push(o); } }); const d = o => { const e = o.matrixWorld.elements; return Math.hypot(e[12] - HX, e[14] - HZ); }; L.sort((x, y) => d(x) - d(y)); R325.rv = L.length; await chgLance(L, lights, 5); await chgAttend(8000);
  const t = scene.traverse, tv = scene.traverseVisible, own = k => Object.prototype.hasOwnProperty.call(scene, k), a = own("traverse"), b = own("traverseVisible");
  for (const o of L) { if (!DREAM.on || DREAM.waking) return; try { scene.traverse = cb => cb(o); scene.traverseVisible = cb => { for (const l of lights) cb(l); }; renderer.compile(scene, camera); } catch (e) {} finally { if (a) scene.traverse = t; else delete scene.traverse; if (b) scene.traverseVisible = tv; else delete scene.traverseVisible; } R325.rf = (R325.rf || 0) + 1; if (R325.rf % 3 === 0) await new Promise(ok => setTimeout(ok, 16)); } }
function startDream() {""")
rep("  if (T > 2.2 && DREAM.ui)", "  if (R325.on && T > 12.2 && !R325.r) { R325.r = 1; reveReveil().catch(() => {}); }\n  if (T > 2.2 && DREAM.ui)")
open(f, "w", encoding="utf-8").write(s); print("posé")
