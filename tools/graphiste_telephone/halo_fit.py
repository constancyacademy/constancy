#!/usr/bin/env python3
# • Graphiste · halo coupé sur téléphone : même image figée, halo en marche puis halo coupé SANS appoint (pour ajuster l'appoint)
# usage : halo_fit.py PORT
import sys, json, urllib.request, urllib.parse, os
P = sys.argv[1]; D = '/home/user/t/w11/halo/'; os.makedirs(D, exist_ok=True)
def ev(js, t=600):
    d = json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval" % P, data=js.encode()), timeout=t).read().decode())
    if 'err' in d: raise RuntimeError(d['err'][:600])
    return d.get('ok')
def shot(name): urllib.request.urlopen("http://localhost:%s/shot?path=%s&q=97" % (P, urllib.parse.quote(D + name + '.jpg')), timeout=120).read()
HUD = "if (!document.getElementById('gfxHide')) { const st = document.createElement('style'); st.id = 'gfxHide'; st.textContent = 'body > *:not(#game):not(script):not(style){visibility:hidden !important}'; document.head.appendChild(st); }"
SPOTS = [('centre', '0, 0, 0'), ('maisons', '-224, 224, 0'), ('est', '280, 0, 0'), ('sud', '56, -336, 0'), ('csud', '0, 112, 3.1416'), ('ouest', '-168, -56, 1.5708'), ('nord', '112, 280, 0')]
ETAT = """const T = __T(), G = T.GFX, r = T.renderer, cv = r.domElement, S = %s;
G.ngOff = 0; cv.classList.toggle('nograde', !!S.ng); if (T.FXR) T.FXR.on = !!S.fx; G.halo = S.halo;
for (let i = 0; i < 8; i++) { T.rf(); await new Promise(q => setTimeout(q, 40)); }
return { K: G.K.value, fx: T.FXR ? T.FXR.on : null, hv: +G.hv.toFixed(4), H: G.H.value.toArray ? G.H.value.toArray().map(x => +x.toFixed(4)) : +G.H.value.toFixed(4), cls: cv.className };"""
for name, tp in SPOTS:
    ev("const T = __T(), W = __W(); %s W.P.nightStart = false; W.creatorSetHour(13); window.__camK = null; window.__hold = true; window.__tp(%s); await window.__step(12); return 1;" % (HUD, tp))
    for k, st in (('on', '{ ng: 0, fx: 1, halo: 1 }'), ('off', '{ ng: 1, fx: 0, halo: 0 }'), ('app', '{ ng: 1, fx: 0, halo: 1 }')):
        r = ev(ETAT % st); shot(name + '_' + k); print(name, k, json.dumps(r), flush=True)
ev(ETAT % '{ ng: 0, fx: 1, halo: 1 }')
