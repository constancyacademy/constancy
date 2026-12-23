#!/usr/bin/env python3
# V310.324 · NEI (• Développeur · Réalisme, ligne I5) · la neige n'éblouit plus de jour (« le blanc ça me défonce les yeux »), la ville reste enneigée, la nuit ne change pas.
# Usage : python3 tools/patch_realisme_neige_jour.py index.html      (seul ou avec les autres lots, rejouable : « déjà posé »)
# Une seule couleur change, aucun shader, aucun dessin de plus. Témoin (image d'avant) : ?eblouit=1.
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "const NEI = {" in s:
    print("déjà posé")
    sys.exit(0)

ANCRE = "/* GFX:debut */\n"
if s.count(ANCRE) != 1:
    ANCRE = "// ---------- papiers qui s'envolent au passage des voitures\n"
assert s.count(ANCRE) == 1, "ancre introuvable ou en double"
for besoin in ("function snowTick(dt) {", "SNOW.c.value.setRGB(0.92 - 0.3 * nk, 0.94 - 0.27 * nk, 0.97 - 0.17 * nk);"):
    assert s.count(besoin) == 1, "attendu absent : " + besoin

BLOC = r"""/* ---------- V310.324 · NEI (I5) · de jour, la neige n'éblouit plus : sous le blanc pur, on revoit ses bosses et ses ombres. La nuit ne change pas. Témoin : ?eblouit=1 */
const NEI = { on: !/[?&]eblouit=1/.test(location.search), c: [0.52, 0.565, 0.65], t: { value: new THREE.Color(1, 1, 1) }, terre: 0.9, m: [], n: 0 };
if (NEI.on) { const st = snowTick; snowTick = function (dt) { st(dt); if (!(SNOW.k > 0)) return; const nk = typeof nightK === "number" ? nightK : 0, w = 1 - clamp(nk / 0.55, 0, 1), k = w * w * (3 - 2 * w), v = SNOW.c.value;
    /* le matin, le soleil est plus bas : on assombrit moins */
    if (k > 0) { const l = clamp(1.84 / Math.max(0.5, sun.intensity + hemi.intensity), 1, 1.2); v.setRGB(v.r + (NEI.c[0] * l - v.r) * k, v.g + (NEI.c[1] * l - v.g) * k, v.b + (NEI.c[2] * l - v.b) * k); }
    /* le sol de la campagne, à plat sous le soleil et sans le grain de la route, reste plus clair : il a sa propre teinte de jour, la même que les autres la nuit */
    if (NEI.n-- <= 0) { NEI.n = 90; NEI.m.length = 0; scene.children.forEach(function va(o) { const m = o.material; if (m && !Array.isArray(m) && m.userData && m.userData.farK !== undefined && !NEI.m.includes(m)) NEI.m.push(m); if (o.isGroup) o.children.forEach(va); }); }
    const g = typeof GFX !== "undefined" && GFX.SC ? GFX.SC.value : v; NEI.t.value.copy(k > 0 ? v : g).multiplyScalar(1 - (1 - NEI.terre) * k);
    for (const m of NEI.m) { const u = (renderer.properties.get(m) || {}).uniforms; if (u && u.uSnowC && u.uSnowC !== NEI.t) u.uSnowC = NEI.t; } }; }
"""
s = s.replace(ANCRE, BLOC + ANCRE)
open(p, "w", encoding="utf-8").write(s)
print("NEI posé : la neige n'éblouit plus de jour (témoin ?eblouit=1)")
