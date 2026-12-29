#!/usr/bin/env python3
"""• Graphiste, 27.12.2026 · EAU1 : plus d'eau blanche derrière le jet-ski et le bateau (Thomas, 27.12 à 17h53 : « quand on accélère derrière, l'eau, elle est blanche »).
Causes, vues au cloud : 1. Les gouttes du jet-ski et du bateau grossissent jusqu'à 3 ou 4 m, vivent plus d'une seconde et arrivent sur la caméra, qui suit à pleine vitesse : l'écran entier devient blanc. 2. Le sillage est une bande blanche unie, sans lumière, donc éclatante la nuit.
· Gouttes petites et courtes, qui restent derrière l'engin et finissent avant la caméra. La queue de coq du jet-ski (V306.6) reste.
· Sillage en écume (mouchetée, qui s'ouvre vers l'arrière), bleu de nuit quand il fait nuit.
0 dessin et 0 triangle en plus. ?eau1=0 pour revenir. Usage : python3 tools/patch_graphiste_eau1.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(f, encoding="utf-8").read()
if "const EAU1 = " in s: print("déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
rep("const FX = { n: 260, i: 0 };", '''const FX = { n: 260, i: 0 };
/* EAU1 (• Graphiste) : gouttes et sillage, voir tools/patch_graphiste_eau1.py · les gouttes se reconnaissent à leur pesanteur 9.01 */
const EAU1 = { on: !/[?&]eau1=0\\b/.test(location.search), nk: -1 };
function eau1Goutte(c, sp, dos, cote, haut) { const f = Math.random(), k = sp * (0.2 + 0.5 * f), sx = Math.cos(c.h) * cote, sz = -Math.sin(c.h) * cote, n = nightK; FX.mat.uniforms.col.value.setRGB(0.93 - 0.5 * n, 0.97 - 0.5 * n, 1 - 0.36 * n);
  emitDust(c.x - Math.sin(c.h) * dos + sx * 0.12, 0.1 + Math.random() * 0.2, c.z - Math.cos(c.h) * dos + sz * 0.12, Math.sin(c.h) * k + sx, Math.cos(c.h) * k + sz, 0.05 + Math.random() * 0.12); const i = FX.i; FX.v[i * 3 + 1] = haut * (0.55 + 0.6 * Math.random()); FX.g[i] = 9.01; FX.life[i] = 0.3 + Math.random() * 0.3; }
function eau1Tick(dt) { for (let i = 0; i < FX.n; i++) if (FX.g[i] === 9.01 && FX.life[i] > 0) { FX.sz[i] -= dt * 1.75; FX.a[i] = Math.min(0.55, FX.life[i] * 1.5); }
  if (WAKE_MAT && Math.abs(EAU1.nk - nightK) > 0.01) { const n = EAU1.nk = nightK; WAKE_MAT.color.setRGB(1 - 0.62 * n, 1 - 0.55 * n, 1 - 0.3 * n); WAKE_MAT.opacity = 0.7 - 0.12 * n; } }
function ecumeTex() { const c = document.createElement("canvas"); c.width = 64; c.height = 256; const g = c.getContext("2d"); let r = 7; const R = () => (r = (r * 16807) % 2147483647) / 2147483647;
  for (let k = 0; k < 1500; k++) { const v = R(), y = 256 * (1 - v * v), t = y / 256, w = 0.5 + 0.5 * (1 - t), x = 32 + (R() + R() + R() - 1.5) * 19 * w, q = (0.7 + R() * 2.6) * (0.65 + 0.7 * (1 - t)); g.globalAlpha = (0.1 + 0.6 * R()) * Math.min(1, t * 1.7); g.fillStyle = "#fff"; g.beginPath(); g.ellipse(x, y, q, q * (1 + 1.6 * R()), 0, 0, 6.3); g.fill(); }
  g.globalAlpha = 1; g.globalCompositeOperation = "destination-in"; const h = g.createLinearGradient(0, 0, 64, 0); h.addColorStop(0, "rgba(0,0,0,0)"); h.addColorStop(0.3, "rgba(0,0,0,1)"); h.addColorStop(0.7, "rgba(0,0,0,1)"); h.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = h; g.fillRect(0, 0, 64, 256); const x = new THREE.CanvasTexture(c); x.anisotropy = 4; return x; }''')
rep("WAKE_MAT = WAKE_MAT || new THREE.MeshBasicMaterial({ map: fadeTex(true),", "WAKE_MAT = WAKE_MAT || new THREE.MeshBasicMaterial({ map: EAU1.on ? ecumeTex() : fadeTex(true),", 2)
rep("  if (sp > 6 && Math.random() < 0.6) { FX.mat.uniforms.col.value.setHex(0xffffff);", "  if (EAU1.on) { if (!jet && sp > 6) for (let q = 0; q < 2; q++) eau1Goutte(c, sp, 5, (Math.random() - 0.5) * 3, 1.6 + sp * 0.05); }\n  else if (sp > 6 && Math.random() < 0.6) { FX.mat.uniforms.col.value.setHex(0xffffff);")
rep("    for (let q = 0; q < n; q++) { FX.mat.uniforms.col.value.setHex(0xf2fbff);", "    if (EAU1.on) { for (let q = Math.min(4, n); q > 0; q--) eau1Goutte(c, sp, 1.9, (Math.random() - 0.5) * 2.2, 3 + sp / 9); if (Math.abs(c.s) > 0.4 && sp > 10) for (let q = 0; q < 2; q++) eau1Goutte(c, sp, 0.4, -Math.sign(c.s) * (3 + Math.random() * 3), 2.4); }\n    else for (let q = 0; q < n; q++) { FX.mat.uniforms.col.value.setHex(0xf2fbff);")
rep("    if (Math.abs(c.s) > 0.4 && sp > 10) { const sd = -Math.sign(c.s), px", "    if (!EAU1.on && Math.abs(c.s) > 0.4 && sp > 10) { const sd = -Math.sign(c.s), px")
rep("FX.a[i] = Math.max(0, FX.life[i]) * (FX.g[i] ? 0.8 : 0.45); }\n", "FX.a[i] = Math.max(0, FX.life[i]) * (FX.g[i] ? 0.8 : 0.45); }\n  if (EAU1.on) eau1Tick(dt);\n")
open(f, "w", encoding="utf-8").write(s); print("EAU1 : posé")
