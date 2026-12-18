# V310.300.3 : la vitrine de la boutique dessine avec le moteur du jeu quand le gardien des textures (JAN) a libéré des images
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:80])
    s = s.replace(a, b)
rep('const SNAPRT = { rt: null, w: 0, h: 0 };',
    'const SNAPRT = { rt: null, w: 0, h: 0 };\n'
    '/* V310.300.3 (Testeur 18.12 13h49 : 2 erreurs texImage2D sur téléphone après rechargement avec peinture et aileron) : la vitrine de la boutique copie la voiture du joueur, dont les images déjà envoyées à la carte graphique ont été libérées (JAN) · le petit moteur des vignettes devait les renvoyer et échouait (erreur + rectangles noirs) · elle passe alors par le moteur du jeu, qui les a déjà */\n'
    'const VITRT = { rt: null, w: 0, h: 0, px: null, id: null, f: 0 };\n'
    'function vitMain(W, H, ctx) { let prev = null, cc = null, ca = 0, ok = false; try { if (!VITRT.rt || VITRT.w !== W || VITRT.h !== H) { if (VITRT.rt) VITRT.rt.dispose(); VITRT.rt = new THREE.WebGLRenderTarget(W, H); VITRT.w = W; VITRT.h = H; VITRT.px = new Uint8Array(W * H * 4); VITRT.id = ctx.createImageData(W, H); }\n'
    '  prev = renderer.getRenderTarget(); cc = renderer.getClearColor(new THREE.Color()); ca = renderer.getClearAlpha(); ok = true;\n'
    '  renderer.setRenderTarget(VITRT.rt); renderer.setClearColor(0x000000, 0); renderer.clear(true, true, true); renderer.render(snapScene, snapCam); renderer.readRenderTargetPixels(VITRT.rt, 0, 0, W, H, VITRT.px); renderer.setRenderTarget(prev); renderer.setClearColor(cc, ca); ok = false;\n'
    '  const px = VITRT.px, d = VITRT.id.data; for (let y = 0; y < H; y++) d.set(px.subarray((H - 1 - y) * W * 4, (H - y) * W * 4), y * W * 4); ctx.putImageData(VITRT.id, 0, 0); return true; }\n'
    '  catch (e) { if (ok) { try { renderer.setRenderTarget(prev); renderer.setClearColor(cc, ca); } catch (er) {} } return false; } }\n'
    'function vitFree() { if (VITRT.rt) { try { VITRT.rt.dispose(); } catch (e) {} } VITRT.rt = null; VITRT.px = null; VITRT.id = null; VITRT.w = VITRT.h = 0; }')
rep('const frame = () => { if (!cv.isConnected) { snapScene.remove(obj); return; }',
    'const frame = () => { if (!cv.isConnected) { snapScene.remove(obj); vitFree(); return; }')
rep('snapR.setClearColor(0x000000, 0); snapR.render(snapScene, snapCam); ctx.clearRect(0, 0, W, H); ctx.drawImage(snapR.domElement, 0, 0, W, H); cv.dataset.ok = "1"; requestAnimationFrame(frame); };',
    'const jf = typeof JAN !== "undefined" && (JAN.freedTex > 0 || JAN.freedCv > 0) && renderer; if (jf && (VITRT.f++ & 1) && cv.dataset.ok) { requestAnimationFrame(frame); return; } /* V310.300.3 : 30 images/s suffisent à la vitrine */ if (!(jf && vitMain(W, H, ctx))) { snapR.setClearColor(0x000000, 0); snapR.render(snapScene, snapCam); ctx.clearRect(0, 0, W, H); ctx.drawImage(snapR.domElement, 0, 0, W, H); } cv.dataset.ok = "1"; requestAnimationFrame(frame); };')
open(p, "w", encoding="utf-8").write(s)
print("ok")
