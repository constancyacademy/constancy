#!/usr/bin/env python3
# • Graphiste · rendu sur téléphone : même image figée dans 3 états
#   A = aujourd'hui sur un téléphone qui peine (dernier cran de la qualité auto : plus aucune couleur) · B = complet (ordinateur) · C = allégé (téléphone, avec le correctif, même cran)
# usage : tel.py PORT [vues...]
import sys, json, urllib.request, urllib.parse
P = sys.argv[1]; ONLY = sys.argv[2:]
D = '/home/user/t/w11/tel/'
def ev(js, t=600):
    d = json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval" % P, data=js.encode()), timeout=t).read().decode())
    if 'err' in d: raise RuntimeError(d['err'][:600])
    return d.get('ok')
def shot(name): urllib.request.urlopen("http://localhost:%s/shot?path=%s&q=93" % (P, urllib.parse.quote(D + name + '.jpg')), timeout=120).read()
HUD = "if (!document.getElementById('gfxHide')) { const st = document.createElement('style'); st.id = 'gfxHide'; st.textContent = 'body > *:not(#game):not(script):not(style){visibility:hidden !important}'; document.head.appendChild(st); }"
H = { 'jour': "W.P.nightStart = false; W.creatorSetHour(13);", 'nuit': "W.P.nightStart = 1; W.creatorSetHour(8.3);" }
SPOTS = [('centre', '0, 0, 0'), ('maisons', '-224, 224, 0'), ('est', '280, 0, 0'), ('sud', '56, -336, 0')]
ETAT = """const T = __T(), G = T.GFX, r = T.renderer, cv = r.domElement, S = %s;
G.ngOff = S.ngOff; cv.classList.toggle('nograde', !!S.ng); if (T.FXR) T.FXR.on = !!S.fx;
if (G.lite !== S.lite) { G.lite = S.lite; const seen = []; T.scene.traverse(o => { if (!o.material) return; for (const m of [].concat(o.material)) { const p = r.properties.get(m); if (p && p.uniforms && p.uniforms.uGfxR && seen.indexOf(m) < 0) { seen.push(m); m.needsUpdate = true; } } }); }
for (let i = 0; i < 6; i++) { T.rf(); await new Promise(q => setTimeout(q, 40)); }
let nL = 0, nF = 0; for (const p of r.info.programs) { const k = p.cacheKey || ''; if (k.indexOf('RL') >= 0 && /gfx\\d+RL$/.test(k)) nL++; }
return { K: G.K.value, Ry: +G.R.value.y.toFixed(2), rk: +G.rk.toFixed(2), cls: cv.className, fx: T.FXR ? T.FXR.on : null, lite: G.lite, progs: r.info.programs.length };"""
ST = { 'A': '{ ngOff: 1, ng: 1, fx: 0, lite: 0 }', 'B': '{ ngOff: 0, ng: 0, fx: 1, lite: 0 }', 'C': '{ ngOff: 0, ng: 1, fx: 0, lite: 1 }' }
for name, tp in SPOTS:
    for m in ('jour', 'nuit'):
        v = name + '_' + m
        if ONLY and v not in ONLY and name not in ONLY: continue
        ev("const T = __T(), W = __W(); %s %s window.__camK = null; window.__hold = true; window.__tp(%s); await window.__step(12); return 1;" % (HUD, H[m], tp))
        for k in ('A', 'B', 'C'):
            r = ev(ETAT % ST[k]); shot(v + '_' + k); print(v, k, json.dumps(r), flush=True)
        ev(ETAT % ST['B'])
