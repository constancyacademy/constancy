# fabrique.py : construit les fichiers de la page d'essai conduisible à partir des fichiers de la V5, qui ne changent pas
# sortie : ultra_direct.js (moteur V5 + repères de mesure), taches.js (préparation de la rue, mêmes scripts que la vidéo)
import re, os
D = os.path.dirname(os.path.abspath(__file__)); U = os.path.dirname(D)
s = open(U + '/ultra.js').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
mk = lambda k: 'UL.mark("%s"); ' % k
rep('UL.render = function (r, scene, cam, out) { init(r);', 'UL.mark = () => {}; UL.mbk = 1; UL.render = function (r, scene, cam, out) { ' + mk('prepa') + 'init(r);')
rep('shadowDraw(r, scene, G); headShadow(r, scene, G); const cm', mk('ombresLampes') + 'shadowDraw(r, scene, G); ' + mk('ombresPhares') + 'headShadow(r, scene, G); ' + mk('cube') + 'const cm')
rep('U.uuRD.value = null; mirror(cam);', mk('miroir') + 'U.uuRD.value = null; mirror(cam);')
rep('scene.autoUpdate = false; r.setRenderTarget(T.main);', mk('scene') + 'scene.autoUpdate = false; r.setRenderTarget(T.main);')
rep('U.uuRefl.value = null; U.uuRD.value = null; r.autoClear = false; const vel', mk('halos') + 'U.uuRefl.value = null; U.uuRD.value = null; r.autoClear = false; const vel')
rep('M.ao.uniforms.uF.value =', mk('occlusion') + 'M.ao.uniforms.uF.value =')
rep('pass(r, M.vol, T.vol); M.blur', mk('brume') + 'pass(r, M.vol, T.vol); M.blur')
rep('M.mb.uniforms.uS.value = UL.noMB ? 0 : 0.22; pass(r, M.mb, T.hdr);', mk('flou') + 'M.mb.uniforms.uS.value = UL.noMB ? 0 : 0.22 * UL.mbk; pass(r, M.mb, T.hdr);')
rep('U.uuDep.value = T.main.depthTexture;', mk('pluie') + 'U.uuDep.value = T.main.depthTexture;')
rep('let src = T.hdr; for (let i = 0; i < 6; i++)', mk('lueur') + 'let src = T.hdr; for (let i = 0; i < 6; i++)')
rep('M.fin.uniforms.uE.value = UL.exp;', mk('finition') + 'M.fin.uniforms.uE.value = UL.exp;')
rep('r.autoClear = ac; r.shadowMap.autoUpdate = sm; };', 'r.autoClear = ac; r.shadowMap.autoUpdate = sm; UL.mark(null); };')
# chemin rapide (vite.js) : même image, l'ancien chemin reste là avec UL.vite = false
rep('if (UL.noSh) return; if (!ST[0])', 'if (UL.noSh) { if (UL.vite) UL.vPrep(scene); return; } if (!ST[0])')
rep('scene.updateMatrixWorld(); U.uuSh0.value = U.uuSh1.value = null;', 'if (UL.vite) UL.vPrep(scene); else scene.updateMatrixWorld(); U.uuSh0.value = U.uuSh1.value = null;')
i = s.index('const A = [], B = []; const walk = o => { if (!o.visible) return; if (o.isMesh && o.material && !Array.isArray(o.material) && !o.isSprite'); j = s.index('r.autoClear = true;', i) + len('r.autoClear = true;')
s = s[:i] + 'if (UL.vite) UL.shN = UL.vOmbre(r, ST[i], c, i, { x, z, d: 20, rm: 26, propres: 1 }); else { ' + s[i:j] + ' }' + s[j:]
i = s.index('const ev = q.ex && q.ex.visible;'); e = 'UL.hsN = [A.length, B.length];'; j = s.index(e, i) + len(e)
s = s[:i] + 'if (UL.vite) UL.hsN = UL.vOmbre(r, HT[n], c, 2 + n, { x, z, d: 60, rm: 40, dx: q.dx, dz: q.dz, ex: q.ex }); else { ' + s[i:j] + ' }' + s[j:]
rep('c.updateMatrixWorld(); r.setRenderTarget(T.cube, k); r.clear(); r.render(scene, c);', 'c.updateMatrixWorld(); c.matrixWorldInverse.copy(c.matrixWorld).invert(); const fs1 = UL.vite ? UL.vScene(c, "c" + k) : scene; r.setRenderTarget(T.cube, k); r.clear(); r.render(fs1, c);')
rep('r.render(scene, VC);', 'r.render(UL.vite ? UL.vScene(VC, undefined, cam) : scene, VC);')
rep('scene.traverseVisible(o => { if (!o.isSprite) return;', '(UL.vite && UL.vSpr ? f => UL.vSpr.forEach(f) : f => scene.traverseVisible(f))(o => { if (!o.isSprite) return;')
rep('r.clear(); r.render(scene, cam); UL.info', 'r.clear(); r.render(UL.vite ? UL.vScene(cam) : scene, cam); UL.info')
rep('} finally { if (ck) ck.value = ck0;', '} finally { if (UL.vite) UL.vFin(); if (ck) ck.value = ck0;')
rep('const nf = UL.cubeAll || T.cn < 6 ? 6 : 1;', 'let nf = UL.cubeAll || T.cn < 6 ? 6 : 1; /* une face tous les 1/30 s, le rythme de la vidéo, quel que soit le nombre d\'images par seconde */ if (UL.vite && nf === 1) { if (t - (T.ct || 0) < 0.0325 && t >= (T.ct || 0)) nf = 0; else T.ct = t; }')
open(D + '/ultra_direct.js', 'w').write(s)
# tâches de préparation : mêmes corps que ceux joués par demon.js, ici dans la page (p est imité par direct.js)
o = ['/* fabriqué par fabrique.py à partir des scripts de la vidéo V5 */\nwindow.__UJ = {};']
for n in ['init', 'graine', 'route', 'prep', 'beams', 'clear', 'recar', 'carq', 'rueA', 'libre']:
    t = open(U + '/' + n + '.js').read()
    if n == 'libre': assert t.count('R.setSize(1080, 1920, false)') == 1; t = t.replace('R.setPixelRatio(1); R.setSize(1080, 1920, false);', 'R.setPixelRatio(1); R.setSize(window.__UW, window.__UH, false);')
    if n == 'rueA': t = t.replace("path: '/home/user/ultra/rue.js'", "path: 'rue.js'")
    o.append('window.__UJ.%s = async (p) => {\n%s\n};' % (n, t))
open(D + '/taches.js', 'w').write('\n'.join(o))
r = open(U + '/rue.js').read(); assert r.count('"ultra_raw/" + n + ".glb"') == 1
open(D + '/rue_direct.js', 'w').write(r.replace('"ultra_raw/" + n + ".glb"', '(window.__UD || "") + "m/" + n + ".glb"'))
print('ok')
# acces.json : ce que la page d'essai ajoute au jeu en mémoire (mêmes accès que tests/mkt.sh et mku.sh, plus le branchement du dessin)
import json
t = open(U + '/../../tests/mkt.sh').read(); a1 = 'window.__W = () => ({'; b1 = re.search(r"s=s\.replace\(a,'(window\.__T = .*?)\\n'\+a\)", t, re.S).group(1)
m = open(U + '/mku.sh').read(); b2 = re.search(r"s=s\.replace\(a,'(window\.__W = .*?) SHUT,'\)", m, re.S).group(1)
A = [['window.__W = () => ({ SHUT,', b1 + '\n' + b2 + ' diagEtalon, renderFrame0b, FXR, occPass, occShow, SHUT,'],
     ['const GFORM = "https://', 'const GFORM = "" && "https://'],
     ["if ('serviceWorker' in navigator && location.protocol", "if (0 && 'serviceWorker' in navigator && location.protocol"],
     ['function renderFrame0() {', 'function renderFrame0() { const q = window.__ULTRAD; if (!q || !q.on) return renderFrame0b(); renderFrame0b(); q.draw(); }\nfunction renderFrame0b() {'],
     ['function updateMechanics(dt) {\n', 'function updateMechanics(dt) { if (window.__ULTRAD) return; /* voiture en panne posée au hasard : cachée en Ultra, son obstacle restait */\n'],
     ['  for (let i6 = 1; i6 <= n6; i6++) {', '  if (window.__ULTRAD) window.__ULTRAD.dtJeu = dt * n6;\n  for (let i6 = 1; i6 <= n6; i6++) {'],
     ['  if (FXR.on && FXR.comp && !MIR.on && !(DREAM && DREAM.on)) { const nk', '  if (window.__ULTRAD && window.__ULTRAD.on && !window.__ULTRAD.std) { /* le dessin du jeu est remplacé par celui de l\'Ultra */ try { cullInst(camera); } catch (e) {} try { const tn = performance.now(); snowTick(Math.min(0.1, (tn - (SNOW.t0 || tn)) / 1000)); SNOW.t0 = tn; } catch (e) {} return; }\n  if (FXR.on && FXR.comp && !MIR.on && !(DREAM && DREAM.on)) { const nk']]
g = open(U + '/../../index.html').read()
for a, b in A: assert g.count(a) == 1, (g.count(a), a)
json.dump(A, open(D + '/acces.json', 'w'), ensure_ascii=False); print('accès', len(A))
