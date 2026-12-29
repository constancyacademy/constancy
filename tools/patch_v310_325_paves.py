#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · Les écrans de la passe d'occlusion se trouvent tout seuls.
La passe d'origine (V310.319) connaît 402 pavés notés à la main. Tout volume droit et fermé de 8 m et plus posé dans la ville en devient un, avec ses mesures exactes (?paves=0).
Usage : python3 tools/patch_v310_325_paves.py index.html (après patch_v310_325_caches.py) · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "function lotPaves(" in s:
    print("déjà posé"); sys.exit(0)
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)
r("if (!(ex + ez > 60) || !isFinite(ex + ez)) return;\n", "if (!isFinite(ex + ez)) return; if (ex + ez > 8) lotPaves(g, P.array, k); if (!(ex + ez > 60)) return;\n")
r("mr: !/[?&]mret=0(&|$)/.test(location.search), n: 0,", "mr: !/[?&]mret=0(&|$)/.test(location.search), pv: !/[?&](paves|lots)=0(&|$)/.test(location.search), max: 260, np: 0, n: 0,")
r("function occMat1(o, m, it) {", r'''/* PAVÉS PLEINS TROUVÉS TOUT SEULS : un volume fait d'une BoxGeometry droite (6 faces, 24 sommets, 36 index) reste reconnaissable dans un morceau fusionné · tout mur, étage ou bâtiment de 8 m et plus devient un écran de la passe d'occlusion, avec ses mesures exactes · ?paves=0 */
function lotPaves(g, A, k) { if (!LOTB.pv || !g.index || !g.index.array) return; const I = g.index.array, n = I.length, out = [];
  for (let i = 0; i + 35 < n;) { const v = I[i]; if (I[i + 1] !== v + 2 || I[i + 2] !== v + 1 || I[i + 30] !== v + 20 || I[i + 35] !== v + 21 || v * 3 + 72 > A.length) { i += 3; continue; }
    let ok = true; for (let c = 0; c < 6 && ok; c++) { const q = i + c * 6, w = v + c * 4; if (I[q] !== w || I[q + 1] !== w + 2 || I[q + 2] !== w + 1 || I[q + 3] !== w + 2 || I[q + 4] !== w + 3 || I[q + 5] !== w + 1) ok = false; } if (!ok) { i += 3; continue; } i += 36;
    let x0 = Infinity, y0 = Infinity, z0 = Infinity, x1 = -Infinity, y1 = -Infinity, z1 = -Infinity; for (let j = v * 3, e = j + 72; j < e; j += 3) { const x = A[j], y = A[j + 1], z = A[j + 2]; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; if (z < z0) z0 = z; if (z > z1) z1 = z; }
    const w = (x1 - x0) * k, h = (y1 - y0) * k, d = (z1 - z0) * k; if (!((w > d ? w : d) >= 8) || !(h >= 3.5) || !((w < d ? w : d) >= 0.25)) continue;
    /* 8 coins, chacun touché par 3 faces, et les 6 faces tournées vers l'extérieur */ const T = 2e-3 / k, cn = [0, 0, 0, 0, 0, 0, 0, 0]; for (let j = v * 3, e = j + 72; j < e && ok; j += 3) { let c = 0; if (A[j] - x0 > T) { if (x1 - A[j] > T) ok = false; c |= 1; } if (A[j + 1] - y0 > T) { if (y1 - A[j + 1] > T) ok = false; c |= 2; } if (A[j + 2] - z0 > T) { if (z1 - A[j + 2] > T) ok = false; c |= 4; } cn[c]++; } if (!ok || cn.some(q => q !== 3)) continue;
    const mx = (x0 + x1) / 2, my = (y0 + y1) / 2, mz = (z0 + z1) / 2; for (let c = 0; c < 6 && ok; c++) { const a = (v + c * 4) * 3, b = a + 6, t = a + 3, ux = A[b] - A[a], uy = A[b + 1] - A[a + 1], uz = A[b + 2] - A[a + 2], tx = A[t] - A[a], ty = A[t + 1] - A[a + 1], tz = A[t + 2] - A[a + 2]; if (!((uy * tz - uz * ty) * (A[a] - mx) + (uz * tx - ux * tz) * (A[a + 1] - my) + (ux * ty - uy * tx) * (A[a + 2] - mz) > 0)) ok = false; } if (!ok) continue;
    out.push(x0 * k, y0 * k, z0 * k, x1 * k, y1 * k, z1 * k); }
  if (out.length) { g.__pv = new Float32Array(out); LOTB.np += out.length / 6; } }
/* pavés des objets fixes de la scène, posés sans rotation · refait à chaque recensement */
function lotPavesListe(L) { if (!LOTB.pv) return; const S = 0.06, R = [], vu = new Set(), kf = b => b.map(x => Math.round(x * 2)).join(); for (const b of OCC.B) vu.add(kf([b.x0 - S, b.y0 - S, b.z0 - S, b.x1 + S, b.y1 + S, b.z1 + S]));
  for (const it of L) { const o = it.o, g = it.g, V = g && g.__pv; if (!V || it.t !== 0 || o.parent !== scene || !occWall(o.material) || !lotMur(o.material)) continue; const e = o.matrixWorld.elements; if (e[1] || e[2] || e[4] || e[6] || e[8] || e[9] || !(e[0] > 0) || !(e[5] > 0) || !(e[10] > 0)) continue; const ch = [o], gs = [g], tr = [e.slice()], st = [false];
    for (let i = 0; i < V.length; i += 6) { const b = [V[i] * e[0] + e[12], V[i + 1] * e[5] + e[13], V[i + 2] * e[10] + e[14], V[i + 3] * e[0] + e[12], V[i + 4] * e[5] + e[13], V[i + 5] * e[10] + e[14]], q = kf(b); if (vu.has(q)) continue; vu.add(q); R.push({ x0: b[0] + S, x1: b[3] - S, y0: b[1] + S, y1: b[4] - S, z0: b[2] + S, z1: b[5] - S, ch, gs, tr, st, mr: 1, sc: 0 }); } }
  LOTB.R = R; LOTB.cx = 1e9; }
/* une matière d'écran : celle d'origine, ou une retouche lue à sa construction qui ne déplace aucun sommet et ne troue aucun point */
function lotMur(m) { const h = obcOwn(m); return h === OBC0 || h === farFogShader || (m.__vs === 0 && m.__fs === 0); }
/* écrans retenus : les plus grands vus d'ici, refaits tous les 8 m */
function lotProches(cx, cy, cz) { if (!LOTB.R) return OCC.B; if (Math.abs(cx - LOTB.cx) + Math.abs(cz - LOTB.cz) + Math.abs(cy - LOTB.cy) < 8) return LOTB.N; LOTB.cx = cx; LOTB.cy = cy; LOTB.cz = cz; const Z = []; for (const A of [OCC.B, LOTB.R]) for (let i = 0; i < A.length; i++) { const b = A[i], dx = cx < b.x0 ? b.x0 - cx : cx > b.x1 ? cx - b.x1 : 0, dy = cy < b.y0 ? b.y0 - cy : cy > b.y1 ? cy - b.y1 : 0, dz = cz < b.z0 ? b.z0 - cz : cz > b.z1 ? cz - b.z1 : 0, d2 = dx * dx + dy * dy + dz * dz; if (d2 > 810000) continue; const w = b.x1 - b.x0, d = b.z1 - b.z0; b.sc = (w > d ? w : d) * (b.y1 - b.y0) / (d2 + 60); if (b.sc > 0.0008) Z.push(b); } Z.sort((a, b) => b.sc - a.sc); if (Z.length > LOTB.max) Z.length = LOTB.max; return LOTB.N = Z; }
function occMat1(o, m, it) {''')
r("it.g.__cb.length > 6) : []; ", "it.g.__cb.length > 6) : []; lotPavesListe(L); ")
r("OCC.n = 0; OCC.nb = 0; const B = OCC.B; if (!B.length", "OCC.n = 0; OCC.nb = 0; if (!OCC.B.length && !LOTB.R) return; const B = lotProches(cam.matrixWorld.elements[12], cam.matrixWorld.elements[13], cam.matrixWorld.elements[14]); if (!B.length")
r("if (b.st[k]) { const hk", "if (b.mr) { if (!lotMur(me.material)) return false; } else if (b.st[k]) { const hk")
assert s.count("vuqSh(this, sh.vertexShader)") == 2; s = s.replace("vuqSh(this, sh.vertexShader)", "vuqSh(this, sh.vertexShader, sh.fragmentShader)")
r("function vuqSh(m, v) { if (m) try { ", "function vuqSh(m, v, fr) { if (m) try { m.__fs = /discard|gl_FragDepth/.test(fr || \"discard\") ? 1 : 0; ")
open(f, "w", encoding="utf-8").write(s); print("posé")
