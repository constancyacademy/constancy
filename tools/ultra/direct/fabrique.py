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
A = [['window.__W = () => ({ SHUT,', b1 + '\n' + b2 + ' diagEtalon, renderFrame0b, FXR, SHUT,'],
     ['const GFORM = "https://', 'const GFORM = "" && "https://'],
     ["if ('serviceWorker' in navigator && location.protocol", "if (0 && 'serviceWorker' in navigator && location.protocol"],
     ['function renderFrame0() {', 'function renderFrame0() { const q = window.__ULTRAD; if (!q || !q.on) return renderFrame0b(); renderFrame0b(); q.draw(); }\nfunction renderFrame0b() {'],
     ['  for (let i6 = 1; i6 <= n6; i6++) {', '  if (window.__ULTRAD) window.__ULTRAD.dtJeu = dt * n6;\n  for (let i6 = 1; i6 <= n6; i6++) {'],
     ['  if (FXR.on && FXR.comp && !MIR.on && !(DREAM && DREAM.on)) { const nk', '  if (window.__ULTRAD && window.__ULTRAD.on && !window.__ULTRAD.std) { /* le dessin du jeu est remplacé par celui de l\'Ultra */ try { cullInst(camera); } catch (e) {} try { const tn = performance.now(); snowTick(Math.min(0.1, (tn - (SNOW.t0 || tn)) / 1000)); SNOW.t0 = tn; } catch (e) {} return; }\n  if (FXR.on && FXR.comp && !MIR.on && !(DREAM && DREAM.on)) { const nk']]
g = open(U + '/../../index.html').read()
for a, b in A: assert g.count(a) == 1, (g.count(a), a)
json.dump(A, open(D + '/acces.json', 'w'), ensure_ascii=False); print('accès', len(A))
