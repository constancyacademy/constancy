#!/usr/bin/env python3
# V310.297 · mini-carte qui bascule en 3D en roulant (jeux de référence)
#  · à l'arrêt et à pied : à plat comme avant · en roulant : la mini-carte s'incline vers l'arrière (jusqu'à 42°) et s'élargit (jusqu'à +45 % de rayon) avec la vitesse
#  · le nord reste en haut (orientation inchangée), seulement la bascule et le recul · ?nomm3d=1 pour l'ôter
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        raise SystemExit("compte %d au lieu de %d pour : %s" % (c, n, a[:90]))
    s = s.replace(a, b)

rep("""function drawMinimap() {
  if (G.inside === "home") return drawHomePlan();
  const W = mm.width, R = 130,""",
"""const MMK = { k: 0, a: -1, off: /[?&]nomm3d=1/.test(location.search) }; window.__MMK = MMK; /* V310.297 : mini-carte qui bascule en 3D en roulant */
function mmTilt() { const c = G.car, drive = !MMK.off && !G.onFoot && !G.inside && G.ride && !(typeof isPlane === "function" && isPlane(G.ride.kind)), want = drive ? clamp((Math.abs(c.v) - 5) / 20, 0, 1) : 0;
  MMK.k += (want - MMK.k) * (want > MMK.k ? 0.035 : 0.06); if (MMK.k < 0.002) MMK.k = 0; const a = Math.round(MMK.k * 42 * 2) / 2; if (a !== MMK.a) { MMK.a = a; try { mm.style.transformOrigin = "50% 100%"; mm.style.transform = a ? `perspective(380px) rotateX(${a}deg)` : ""; } catch (e) {} } }
function drawMinimap() {
  try { mmTilt(); } catch (e) {}
  if (G.inside === "home") return drawHomePlan();
  const W = mm.width, R = 130 * (1 + 0.45 * MMK.k),""")
open(P, "w", encoding="utf-8").write(s)
print("ok 297")
