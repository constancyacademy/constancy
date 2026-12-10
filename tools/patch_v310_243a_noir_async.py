# V310.243a · Le détecteur d'image noire (240, 239f) lisait 1 pixel avec gl.readPixels toutes les 3 s : lecture BLOQUANTE (le processeur attend que la carte graphique ait fini l'image)
# → un à-coup toutes les 3 s en jeu (0,82 s cumulées dans le profil cloud du zip Y8 242 avant l'entrée en jeu).
# Sur WebGL2 la lecture passe par un tampon (PBO) et une barrière (fenceSync) relevée aux images suivantes, sans jamais attendre · WebGL1 : lecture directe toutes les 6 s.
# Même jugement qu'avant (2 lectures noires de suite → réparation, 3e fois → reprise).
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
a = 'function noirTest() { const now = performance.now(); if (now - NOIR.t < 3000 || G.mode !== "play" || G.inside || (typeof PHOTO !== "undefined" && PHOTO.on)) return; NOIR.t = now; try { const gl = renderer.getContext(), c = renderer.domElement; gl.readPixels(c.width >> 1, c.height >> 2, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, NOIR.px); const b = NOIR.px[0] + NOIR.px[1] + NOIR.px[2];'
b = ('function noirTest() { const now = performance.now(); if (G.mode !== "play" || G.inside || (typeof PHOTO !== "undefined" && PHOTO.on)) { noirDrop(); return; } try { const gl = renderer.getContext(), c = renderer.domElement;'
     ' if (NOIR.sync) { const st = gl.clientWaitSync(NOIR.sync, 0, 0); if (st === gl.TIMEOUT_EXPIRED) { if (now - NOIR.pt > 2000) noirDrop(); return; } gl.deleteSync(NOIR.sync); NOIR.sync = null; gl.bindBuffer(gl.PIXEL_PACK_BUFFER, NOIR.pbo); gl.getBufferSubData(gl.PIXEL_PACK_BUFFER, 0, NOIR.px); gl.bindBuffer(gl.PIXEL_PACK_BUFFER, null); noirJuge(); return; }'
     ' const w2 = !!(renderer.capabilities.isWebGL2 && gl.fenceSync && gl.PIXEL_PACK_BUFFER); if (now - NOIR.t < (w2 ? 3000 : 6000)) return; NOIR.t = now;'
     ' if (w2) { if (!NOIR.pbo) { NOIR.pbo = gl.createBuffer(); gl.bindBuffer(gl.PIXEL_PACK_BUFFER, NOIR.pbo); gl.bufferData(gl.PIXEL_PACK_BUFFER, 4, gl.STREAM_READ); gl.bindBuffer(gl.PIXEL_PACK_BUFFER, null); } gl.bindBuffer(gl.PIXEL_PACK_BUFFER, NOIR.pbo); gl.readPixels(c.width >> 1, c.height >> 2, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, 0); gl.bindBuffer(gl.PIXEL_PACK_BUFFER, null); NOIR.sync = gl.fenceSync(gl.SYNC_GPU_COMMANDS_COMPLETE, 0); gl.flush(); NOIR.pt = now; return; }'
     ' gl.readPixels(c.width >> 1, c.height >> 2, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, NOIR.px); noirJuge(); } catch (e) { noirDrop(); } }\n'
     'function noirDrop() { try { if (NOIR.sync) { renderer.getContext().deleteSync(NOIR.sync); NOIR.sync = null; } } catch (e) { NOIR.sync = null; } } /* V310.243a */\n'
     'function noirJuge() { try { const b = NOIR.px[0] + NOIR.px[1] + NOIR.px[2];')
rep(a, b)
open(p, "w", encoding="utf-8").write(s); print("243a ok")
