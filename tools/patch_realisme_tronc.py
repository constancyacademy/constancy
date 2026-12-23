#!/usr/bin/env python3
# V310.323 · RTRO (• Développeur · Réalisme) · le palmier touché par la voiture frémit : le haut du tronc et les palmes vibrent 1 à 2 s, puis s'arrêtent.
# Se pose APRÈS tools/patch_realisme_ecorce.py (il lit le choc détecté par RECO).
# Usage : python3 tools/patch_realisme_tronc.py index.html      (rejouable : « déjà posé »)
# Témoin : ?tronc=0 (le palmier ne bouge plus au choc). ?ecorce=0 coupe aussi ce lot.
# 0 dessin de plus : quelques opérations dans le calcul de sommets du vent des palmiers (palmWind est seulement enveloppée).
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "const RTRO = {" in s:
    print("déjà posé")
    sys.exit(0)
assert "const RECO = {" in s, "poser d'abord tools/patch_realisme_ecorce.py"

A1 = "const RECO = { on: !/[?&]ecorce=0/.test(location.search), t: -9999, n: 0, y: 0, s: null };"
assert s.count(A1) == 1, "ancre RECO introuvable"
A2 = "u.setHex(c0); shakeAdd(0.2 + 0.45 * k); }"
assert s.count(A2) == 1, "fin de recoHit introuvable"
assert s.count("function palmWind(m, H) {") == 1, "palmWind introuvable"
A3 = "transformed.y -= abs(sin(uSway * 2.2 + ph + position.x * 2.0)) * 0.012 * hk;"
assert s.count(A3) == 1, "ligne du vent des palmiers introuvable"
assert s.count("const SWAY = { value: 0 };") == 1, "horloge du vent introuvable"

BLOC = r'''const RTRO = { on: !/[?&]tronc=0/.test(location.search), u: { value: new THREE.Vector4(0, 0, -99, 0) } }; /* V310.323 · RTRO : le palmier que la voiture vient de cogner frémit (haut du tronc et palmes, 3 battements par seconde qui s'éteignent en 1,5 s) · calculé dans le vent des palmiers, 0 dessin de plus · témoin ?tronc=0 */
if (RTRO.on) { const pw0 = palmWind; palmWind = function (m, H) { const r = pw0(m, H), ob = m.onBeforeCompile; m.onBeforeCompile = sh => { ob(sh); const a = "transformed.y -= abs(sin(uSway * 2.2"; if (sh.vertexShader.indexOf(a) < 0) return; sh.uniforms.uHit = RTRO.u; sh.vertexShader = "uniform vec4 uHit;\n" + sh.vertexShader.replace(a, "{ float hT = uSway - uHit.z; if (hT > 0.0 && hT < 3.0 && distance(ip.xz, uHit.xy) < 0.7) { float hS = sin(hT * 19.0) * exp(-hT * 2.2) * uHit.w * hk; transformed.x += hS * 0.035; transformed.z += hS * 0.022; } }\n    " + a); }; m.customProgramCacheKey = () => "palmwh" + H; return r; }; }
'''
s = s.replace(A1, BLOC + A1)
s = s.replace(A2, "u.setHex(c0); shakeAdd(0.2 + 0.45 * k); if (RTRO.on && K === 0) RTRO.u.value.set(T[0], T[1], SWAY.value, 0.6 + 0.6 * k); }")
open(p, "w", encoding="utf-8").write(s)
print("RTRO posé : le palmier touché frémit (témoin ?tronc=0)")
