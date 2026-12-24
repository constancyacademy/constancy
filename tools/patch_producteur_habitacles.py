#!/usr/bin/env python3
"""• Producteur, 23.12.2026 · LI1 et LN3 : un habitacle détaillé par voiture, tête qui tourne dans une voiture fixe, vrai capot de la carrosserie.
Usage : python3 tools/patch_producteur_habitacles.py index.html (après patch_producteur_interieurs.py et patch_producteur_sans_bras.py) · rejouable · ?habitacles=0 coupe.
Sources : tools/habitacles/*.js, posées telles quelles dans la page. Images : assets/tex_leather.jpg, tex_fabric.jpg, tex_walnut.jpg, tex_carbon.jpg (• Graphiste)."""
import os, re, sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "habitacles")
js = "".join(open(os.path.join(d, n), encoding="utf-8").read().rstrip() + "\n" for n in ("habitacles.js", "cars1.js", "cars2.js", "mains.js", "runtime.js") if os.path.exists(os.path.join(d, n)))
A, Z = "/* <habitacles> */\n", "/* </habitacles> */\n"
if A in s:
    s = s[:s.index(A)] + A + js + s[s.index(Z):]
    open(f, "w", encoding="utf-8").write(s); print("sources remises à jour"); sys.exit(0)
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)
k = "/* ===== • Producteur, 23.12.2026 (Thomas 15h58"
r(k, A + js + Z + k)
r("try { VIN.hit = true; vinTick(!!fpv, fpvPlane, nacreFP); }", "try { habShow(!!fpv && !fpvPlane && !nacreFP && !!cockpit); } catch (e) { HAB.on = false; HAB.id = \"\"; if (HAB.cur) HAB.cur.visible = false; if (cockpit && fpv && !fpvPlane && !nacreFP) cockpit.visible = true; console.warn(\"habitacles\", e); }\n  try { VIN.hit = true; vinTick(!!fpv && !HAB.id, fpvPlane, nacreFP); }")
# L'Hyper Gold quitte la planche de la Constancy City (gelée, gardée par la City) : elle a son propre habitacle. ?habitacles=0 rend l'ancien.
r('(P.car === "hyper" || (VIN.on', '((P.car === "hyper" && !HAB.on) || (VIN.on')
r("function camCloseD(cp) { if ((cockpit && cockpit.visible) ||", "function camCloseD(cp) { if (HAB.id || (cockpit && cockpit.visible) ||")
if "ACB.g.visible = CLIM_FIXE ? " in s:  # après patch_producteur_clim.py : le bouton reste, posé sur la planche de l'habitacle
    r("ACB.base.position.copy(ACB.P); /* même place", "habAcb(ACB.g, cx0, cy0, cz0); ACB.base.position.copy(ACB.P); /* même place")
else:
    r("ACB.g.visible = !VIN.on || (", "ACB.g.visible = HAB.id ? false : !VIN.on || (")
r("cockpit.userData.mirG.color.setHex(nightK > 0.5 ? 0x1a2230 : 0x52687c); } }\n", "cockpit.userData.mirG.color.setHex(nightK > 0.5 ? 0x1a2230 : 0x52687c); } }\n    if (HAB.id) { try { habCam(dt); } catch (e) { HAB.on = false; console.warn(\"habitacles\", e); } }\n")
# • Graphiste, 24.12.2026 : le colis posé sur le siège passager se voit aussi de l'intérieur (il disparaissait avec la carrosserie)
r("if (!cm || G.onFoot || !cm.visible) { me.visible = false; return; }", "HAB_PKU.value = HAB.id ? 1 : 0; if (!cm || G.onFoot || (!cm.visible && !HAB.id)) { me.visible = false; return; }")
r("mt.userData.noSnow = true;\n      const o = new THREE.Mesh(geo, mt); o.name = \"colis_\"", "mt.userData.noSnow = true; mt.onBeforeCompile = sh => { sh.uniforms.uHabZ = HAB_PKU; sh.vertexShader = \"uniform float uHabZ;\\n\" + sh.vertexShader.replace(\"#include <project_vertex>\", \"#include <project_vertex>\\n if (uHabZ > 0.5) gl_Position.z = -0.1 * gl_Position.w - 0.045;\");  sh.fragmentShader = \"uniform float uHabZ;\\n\" + sh.fragmentShader.replace(\"#include <dithering_fragment>\", \"#include <dithering_fragment>\\n gl_FragColor.rgb *= 1.0 - 0.38 * uHabZ;\"); }; /* même profondeur et même ombre que l'habitacle */\n      const o = new THREE.Mesh(geo, mt); o.name = \"colis_\"")
r("y = hb - 0.18 * S.h * k; } }", "y = hb - 0.18 * S.h * k; if (HAB.id) { y = Math.max(0.5, y - 0.36); z -= 0.14; } /* vu du volant, il est posé sur l'assise : la route reste dégagée */ } }")
r("K.mode = \"l0b\"; me.onBeforeRender = function () {};", "K.mode = \"l0b\"; HAB_PKU.value = 0; me.onBeforeRender = function () {};")
r("function brcTick(age, B) { if (!BRC.on) return;", "function brcTick(age, B) { MNS.age = age; if (!BRC.on) return;")
open(f, "w", encoding="utf-8").write(s)
print("posé :", len(js), "caractères")
