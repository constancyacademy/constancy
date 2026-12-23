#!/usr/bin/env python3
# V310.323 · SUI (suite de la partie en vertical du • Réalisateur, 23.12) · python3 tools/patch_realisateur_suite.py index.html
# 1. Une destination choisie sur la carte pendant une mission est suivie par le GPS, puis le GPS revient à la mission à l'arrivée.
# 2. Motos à louer du Stunt Park garées de chaque côté de la piste, plus dans l'axe des tremplins.
# 3. Un cheval, une vache ou une chèvre dans la caméra n'est pas dessiné tant qu'il la touche (même règle que les voitures et les passants).
# Témoin : ?suite=0
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "const SUI = {" in s: print("suite : déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

BLOC = r"""/* V310.323 · SUI : destination choisie en pleine mission suivie par le GPS, motos hors de l'axe des tremplins, animaux jamais dans la caméra · aucun dessin en plus · témoin ?suite=0 */
const SUI = { on: !/[?&]suite=0\b/.test(location.search), d: null, p: null, m: null };
if (SUI.on) {
  const cible0 = gpsTarget; gpsTarget = function () { const m = G.mission || J1S.cur || null, d = G.gpsUser ? G.gpsDest : null;
    if (d !== SUI.d || (d === "pin" && G.pin !== SUI.p)) { SUI.d = d; SUI.p = G.pin; SUI.m = d ? m : null; } /* choisie pendant cette mission, pas avant */
    if (d && m && SUI.m === m) { const q = gpsDestPoint(d); if (q) return q; } return cible0(); };
  const ecran0 = camShield; camShield = function () { ecran0(); try { if (!camera || G.inside || !COUNTRY.cows) return; const cp = camera.position; for (const c of COUNTRY.cows) { const m = c.g; if (!m || !m.visible || Math.abs(cp.x - m.position.x) > 4 || Math.abs(cp.z - m.position.z) > 4) continue;
    m.updateMatrixWorld(); const v = m.worldToLocal(CSH.v.copy(cp)), b = camBox(m), e = 0.7; if (v.x > b.min.x - e && v.x < b.max.x + e && v.y > b.min.y - e && v.y < b.max.y + e && v.z > b.min.z - e && v.z < b.max.z + e) { m.visible = false; CSH.hid.push(m); } } } catch (e) {} };
}
"""
rep("/* V310.322 · FWSON : même son des feux d'artifice", BLOC + "/* V310.322 · FWSON : même son des feux d'artifice")
rep("[-6, -3, 0, 3].forEach((b, k) => { const [x, z] = at(-70, b), mesh = makeCross();", "(SUI.on ? [-9, -6, 6, 9] : [-6, -3, 0, 3]).forEach((b, k) => { const [x, z] = at(-70, b), mesh = makeCross();")
open(p, "w", encoding="utf-8").write(s); print("suite : posé")
