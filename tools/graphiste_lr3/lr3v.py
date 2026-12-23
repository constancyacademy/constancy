#!/usr/bin/env python3
# • Graphiste · LR3 : vues de la planche, AVANT (lot coupé) puis APRÈS (passants habillés) dans la même session, caméras accrochées aux mêmes passants
# usage : lr3v.py PORT avant|apres [vues...]
import sys, json, urllib.request, urllib.parse
P = sys.argv[1]; ET = sys.argv[2]; ONLY = sys.argv[3:]
D = '/home/user/t/w11/lr3/'
def ev(js, t=540):
    d = json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval" % P, data=js.encode()), timeout=t).read().decode())
    if 'err' in d: raise RuntimeError(d['err'][:600])
    return d.get('ok')
def shot(name): urllib.request.urlopen("http://localhost:%s/shot?path=%s&q=93" % (P, urllib.parse.quote(D + name + '.jpg')), timeout=120).read()
HUD = "if (!document.getElementById('gfxHide')) { const st = document.createElement('style'); st.id = 'gfxHide'; st.textContent = 'body > *:not(#game):not(script):not(style){visibility:hidden !important}'; document.head.appendChild(st); }"
def hour(night): return "W.P.nightStart = 1; W.creatorSetHour(8.3);" if night else "W.P.nightStart = false; W.creatorSetHour(13);"
def subj(i, dist, side, height, fov, night):
    return ev("const T = __T(), W = __W(), c0 = W.G.car, p = T.peds[%d], h = p.mesh; %s %s let fx = Math.sin(h.rotation.y), fz = Math.cos(h.rotation.y); c0.x = c0._lx = h.position.x + fx * (%f + 11) + fz * 5; c0.z = c0._lz = h.position.z + fz * (%f + 11) - fx * 5; c0.h = 0; c0.v = 0; window.__camK = null; window.__hold = true; await window.__step(5); fx = Math.sin(h.rotation.y); fz = Math.cos(h.rotation.y); const C = [h.position.x + fx * %f + fz * %f, %f, h.position.z + fz * %f - fx * %f]; window.__camK = () => ({ p: C, t: [h.position.x, %f - 0.15, h.position.z], fov: %f }); await window.__step(1); T.rf(); return [h.visible, !!h.userData.lr3, h.userData.clip, +p.speed.toFixed(2)];" % (i, HUD, hour(night), dist, dist, dist, side, height, dist, side, height, fov))
def fixe(cam, car, night, n=5):
    return ev("const T = __T(), W = __W(), c0 = W.G.car; %s %s %s window.__camK = %s; window.__hold = true; await window.__step(%d); T.rf(); return 1;" % (HUD, hour(night), ("window.__tp(%s); await window.__step(2);" % car) if car else "", ("() => ({ %s })" % cam) if cam else "null", n))
VUES = [
    ('main', lambda: subj(9, 4.6, 1.2, 1.35, 40, 0)),
    ('bebe', lambda: subj(5, 3.3, 0.8, 1.45, 38, 0)),
    ('verre', lambda: subj(28, 3.3, -0.8, 1.45, 38, 1)),
    ('pres', lambda: subj(43, 4.0, 1.0, 1.45, 42, 0)),
    ('depart', lambda: fixe(None, '0, 0, 0', 0, 6)),
    ('trottoir', lambda: fixe('p: [6, 1.7, 10.2], t: [30, 1.3, 11.6], fov: 50', '0, 0, 0', 0)),
    ('trottoir_nuit', lambda: fixe('p: [6, 1.7, 10.2], t: [30, 1.3, 11.6], fov: 50', '0, 0, 0', 1)),
    ('loin', lambda: fixe('p: [-8, 2.2, 0], t: [-70, 1.2, 4], fov: 30', '0, 0, 0', 0)),
    ('carrefour', lambda: fixe('p: [-30, 16, -30], t: [0, 0, 12], fov: 60', '0, 0, 0', 0)),
]
for n, f in VUES:
    if ONLY and n not in ONLY: continue
    r = f(); shot('%s_%s' % (ET, n)); print(ET, n, r, flush=True)
