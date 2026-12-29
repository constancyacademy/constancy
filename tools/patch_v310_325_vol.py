#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · Immeubles cachés : jamais en avion (Thomas, 27.12 à 19h20 : « Oui, à condition qu'on ne soit pas en avion »).
Au sol, ce qui est entièrement caché par un immeuble n'est pas dessiné, calculé à chaque image depuis la vraie place de la caméra. En avion (dès qu'on est dedans, piste comprise), en parachute, dans la soucoupe, sur la carte, pendant une visite, un point de vue ou une vidéo de survol, et dès que la caméra est à plus de 30 m du sol : Tout est dessiné.
Témoin : ?vol=0 (règle d'avant : seulement au-dessus de 70 m)
Usage : python3 tools/patch_v310_325_vol.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "function enVol(" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("function occPass(r, cam) {", """/* V310.325 (Thomas, 27.12.2026 19h20 : « à condition qu'on ne soit pas en avion ») · vu d'en haut, tout est dessiné, rien n'est retiré derrière un immeuble · ?vol=0 */
const VOLT = { on: !/[?&]vol=0\\b/.test(location.search) };
function enVol(cam) { if (!VOLT.on) return false; if (G.para || G.ufoRide || G.map3d || CINE.on || VISIT.on || (self.__VP && self.__VP.on) || (G.ride && !G.onFoot && isPlane(G.ride.kind))) return true; const e = cam.matrixWorld.elements; return e[13] > 30 && e[13] - Math.max(0, GH(e[12], e[14])) > 30; }
function vuqVide() { const P = VUQ.pend; for (let k = 0; k < P.length; k += 2) { VUQ.free.push(P[k]); P[k + 1].qp = 0; } P.length = 0; vuqClear(); }
function occPass(r, cam) {""")
rep("|| G.mode !== \"play\" || G.inside || DREAM.on || MIR.on) return; const now = performance.now(); if (now < OCC.zz) return;", "|| G.mode !== \"play\" || G.inside || DREAM.on || MIR.on || enVol(cam)) return; const now = performance.now(); if (now < OCC.zz) return;")
rep("function vuqHide(r, cam) { if (!VUQ.on) return;", "function vuqHide(r, cam) { if (!VUQ.on) return; if (enVol(cam)) { if (VUQ.H.length || VUQ.pend.length) vuqVide(); VUQ.t = performance.now(); return; }")
rep("G.inside || DREAM.on || MIR.on) return; if (!OCC.L) { if (!OCC.bz) occList(); return; }", "G.inside || DREAM.on || MIR.on || enVol(cam)) return; if (!OCC.L) { if (!OCC.bz) occList(); return; }")
open(f, "w", encoding="utf-8").write(s); print("posé")
