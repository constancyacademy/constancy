# V310.156 (expert jeu, 2/12 14h45) · LE GRAND TITRE « TU ES À … » NE PASSE PLUS PAR-DESSUS UN MESSAGE (tâche 5 du sprint, début propre)
# Vu en testant V310.154 : Après la 1re livraison (bandeau violet retiré), « YOU'RE IN Constancy City · Downtown » s'affichait 3,6 s au milieu de l'écran
# PAR-DESSUS la carte « Make it yours », le départ du taxi et le message « Fire! ». Une phrase à la fois :
#  · Pas de titre de zone tant que la carte « Make it yours », un message d'aide, le taxi ou l'incendie sont à l'écran (il attend, puis s'affiche s'il est encore utile).
#  · S'il est déjà affiché et qu'un de ces messages arrive, il s'efface tout de suite.
#  · Au Jour 1, il reste 2,5 s au lieu de 3,6 s.
# Usage : python3 tools/patch_titre_zone.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()

a = 'const o = target(); if (!o) return; ZT.t -= dt;\n  if (!ZT.el) { ZT.el = document.createElement("div"); ZT.el.id = "zoneT";'
b = ('const o = target(); if (!o) return; ZT.t -= dt;\n'
     '  const ztBusy = !!document.getElementById("lookCard") || (typeof TX !== "undefined" && TX.on) || (typeof FIRE !== "undefined" && FIRE.on && FIRE.st !== "done") || !!(document.getElementById("help") && document.getElementById("help").classList.contains("on")); /* V310.156 : une phrase à la fois */\n'
     '  if (ztBusy && ZT.el && ZT.t > 0) { ZT.t = 0; } \n'
     '  if (!ZT.el) { ZT.el = document.createElement("div"); ZT.el.id = "zoneT";')
assert s.count(a) == 1, "site ZT debut"; s = s.replace(a, b)

a = 'if (n && n !== ZT.cur && ZT.ct > 1.2 && !document.getElementById("r3Ban")'
b = 'if (n && n !== ZT.cur && ZT.ct > 1.2 && !ztBusy && !document.getElementById("r3Ban")'
assert s.count(a) == 1, "site ZT cond"; s = s.replace(a, b)

a = 'ZT.cur = n; /* V310.104 : pas de titre de zone sous la jauge du Rex */ ZT.t = 3.6;'
b = 'ZT.cur = n; /* V310.104 : pas de titre de zone sous la jauge du Rex */ ZT.t = (P && (P.day || 1) === 1) ? 2.5 : 3.6; /* V310.156 */'
assert s.count(a) == 1, "site ZT duree"; s = s.replace(a, b)

open(p, "w", encoding="utf-8").write(s); print("OK", p)

s = open(p, encoding="utf-8").read()
a = 'snapR.render(snapScene, snapCam); const url = snapR.domElement.toDataURL("image/png"); snapScene.remove(o);'
b = 'let url = ""; if (typeof JAN !== "undefined" && (JAN.freedTex > 0 || JAN.freedCv > 0) && renderer) url = snapMain(w, h); /* V310.156 */ if (!url) { snapR.render(snapScene, snapCam); url = snapR.domElement.toDataURL("image/png"); } snapScene.remove(o);'
assert s.count(a) == 1, "site snapshot render"; s = s.replace(a, b)
a = 'function snapshot(key, build, w = 220, h = 160, dist = 1) {'
f = ('/* V310.156 (expert jeu) : vignette rendue par le moteur du jeu quand les images des textures ont été libérées (téléphone) · voir tools/patch_titre_zone.py */\n'
     'const SNAPRT = { rt: null, w: 0, h: 0 };\n'
     'function snapMain(w, h) { const W = w * 2, H = h * 2; let prev = null, cc = null, ca = 0, ok = false; try { if (!SNAPRT.rt || SNAPRT.w !== W || SNAPRT.h !== H) { if (SNAPRT.rt) SNAPRT.rt.dispose(); SNAPRT.rt = new THREE.WebGLRenderTarget(W, H); SNAPRT.w = W; SNAPRT.h = H; }\n'
     '  prev = renderer.getRenderTarget(); cc = renderer.getClearColor(new THREE.Color()); ca = renderer.getClearAlpha(); ok = true; snapCam.aspect = w / h; snapCam.updateProjectionMatrix();\n'
     '  renderer.setRenderTarget(SNAPRT.rt); renderer.setClearColor(0x000000, 0); renderer.clear(true, true, true); renderer.render(snapScene, snapCam); const px = new Uint8Array(W * H * 4); renderer.readRenderTargetPixels(SNAPRT.rt, 0, 0, W, H, px);\n'
     '  renderer.setRenderTarget(prev); renderer.setClearColor(cc, ca); ok = false;\n'
     '  const c2 = document.createElement("canvas"); c2.width = W; c2.height = H; const x2 = c2.getContext("2d"), id = x2.createImageData(W, H); for (let y = 0; y < H; y++) id.data.set(px.subarray((H - 1 - y) * W * 4, (H - y) * W * 4), y * W * 4); x2.putImageData(id, 0, 0);\n'
     '  const c1 = document.createElement("canvas"); c1.width = w; c1.height = h; const x1 = c1.getContext("2d"); x1.imageSmoothingEnabled = true; x1.imageSmoothingQuality = "high"; x1.drawImage(c2, 0, 0, w, h); return c1.toDataURL("image/png"); }\n'
     '  catch (e) { if (ok) { try { renderer.setRenderTarget(prev); renderer.setClearColor(cc, ca); } catch (er) {} } return ""; } }\n')
assert s.count(a) == 1, "site snapshot def"; s = s.replace(a, f + a)
open(p, "w", encoding="utf-8").write(s); print("OK vignettes", p)
