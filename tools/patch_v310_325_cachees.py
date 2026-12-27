#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · Ce qui chauffe sans se voir, ordinateur et téléphone (retour de Thomas, 27.12 à 17h53).
Demande : Ne pas baisser la qualité, trouver ce qui fait chauffer pour rien, surtout ce qu'on ne voit pas à l'écran.
1. Lumières éteintes (?lum=0) : le jeu garde 5 lumières rondes en permanence (salle, appartement, aura, réserve). En ville, 4 sont éteintes, mais la carte graphique les calculait pour chaque sommet et chaque point brillant. Une lumière éteinte, ou trop loin, est passée. Même image.
2. Carte d'ombre vide (?ombn=0) : la nuit, et quand le jeu coupe les ombres sur un ordinateur modeste, la carte d'ombre est vide, mais chaque point du sol la lisait encore 16 fois. Elle n'est plus lue. Même image.
Usage : python3 tools/patch_v310_325_cachees.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "function lumChunks(" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("const CAL1", r"""/* V310.325 · une lumière ronde éteinte (couleur × force = 0) ou hors de portée ne coûte plus rien · même image · ?lum=0 */
function lumChunks() { const C = THREE.ShaderChunk, a = "getPointDirectLightIrradiance( pointLights[ i ], geometry, directLight );", b = "vLightBack += saturate( -dotNL ) * directLightColor_Diffuse;\n\t\t#endif\n\t}\n\t#pragma unroll_loop_end\n#endif\n#if NUM_SPOT_LIGHTS", c = "getPointDirectLightIrradiance( pointLight, geometry, directLight );", d = "RE_Direct( directLight, geometry, material, reflectedLight );\n\t}\n\t#pragma unroll_loop_end\n#endif\n#if ( NUM_SPOT_LIGHTS";
  const V = C.lights_lambert_vertex, F = C.lights_fragment_begin; if (!V || !F || V.split(a).length !== 2 || V.split(b).length !== 2 || F.split(c).length !== 2 || F.split(d).length !== 2) return false;
  C.lights_lambert_vertex = V.replace(a, "if ( pointLights[ i ].color != vec3( 0.0 ) ) {\n\t\t" + a).replace(b, b.replace("#endif\n\t}", "#endif\n\t\t}\n\t}"));
  C.lights_fragment_begin = F.replace("pointLight = pointLights[ i ];", "pointLight = pointLights[ i ];\n\t\tif ( pointLight.color != vec3( 0.0 ) ) {").replace(d, "if ( directLight.visible ) " + d.replace("reflectedLight );\n\t}", "reflectedLight );\n\t\t}\n\t}")); return true; }
if (!/[?&]lum=0\b/.test(location.search)) try { window.__lum = lumChunks(); } catch (e) { console.warn("lum", e); }
const CAL1""")

# 2. carte d'ombre vide : le rayon (inutilisé par le réglage PCFSoft) sert d'interrupteur, sans rien recompiler
rep("function sunShadowInit() {", r"""const OMBN = { on: !/[?&]ombn=0\b/.test(location.search), ok: false };
/* V310.325 · la nuit et après une coupure, la carte d'ombre est vide : 16 lectures par point du sol pour rien · rayon -1 = carte pas lue · même image · ?ombn=0 */
function ombnInit() { const C = THREE.ShaderChunk, k = "shadowmap_pars_fragment", S = C[k], i = S ? S.indexOf("float getShadow(") : -1, a = "if ( frustumTest ) {", j = i < 0 ? -1 : S.indexOf(a, i); if (!OMBN.on || OMBN.ok || j < 0) return; C[k] = S.slice(0, j) + "if ( frustumTest && shadowRadius >= 0.0 ) {" + S.slice(j + a.length); OMBN.ok = true; }
function ombnSet() { if (OMBN.ok && sun && sun.shadow) sun.shadow.radius = SUNSH.act && !SUNSH.cut ? 1 : -1; }
function sunShadowInit() {""")
rep("function sunShadowCut() { SUNSH.cut = true;", "function sunShadowCut() { SUNSH.cut = true; ombnSet();")
rep("SUNSH.act = want; for (const m of SUNSH.cast) m.castShadow = want;", "SUNSH.act = want; ombnSet(); for (const m of SUNSH.cast) m.castShadow = want;")
rep("/[?&]noshadow=1/.test(location.search); if (!SUNSH.on) return;", "/[?&]noshadow=1/.test(location.search); if (!SUNSH.on) return; ombnInit();")
open(f, "w", encoding="utf-8").write(s); print("posé")
