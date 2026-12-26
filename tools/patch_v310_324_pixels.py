#!/usr/bin/env python3
"""V310.324 · Coût de la carte graphique (• Testeur, 24.12.2026 13h47 : la ville tient 60 à définition 1,2 et 53 à 1,79 · c'est la carte graphique qui limite)
À la fin de la scène, three.js recopie l'image lissée ET sa profondeur (4 valeurs par pixel) vers une copie que personne ne lit. Ici, seule l'image est recopiée et la profondeur est abandonnée : même image, moins de mémoire lue et écrite à chaque image.
Témoin : ?px=0.
Réglages de mesure, jamais actifs en jeu : ?msaa=0, 2 (lissage de la scène, 4 en jeu) et ?toile=1 (toile sans second lissage).
Usage : python3 tools/patch_v310_324_pixels.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const PXL = " in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

rep("function fxInit() {", '''const PXL = { on: !/[?&]px=0(&|$)/.test(location.search), ms: (m => m ? +m[1] : -1)(/[?&]msaa=([0-8])\\b/.exec(location.search)), n: 0 };
/* V310.324 : la profondeur lissée n'est ni recopiée ni gardée (aucune passe ne la relit) */
function pxlInit() { if (!PXL.on || PXL.ok || !renderer.capabilities.isWebGL2) return; PXL.ok = 1; const gl = renderer.getContext(), b0 = gl.blitFramebuffer; gl.blitFramebuffer = function (a, b, c, d, e, f, g, h, mask, filt) { if ((mask & gl.COLOR_BUFFER_BIT) && (mask & gl.DEPTH_BUFFER_BIT) && !(mask & gl.STENCIL_BUFFER_BIT)) { PXL.n++; gl.invalidateFramebuffer(gl.READ_FRAMEBUFFER, [gl.DEPTH_ATTACHMENT]); mask = gl.COLOR_BUFFER_BIT; } return b0.call(gl, a, b, c, d, e, f, g, h, mask, filt); }; }
function fxInit() {''')
rep("rt.samples = PHONE ? 2 : 4; /* V310.313 */ }", "rt.samples = PXL.ms > 0 ? PXL.ms : PHONE ? 2 : 4; /* V310.313 */ if (PXL.ms === 0) rt = undefined; try { pxlInit(); } catch (e) {} }")
rep("antialias: !TOUCH_DEV(), powerPreference", "antialias: !TOUCH_DEV() && !/[?&]toile=1\\b/.test(location.search), powerPreference")
open(f, "w", encoding="utf-8").write(s)
print("posé")
