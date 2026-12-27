#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · Chauffe et fluidité : gens des toits invisibles de la rue (Thomas, 27.12 à 17h53).
Fêtards et baigneurs des toits : 25 personnages animés et dessinés à chaque image jusqu'à 480 m, alors que le bord du toit les cache depuis la rue (0 point à l'écran sur 3 vues sur 4, 12 points sur la dernière).
Vu de plus bas que le toit : Une personne dont le bord du toit ne laisse pas dépasser au moins un point et demi à l'écran n'est ni animée ni dessinée, et les ombres posées à plat sur le toit ne sont pas dessinées. Dès que la caméra est au-dessus du toit (avion, hélicoptère, autre toit) : Rien ne change.
Témoin : ?toits=0. Usage : python3 tools/patch_v310_325_toits.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "function toitGens(" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("RPOOL.list.push({ g, ppl, x: cx, z: cz, y: h });", "RPOOL.list.push({ g, ppl, x: cx, z: cz, y: h, w, d });")
rep("ROOFP.list.push({ g, ppl, pts, x: cx, z: cz, y: h });", "ROOFP.list.push({ g, ppl, pts, x: cx, z: cz, y: h, w, d });")
rep("if (p.g.visible !== vis) { p.g.visible = vis; p.ppl.forEach(h => h.visible = vis); } }); }", "if (p.g.visible !== vis) { p.g.visible = vis; p.ppl.forEach(h => h.visible = vis); } if (vis) toitGens(p); }); }")
rep("p.g.visible = vis; p.ppl.forEach(h => h.visible = vis); } if (!vis) return; near =", "p.g.visible = vis; p.ppl.forEach(h => h.visible = vis); } if (!vis) return; toitGens(p); near =")
rep("function updateRoofPools(dt) {", """/* V310.325 · gens des toits : vus de plus bas que le toit, son bord les cache · la ligne de la caméra au sommet de la tête passe au bord du toit à une hauteur connue, ce qui dépasse est compté en points à l'écran · moins d'un point et demi : ni animé ni dessiné · ombres à plat sur le toit : jamais visibles d'en dessous · ?toits=0 */
const TOITG = { on: !/[?&]toits=0\\b/.test(location.search), n: 0 };
function toitGens(p) { if (!TOITG.on) return; const c = camera.position, bas = c.y < p.y - 0.5; if (!p.om) { p.om = []; p.g.traverse(o => { if (o.isMesh && o.userData.carShadow) p.om.push(o); }); } if (p.bas !== bas) { p.bas = bas; for (const o of p.om) o.visible = !bas; }
  const px = bas ? renderer.domElement.height * camera.projectionMatrix.elements[5] / 2 : 0; for (const h of p.ppl) { let v = true; if (bas) { const q = h.position, dx = c.x - p.x - q.x, dz = c.z - p.z - q.z, D = Math.hypot(dx, dz) || 1, ux = dx / D, uz = dz / D, sx = ux > 0 ? (p.w / 2 - q.x) / ux : ux < 0 ? (-p.w / 2 - q.x) / ux : 1e9, sz = uz > 0 ? (p.d / 2 - q.z) / uz : uz < 0 ? (-p.d / 2 - q.z) / uz : 1e9, s = Math.min(sx, sz);
      if (s > 0 && s < D - 1) { const m = q.y + 2.3 * (h.scale.y || 1) - s * (p.y - c.y) / (D - s); v = m * px / D > 1.5; } } if (h.visible !== v) h.visible = v; if (!v) TOITG.n++; } }
function updateRoofPools(dt) {""")
open(f, "w", encoding="utf-8").write(s); print("posé")
