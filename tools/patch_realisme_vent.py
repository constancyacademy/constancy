#!/usr/bin/env python3
# V310.324 · VENT (• Développeur · Réalisme, ligne D11, R99) · les flamboyants et les palmiers royaux bougent au vent comme les palmiers, et frémissent quand on les cogne (si RECO et RTRO sont posés).
# Usage : python3 tools/patch_realisme_vent.py index.html      (après patch_realisme_ecorce, rejouable : « déjà posé »)
# Aucun fichier, aucun dessin de plus. Témoin : ?vent=0.
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "const VENT = {" in s:
    print("déjà posé")
    sys.exit(0)

ANCRE = "// ---------- papiers qui s'envolent au passage des voitures\n"
assert s.count(ANCRE) == 1, "ancre introuvable ou en double"
for besoin in ("function buildVeg(V) {", "function updateVeg(V, dt) {", "function palmWind(m, H) {"):
    assert s.count(besoin) == 1, "attendu absent : " + besoin
CHOC = "if (RTRO.on && K === 0) RTRO.u.value.set("
assert s.count(CHOC) <= 1, "choc en double"
s = s.replace(CHOC, 'if (RTRO.on && (K === 0 || VENT.on)) RTRO.u.value.set(')

BLOC = r"""/* ---------- V310.324 · VENT (D11, R99 « Arbres et palmiers qui bougent au vent ») · les flamboyants de l'avenue et les palmiers royaux étaient figés : leur couronne respire avec le même vent que les palmiers, plus fort sous la pluie, et le flamboyant cogné frémit. Témoin : ?vent=0 */
const VENT = { on: !/[?&]vent=0/.test(location.search) };
// le tronc ne bouge pas · la couronne se balance lentement (12 cm au bout des branches), le feuillage tremble à peine · tout se calcule dans le shader, 0 dessin de plus
VENT.flam = (m, cle) => { m.onBeforeCompile = sh => { sh.uniforms.uSway = SWAY; const choc = typeof RTRO !== "undefined" && RTRO.on; if (choc) sh.uniforms.uHit = RTRO.u;
    sh.vertexShader = "uniform float uSway;\n" + (choc ? "uniform vec4 uHit;\n" : "") + sh.vertexShader.replace("#include <begin_vertex>", `#include <begin_vertex>
    float hk = smoothstep(0.3, 1.0, position.y), bk = smoothstep(0.08, 0.6, length(position.xz)) * smoothstep(0.3, 0.55, position.y); vec3 ip = vec3(0.0);
    #ifdef USE_INSTANCING
      ip = instanceMatrix[3].xyz;
    #endif
    float ph = ip.x * 0.07 + ip.z * 0.05, gust = 0.55 + 0.45 * sin(uSway * 0.35 + ph * 0.5), az = atan(position.z, position.x + 1e-4);
    transformed.x += (sin(uSway * 0.9 + ph) * 0.011 * hk + sin(uSway * 2.3 + ph * 2.0 + position.z * 9.0) * 0.0035 * bk) * gust * 1.3;
    transformed.z += (cos(uSway * 0.75 + ph * 1.3) * 0.009 * hk + sin(uSway * 2.7 + position.x * 8.0) * 0.003 * bk) * gust * 1.3;
    transformed.y += sin(uSway * 1.25 + ph + sin(az * 2.0) * 2.4) * 0.010 * bk * gust * 1.3;` + (choc ? `
    { float hT = uSway - uHit.z; if (hT > 0.0 && hT < 3.0 && distance(ip.xz, uHit.xy) < 0.7) { float hS = sin(hT * 21.0) * exp(-hT * 2.4) * uHit.w * (hk + bk); transformed.x += hS * 0.012; transformed.y += hS * 0.009; } }` : "")); }; m.customProgramCacheKey = () => "ventf" + cle; m.needsUpdate = true; };
VENT.pose = (V, m) => { if (!m || m.userData.vent) return; m.userData.vent = 1; if (V === VEG.flam) VENT.flam(m, 1); else { palmWind(m, 1); m.needsUpdate = true; } };
if (VENT.on) { const bv0 = buildVeg; buildVeg = function (V) { bv0(V); if (V.far) VENT.pose(V, V.far.material); }; const uv0 = updateVeg; updateVeg = function (V, dt) { if (V.near) VENT.pose(V, V.near.material); uv0(V, dt); }; }
/* VENT:fin */
"""
s = s.replace(ANCRE, BLOC + ANCRE)
open(p, "w", encoding="utf-8").write(s)
print("VENT posé : flamboyants et palmiers royaux au vent (témoin ?vent=0)")
