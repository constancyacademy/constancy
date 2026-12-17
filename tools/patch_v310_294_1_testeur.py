#!/usr/bin/env python3
# V310.294.1 · correctifs du Testeur (refus 293 du 17/12 20h45)
#  1) textes français restants : astuce « pince l'écran » et phares (appui long sur l'œil, touche L) via shT
#  2) reflets : ils s'ajoutent à la peinture (fusion « écran ») au lieu de la remplacer · or et blanc gardés
#  3) i/s : reflets sur la voiture du joueur seulement (matériaux clonés), plus sur le modèle partagé avec le trafic, Lambert exclu
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        raise SystemExit("compte %d au lieu de %d pour : %s" % (c, n, a[:90]))
    s = s.replace(a, b)

# 1) textes
rep(""" + (matchMedia("(pointer:coarse)").matches && !P.pinchTip ? " · Astuce : pince l'écran avec deux doigts pour zoomer" : "")""",
    """ + (matchMedia("(pointer:coarse)").matches && !P.pinchTip ? shT(" · Astuce : pince l'écran avec deux doigts pour zoomer", " · Tip: pinch the screen with two fingers to zoom") : "")""")
rep("""help("<b>Phares : " + (G.lights === "on" ? "allumés" : G.lights === "off" ? "éteints" : "automatiques (la nuit)") + ".</b> Reste appuyé sur l'œil pour changer.", 3);""",
    """help(shT("<b>Phares : " + (G.lights === "on" ? "allumés" : G.lights === "off" ? "éteints" : "automatiques (la nuit)") + ".</b> Reste appuyé sur l'œil pour changer.", "<b>Headlights: " + (G.lights === "on" ? "on" : G.lights === "off" ? "off" : "auto (at night)") + ".</b> Hold the eye to change."), 3);""")
rep("""help("<b>Phares : " + (G.lights === "on" ? "allumés" : G.lights === "off" ? "éteints" : "automatiques (la nuit)") + ".</b> Touche L pour changer.", 3);""",
    """help(shT("<b>Phares : " + (G.lights === "on" ? "allumés" : G.lights === "off" ? "éteints" : "automatiques (la nuit)") + ".</b> Touche L pour changer.", "<b>Headlights: " + (G.lights === "on" ? "on" : G.lights === "off" ? "off" : "auto (at night)") + ".</b> Press L to change."), 3);""")

# 2) fusion écran + Fresnel plus marqué (face : presque rien, bords : reflet)
rep("""m.combine = CENV.add ? THREE.AddOperation : THREE.MixOperation; m.userData.cenvK = m.isMeshPhongMaterial ? 1 : 0.35;""",
    """m.combine = THREE.AddOperation; m.userData.cenvK = 1;""")
rep("""sh.fragmentShader = sh.fragmentShader.replace("#include <envmap_fragment>", "float cenvF = 0.12 + 0.88 * pow(1.0 - clamp(abs(dot(normalize(normal), normalize(vViewPosition))), 0.0, 1.0), 3.0);\\n#define reflectivity (reflectivity * cenvF)\\n#include <envmap_fragment>\\n#undef reflectivity"); }""",
    """sh.fragmentShader = sh.fragmentShader.replace("#include <envmap_fragment>", "float cenvF = 0.05 + 0.95 * pow(1.0 - clamp(abs(dot(normalize(normal), normalize(vViewPosition))), 0.0, 1.0), 4.0);\\nvec3 cenvB = outgoingLight;\\n#define reflectivity (reflectivity * cenvF)\\n#include <envmap_fragment>\\n#undef reflectivity\\noutgoingLight = cenvB + (outgoingLight - cenvB) * (vec3(1.0) - clamp(cenvB, 0.0, 1.0));"); }""")
rep("""if (!m || m.userData.cenv || m.envMap || !(m.isMeshPhongMaterial || m.isMeshLambertMaterial)) return;""",
    """if (!m || m.userData.cenv || m.envMap || !m.isMeshPhongMaterial) return;""")
rep("""r: +((location.search.match(/[?&]envr=([\\d.]+)/) || [])[1] || 0.5)""", """r: +((location.search.match(/[?&]envr=([\\d.]+)/) || [])[1] || 0.6)""")

# 3) plus rien sur le modèle partagé : seulement la voiture du joueur, matériaux clonés une fois
rep("""if (!M.cenv && !M.skinned && /^(car_|bus|firetruck|ambulance|crewcar|taxi|police|truck|van)/.test(key)) { M.cenv = 1; cenvApply(M.proto); } /* V310.293 */ """, "")
rep("""function cenvScan() { if (!CENV.on || !scene) return; const t = performance.now(); if (t - (CENV.st || 0) < 1500) return; CENV.st = t; for (const o of scene.children) if (o.userData && o.userData.isCar && !o.userData.cenv) { o.userData.cenv = 1; cenvApply(o); } }""",
    """function cenvScan() { if (!CENV.on || !scene || typeof carMesh === "undefined") return; const t = performance.now(); if (t - (CENV.st || 0) < 1000) return; CENV.st = t; /* V310.294.1 : voiture du joueur seulement (i/s), ses matériaux clonés pour ne pas toucher le trafic */
  [carMesh, G.parked && G.parked.mesh].forEach(o => { if (!o || !o.userData || o.userData.cenv) return; o.userData.cenv = 1; CENV.mats = CENV.mats.slice(-150); const cl = m => { if (!m || !m.isMeshPhongMaterial || m.envMap || m.userData.cenv) return m; const c = m.clone(); if (m.hasOwnProperty("onBeforeCompile")) c.onBeforeCompile = m.onBeforeCompile; if (m.hasOwnProperty("customProgramCacheKey")) c.customProgramCacheKey = m.customProgramCacheKey; return c; }; o.traverse(q => { if (q.isMesh && q.material) q.material = Array.isArray(q.material) ? q.material.map(cl) : cl(q.material); }); cenvApply(o); }); }""")
open(P, "w", encoding="utf-8").write(s)
print("ok 294.1")
