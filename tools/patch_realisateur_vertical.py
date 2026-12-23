#!/usr/bin/env python3
# V310.323 · VRT (partie entière jouée en 390 × 844 par le • Réalisateur le 23.12) · python3 tools/patch_realisateur_vertical.py index.html
# Heure sur la mission, consigne sur la carte Objectif, bouton « Retour en ville » sur le rond de conduite, bulle « Cadeau » écrasée,
# nuage de sable jaune derrière la moto sur la neige, arbre entre la caméra et le joueur à l'arrêt, « Retour » du guide qui quittait le bilan.
# Témoin : ?vert=0
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "const VRT = {" in s: print("vertical : déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

BLOC = r"""/* V310.323 · VRT : confort en vertical (heure, consigne, bouton « Retour en ville », bulles), gerbe de neige à la place du sable, arbre devant la caméra à l'arrêt · aucun dessin en plus · témoin ?vert=0 */
const VRT = { on: !/[?&]vert=0\b/.test(location.search), L: [], t: 0, x: 1e9, z: 1e9 };
if (VRT.on) { const st = document.createElement("style"); st.id = "vrtCss"; const LIBRE = "body.msgl:not(:has(#lane>.on,#lane .note-bar.on)):has(#mainGoal:not(.hidden))";
  st.textContent = `
body #shopToast{width:max-content;box-sizing:border-box}
@media (orientation:portrait){
body #clock{letter-spacing:.02em;color:#fff;text-shadow:0 1px 2px #000,0 0 6px rgba(0,0,0,.9)}body #delta{font-size:15px}
body #energy span{position:relative;left:50%;transform:translateX(-50%);width:max-content}
body #ufoBtn{width:104px;box-sizing:border-box;padding-left:8px;padding-right:8px;white-space:normal;font-size:10.5px;line-height:1.25;letter-spacing:.06em;margin-left:auto}
body #mission{text-shadow:0 1px 2px #000,0 0 7px rgba(0,0,0,.85)}body #joyHint span{color:#fff;width:auto;letter-spacing:.05em;padding:2px 5px;border-radius:7px;background:rgba(12,10,18,.5);text-shadow:0 1px 2px #000}
body.msgl #lane>#sub:not(:empty){background:rgba(12,10,18,.62);border-radius:11px;padding:5px 11px}
${LIBRE} #lane>#sub{align-self:flex-start;text-align:left!important;max-width:min(188px,calc(100vw - 202px))!important}
body.msgl #shopToast{bottom:auto;top:var(--mlt,calc(112px + env(safe-area-inset-top,0px)))}body.msgl:has(#shopToast) #lane{margin-top:62px}body.msgl:has(#shopToast) #mainGoal,body.msgl:has(#lane>#r3Ban) #mainGoal{opacity:0!important;pointer-events:none}
}`; document.head.appendChild(st);
  /* à l'arrêt ou à pied, un tronc entre la caméra et le joueur : la caméra passe devant le tronc (en roulant, il ne cache qu'un instant) */
  const clip0 = camClip; camClip = function (o, tx, tz, cy, gy) { const f = clip0(o, tx, tz, cy, gy); if (G.inside || (!G.onFoot && Math.abs(G.car.v) > 4)) return f;
    const now = performance.now(); if (now - VRT.t > 500 || Math.abs(o.x - VRT.x) > 6 || Math.abs(o.z - VRT.z) > 6) { VRT.t = now; VRT.x = o.x; VRT.z = o.z; VRT.L.length = 0; for (const A of [PALM_SPOTS, VEG.flam.spots, VEG.royal.spots]) for (const q of A) if (Math.abs(q[0] - o.x) < 24 && Math.abs(q[1] - o.z) < 24) VRT.L.push(q); }
    const dx = tx - o.x, dz = tz - o.z, l2 = dx * dx + dz * dz; if (l2 < 1) return f; let r = f; const l = Math.sqrt(l2);
    for (const q of VRT.L) { const t = ((q[0] - o.x) * dx + (q[1] - o.z) * dz) / l2; if (t < 0.2 || t > 1.12) continue; if (Math.abs((q[0] - o.x) * dz - (q[1] - o.z) * dx) / l < 0.75) r = Math.min(r, Math.max(0.3, t - 1.1 / l)); }
    return r; };
}
/* sur la neige, les roues lèvent une petite gerbe blanche qui retombe, plus un nuage de sable qui cachait le pilote */
function vrtNeige(x, y, z, h, sp) { const s = (Math.random() - 0.5) * 0.5, k = Math.min(1, sp / 30); FX.mat.uniforms.col.value.setHex(nightK > 0.5 ? 0xc4b6f2 : 0xf4f7ff); emitDust(x + Math.cos(h) * s, y + 0.1, z - Math.sin(h) * s, -Math.sin(h) * sp * 0.1, -Math.cos(h) * sp * 0.1, 0.22 + 0.3 * k);
  const i = FX.i; FX.life[i] = Math.min(0.55, 5 / Math.max(1, sp)); /* finie avant d'arriver à la caméra */ FX.v[i * 3 + 1] = 1.1 + Math.random() * (0.8 + 1.4 * k); if (FX.g) FX.g[i] = 6; }
"""
rep("/* V310.322 · FWSON : même son des feux d'artifice", BLOC + "/* V310.322 · FWSON : même son des feux d'artifice")

a = s.index("FX.mat.uniforms.col.value.setHex(sand ? 0xd8c39a : dirt ?")
rep("FX.mat.uniforms.col.value.setHex(sand ? 0xd8c39a : dirt ?", "if (VRT.on && SNOW.k > 0.5) vrtNeige(bx, gy, bz, c.h, sp); else { FX.mat.uniforms.col.value.setHex(sand ? 0xd8c39a : dirt ?")
f = "-Math.sin(c.h) * sp * 0.08, -Math.cos(c.h) * sp * 0.08, 1.8); }"
rep(f, f + " }")
assert 0 < s.index(f) - a < 900

# « Retour » du guide d'installation ouvert depuis le bilan : on revient au bilan (avant : écran titre, journée perdue sans e-mail)
rep("function installDesktopGuide() {", "function installDesktopGuide(back) {")
rep('on("back", titleScreen); on("copyL"', 'on("back", typeof back === "function" ? back : titleScreen); on("copyL"')
rep("envInfo().mobile ? installGuide() : installDesktopGuide(); });\n}\nfunction gate()",
    "let ret; if (VRT.on) { const F = document.createDocumentFragment(), cl = screen.className, oc = screen.onclick; while (screen.firstChild) F.appendChild(screen.firstChild); ret = () => { screen.innerHTML = \"\"; screen.appendChild(F); screen.className = cl; screen.onclick = oc; }; } envInfo().mobile ? installGuide(ret) : installDesktopGuide(ret); });\n}\nfunction gate()")
open(p, "w", encoding="utf-8").write(s); print("vertical : posé")
