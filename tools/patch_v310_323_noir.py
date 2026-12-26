#!/usr/bin/env python3
# V310.323.1 · UN OBJET NOIR AU CENTRE NE FAIT PLUS CROIRE À UNE IMAGE NOIRE (• Testeur, 23.12.2026 19h44, suite de l'alerte de Thomas : « Le jeu redémarre », « l'effet de vitesse […] une fois sur deux »)
#   AVANT : un seul pixel lu (centre, quart bas : l'arrière de la voiture ou le tableau de bord). Noir 2 fois : halo et effet de vitesse coupés pour toute la partie. 3 fois : page rechargée en conduite.
#   MAINTENANT : 5 pixels écartés (dont le haut de l'image), image noire seulement si les 5 le sont. L'image revient : halo et effet de vitesse aussi (une fois, sinon ils restent coupés).
#   La page ne se recharge que si l'image reste entièrement noire après 3 réparations de suite.
# usage : python3 tools/patch_v310_323_noir.py index.html   (rejouable)   témoin : ?noir1=1 (un seul pixel, comme avant)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "function noirLit(" in s: print("image noire : déjà posé"); sys.exit(0)
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:110]); s = s.replace(a, b)
rep("const NOIR = { t: 0, k: 0, fix: 0, px: new Uint8Array(4) };", """const NOIR = { t: 0, k: 0, fix: 0, px: new Uint8Array(20), un: /[?&]noir1=1\\b/.test(location.search), s: 0, def: 0, on0: null };
/* V310.323.1 : 5 pixels écartés · centre bas (voiture), deux coins hauts (ciel, façades), deux côtés */
function noirLit(gl, c, pbo) { const w = c.width, h = c.height, L = [[w >> 1, h >> 2], [w >> 3, (h * 7) >> 3], [(w * 7) >> 3, (h * 7) >> 3], [w >> 3, (h / 3) | 0], [(w * 7) >> 3, h >> 1]]; for (let i = 0; i < 5; i++) { const q = NOIR.un ? L[0] : L[i]; if (pbo) gl.readPixels(q[0], q[1], 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, i * 4); else gl.readPixels(q[0], q[1], 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, NOIR.px.subarray(i * 4, i * 4 + 4)); } }""")
rep("gl.bufferData(gl.PIXEL_PACK_BUFFER, 4, gl.STREAM_READ);", "gl.bufferData(gl.PIXEL_PACK_BUFFER, 20, gl.STREAM_READ);")
rep("gl.readPixels(c.width >> 1, c.height >> 2, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, 0);", "noirLit(gl, c, true);")
rep("gl.readPixels(c.width >> 1, c.height >> 2, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, NOIR.px); noirJuge();", "noirLit(gl, c, false); noirJuge();")
rep("const b = NOIR.px[0] + NOIR.px[1] + NOIR.px[2]; if (b > 2) { NOIR.k = 0; return; }", "let b = 0; for (let i = 0; i < 20; i += 4) b = Math.max(b, NOIR.px[i] + NOIR.px[i + 1] + NOIR.px[i + 2]); if (b > 2) { NOIR.k = 0; NOIR.s = 0; if (NOIR.fix && !NOIR.def) { NOIR.def = 1; NOIR.fix = 0; if (NOIR.on0) FXR.on = true; } return; }")
rep("if (NOIR.fix >= 3 && typeof glLost === \"function\") { glLost(); return; } try { FXR.on = false; } catch (e) {}", "if (++NOIR.s >= 3 && typeof glLost === \"function\") { glLost(); return; } try { if (FXR.on) NOIR.on0 = true; FXR.on = false; } catch (e) {}")
open(p, "w", encoding="utf-8").write(s); print("image noire : posé")
