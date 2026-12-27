#!/usr/bin/env python3
"""• Graphiste, 27.12.2026 · VIS2 : les couleurs justes des personnages d'histoire hors des scènes, de jour et de nuit (pour la version après la 325).
Cause : Leur image est lue en sRGB et le jeu sort sans correction, donc trop sombre et trop rouge, puis la lumière magenta de la nuit en rajoute. Même défaut que la peau du joueur (PEAU1).
Seulement les personnages assets/3d/client_*.glb (Iris, Josette, patron, touriste…) et ce qu'ils tiennent. La ville, la lumière, les voitures, les passants, le joueur, le Mentor et les 4 clients du début (client1 à client4) ne changent pas.
0 dessin, 0 texture, 0 lumière en plus. À poser après patch_graphiste_vis1.py (et persos, s'il est là). ?vis2=0 pour revenir.
Usage : python3 tools/patch_graphiste_vis2.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const VIS2 = " in s:
    print("VIS2 : déjà posé"); sys.exit(0)
assert "const VIS1 = " in s, "poser d'abord patch_graphiste_vis1.py"

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

BLOC = r'''/* ---------- VIS2 · les couleurs justes des personnages d'histoire, partout · ?vis2=0 ----------
   Hors scène : la couleur de leur image, et la lumière du lieu avec un peu plus de la moitié de sa teinte en moins. Dans une scène : la lumière de VIS1 prend le relais en fondu. */
const VIS2 = { on: VIS1.on && !/[?&]vis2=0\b/.test(location.search) };
function vis2Perso(sh) { const a = "vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse"; if (sh.fragmentShader.indexOf(a) < 0) return; sh.uniforms.uVis = VIS1.u;
  sh.fragmentShader = "uniform vec2 uVis;\n" + sh.fragmentShader.replace(a, `{ float viK = uVis.y * (1.0 - smoothstep(9.0, 14.0, length(vViewPosition)));
    vec3 viD = max(diffuseColor.rgb, vec3(0.004)), viL = (reflectedLight.directDiffuse + reflectedLight.indirectDiffuse) / viD, viC = pow(viD, vec3(mix(0.4545, 0.33, viK))); viC = mix(viC, vec3(dot(viC, vec3(0.3, 0.59, 0.11))), 0.2);
    vec3 viG = vec3(dot(viL, vec3(0.34, 0.46, 0.2))); float viN = clamp(dot(normal, vec3(-0.451, 0.551, 0.702)) * 0.62 + 0.38, 0.0, 1.0);
    vec3 viT = mix(viG, viL, 0.22) * 0.38 + vec3(1.0, 0.945, 0.88) * viN * viN * 0.92; reflectedLight.directDiffuse = viC * mix(mix(viL, viG, 0.55), viT, viK); reflectedLight.indirectDiffuse = vec3(0.0); }
  ` + a); }
'''
rep("function vis1Tick(dt) {", BLOC + "function vis1Tick(dt) {")
rep("function vis1Pose(sc) {", "function vis1Pose(sc, h) {")
rep("m.onBeforeCompile = vis1Perso; }); }", "m.onBeforeCompile = h && VIS2.on ? vis2Perso : vis1Perso; }); }")
rep("vis1Pose(sc); LCS.src[k] = {", "vis1Pose(sc, 1); LCS.src[k] = {")
rep("vis1Pose(sc); CMD.cs.push(", "vis1Pose(sc, /^client_/.test(k)); CMD.cs.push(")
if "function prsMat(" in s:
    rep("if (VIS1.on) m.onBeforeCompile = vis1Perso; return m; }", "if (VIS1.on) m.onBeforeCompile = VIS2.on ? vis2Perso : vis1Perso; return m; }")
open(f, "w", encoding="utf-8").write(s); print("VIS2 : posé")
