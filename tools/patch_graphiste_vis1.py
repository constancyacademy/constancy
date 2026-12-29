#!/usr/bin/env python3
"""• Graphiste, 27.12.2026 · VIS1 : les visages se lisent la nuit pendant une scène (fiche 17, critère k).
Pendant une scène du moteur SCN, et seulement là, les personnages proches de la caméra reçoivent une lumière douce de cinéma, venue d'en haut à gauche de l'image, sans la teinte magenta de la nuit.
La ville, le ciel, les voitures, les passants et l'étalonnage ne changent pas. De jour : rien. Hors scène : rien.
0 dessin, 0 lumière du jeu, 0 texture en plus. Tout est dans le programme du corps habillé (joueur, Mentor) et des personnages d'histoire (assets/3d/client_*.glb).
À poser après les quatre scripts des missions (il lui faut SCN). ?vis1=0 pour revenir.
Usage : python3 tools/patch_graphiste_vis1.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const VIS1 = " in s:
    print("VIS1 : déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

BLOC = r'''/* ---------- VIS1 · les visages lisibles la nuit, pendant une scène seulement · ?vis1=0 ----------
   uVis.x : 0 hors scène, 1 dans une scène · uVis.y : la même chose, seulement la nuit.
   La nuit, la lumière reçue garde ses ombres, perd sa teinte, et une lampe douce vient d'en haut à gauche de l'image.
   Les personnages d'histoire arrivent avec des couleurs trop sombres et trop rouges (image lue en sRGB, sortie sans correction) : elles sont remises justes pendant la scène, de jour aussi. */
const VIS1 = { on: !/[?&]vis1=0\b/.test(location.search), u: { value: new THREE.Vector2() }, k: 0 };
function vis1Sh(sh, perso) { const a = "vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse"; if (sh.fragmentShader.indexOf(a) < 0) return; sh.uniforms.uVis = VIS1.u;
  sh.fragmentShader = "uniform vec2 uVis; float viS = 0.0;\n" + sh.fragmentShader.replace("if (cl.x >= 0.0) {", "viS = cl.x < 0.0 ? 1.0 : 0.0; if (cl.x >= 0.0) {").replace(a, `if (uVis.x > 0.0) { float viP = 1.0 - smoothstep(9.0, 14.0, length(vViewPosition)), viK = uVis.y * viP;
    vec3 viD = max(diffuseColor.rgb, vec3(0.004)), viL = (reflectedLight.directDiffuse + reflectedLight.indirectDiffuse) / viD, viC = ${perso ? "mix(viD, pow(viD, vec3(mix(0.4545, 0.33, viK))), uVis.x * viP)" : "mix(viD, pow(viD, vec3(0.62)) * 1.28, viK * viS)"};
    ${perso ? "viC = mix(viC, vec3(dot(viC, vec3(0.3, 0.59, 0.11))), 0.2 * uVis.x * viP);" : ""} float viN = clamp(dot(normal, vec3(-0.451, 0.551, 0.702)) * 0.62 + 0.38, 0.0, 1.0); vec3 viT = mix(vec3(dot(viL, vec3(0.34, 0.46, 0.2))), viL, 0.22) * ${perso ? "0.38" : "0.42"} + vec3(1.0, 0.945, 0.88) * viN * viN * ${perso ? "0.92" : "0.72"};
    reflectedLight.directDiffuse = viC * mix(viL, viT, viK); reflectedLight.indirectDiffuse = vec3(0.0); }
  ` + a); }
function vis1Corps(sh) { hqCloth.call(this, sh); vis1Sh(sh, 0); }
function vis1Ventre(sh) { vis1Sh(sh, 0); }
function vis1Perso(sh) { vis1Sh(sh, 1); }
/* un personnage d'histoire : posé à son chargement, avant son premier dessin */
function vis1Pose(sc) { if (!VIS1.on) return; sc.traverse(o => { const m = o.isMesh && o.material; if (m && m.isMeshStandardMaterial && m.map && m.map.encoding === THREE.sRGBEncoding) m.onBeforeCompile = vis1Perso; }); }
function vis1Tick(dt) { const v = SCN.on ? 1 : 0; VIS1.k = v > VIS1.k ? Math.min(1, VIS1.k + dt / 0.7) : Math.max(0, VIS1.k - dt / 0.7); const e = VIS1.k * VIS1.k * (3 - 2 * VIS1.k); VIS1.u.value.set(e, e * clamp((nightK - 0.15) / 0.5, 0, 1)); }
'''

rep("function hqCloth(sh) {\n", BLOC + "function hqCloth(sh) {\n")
rep("const bm = new THREE.MeshStandardMaterial({ color: o.shirt != null ? o.shirt : 0x9a907c, roughness: 0.9 }), geo", "const bm = new THREE.MeshStandardMaterial({ color: o.shirt != null ? o.shirt : 0x9a907c, roughness: 0.9 }); if (VIS1.on) bm.onBeforeCompile = vis1Ventre; const geo")
rep("mat.onBeforeCompile = hqCloth;", "mat.onBeforeCompile = VIS1.on ? vis1Corps : hqCloth;")
rep('sc.traverse(o => { if (o.isMesh) { o.frustumCulled = false; o.castShadow = false; } }); LCS.src[k] = {', 'sc.traverse(o => { if (o.isMesh) { o.frustumCulled = false; o.castShadow = false; } }); vis1Pose(sc); LCS.src[k] = {')
# les deux autres chargeurs de clients : une même personne garde le même programme, d'où qu'elle vienne
rep("o.castShadow = false; } }); CLW.src.push(", "o.castShadow = false; } }); vis1Pose(sc); CLW.src.push(")
rep("o.castShadow = false; } }); CMD.cs.push(", "o.castShadow = false; } }); vis1Pose(sc); CMD.cs.push(")
rep("if (SCN.on) { scnCam(dt); ", "if (VIS1.on && (SCN.on || VIS1.k)) vis1Tick(dt); if (SCN.on) { scnCam(dt); ")
open(f, "w", encoding="utf-8").write(s)
print("VIS1 : posé")
