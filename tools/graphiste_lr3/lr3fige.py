#!/usr/bin/env python3
# • Graphiste · LR3 : planche à image figée. Par lieu : vues AVANT (personne n'est habillé), habillage des passants du lieu sans rien déplacer, mêmes vues APRÈS.
# usage : lr3fige.py PORT   (session ordinateur ouverte avec &lr3=0)
import sys, json, time, urllib.request, urllib.parse, os
P = sys.argv[1]; D = '/home/user/t/w11/lr3f/'; os.makedirs(D, exist_ok=True)
def ev(js, t=540):
    d = json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval" % P, data=js.encode()), timeout=t).read().decode())
    if 'err' in d: raise RuntimeError(d['err'][:900])
    return d.get('ok')
def shot(name): urllib.request.urlopen("http://localhost:%s/shot?path=%s&q=93" % (P, urllib.parse.quote(D + name + '.jpg')), timeout=120).read()
HUD = "if (!document.getElementById('gfxHide')) { const st = document.createElement('style'); st.id = 'gfxHide'; st.textContent = 'body > *:not(#game):not(script):not(style){visibility:hidden !important}'; document.head.appendChild(st); }"
# 1 · charger le lot sans habiller personne : le repère des silhouettes (LR3.im) est mis de côté, lr3Tick ne fait alors rien
print(ev("""const T = __T(), L = T.LR3, all = []; %s T.peds.forEach((p, i) => all.push([p.mesh, i, 0])); T.CROSS.list.forEach((c, i) => all.push([c.h, i, 1])); T.WALKERS.forEach((w, i) => all.push([w.h, i, 2])); T.joggers.forEach((j, i) => all.push([j.mesh, i, 3])); T.STREET.list.forEach((s, i) => { all.push([s.pair[0], i * 2, 4]); all.push([s.pair[1], i * 2 + 1, 4]); });
window.__lr = all; window.__hold = true; L.on = 1; L.t0 = performance.now() - 5000; return [all.length, all.filter(e => e[0] && e[0].userData.lr3).length];""" % HUD), flush=True)
for k in range(60):
    r = ev("const T = __T(), L = T.LR3; if (L.im) { window.__im = L.im; L.im = null; } if (!window.__im) await window.__step(1); return [L.on, L.p, L.ok, !!window.__im, window.__lr.filter(e => e[0] && e[0].userData.lr3).length];")
    if r[2] and r[3]: break
    time.sleep(2)
print('chargé', r, flush=True)
def hour(n): return "W.P.nightStart = 1; W.creatorSetHour(8.3);" if n else "W.P.nightStart = false; W.creatorSetHour(13);"
def cam_subj(i, dist, side, height, fov): return "(() => { const h = T.peds[%d].mesh, fx = Math.sin(h.rotation.y), fz = Math.cos(h.rotation.y); return { p: [h.position.x + fx * %f + fz * %f, h.position.y + %f, h.position.z + fz * %f - fx * %f], t: [h.position.x, h.position.y + %f - 0.15, h.position.z], fov: %f }; })()" % (i, dist, side, height, dist, side, height, fov)
LIEUX = [
    ('enfant', 9, 0, [('conduite', None), ('main', cam_subj(9, 5.2, 1.3, 1.5, 40)), ('trottoir', cam_subj(9, 11.0, 0.4, 1.9, 44))]),
    ('bebe', 5, 0, [('bebe', cam_subj(5, 4.0, 0.9, 1.65, 38)), ('trottoir', cam_subj(5, 10.0, -0.5, 1.9, 44))]),
    ('nuit', 33, 1, [('verre', cam_subj(33, 4.0, -0.9, 1.65, 38)), ('trottoir', cam_subj(33, 10.0, 0.5, 1.9, 44))]),
]
for lieu, subj, night, cams in LIEUX:
    # la voiture se pose 24 m derrière le passant, dans son sens de marche, sur la chaussée la plus proche
    print(lieu, ev("""const T = __T(), W = __W(), c0 = W.G.car, h = T.peds[%d].mesh; %s const fx = Math.sin(h.rotation.y), fz = Math.cos(h.rotation.y); const ax = Math.abs(fx) > Math.abs(fz); const rx = ax ? h.position.x - Math.sign(fx) * 24 : Math.round((h.position.x + 392) / 56) * 56 - 392, rz = ax ? Math.round((h.position.z + 392) / 56) * 56 - 392 : h.position.z - Math.sign(fz) * 24;
window.__camK = null; window.__tp(rx, rz, ax ? (fx > 0 ? Math.PI / 2 : -Math.PI / 2) : (fz > 0 ? 0 : Math.PI)); await window.__step(14); return [Math.round(rx), Math.round(rz), Math.round(h.position.x), Math.round(h.position.z), h.visible, !!h.userData.lr3, window.__lr.filter(e => e[0] && e[0].userData.lr3).length];""" % (subj, hour(night))), flush=True)
    for et in ('avant', 'apres'):
        if et == 'apres':
            print('  habillés', ev("""const T = __T(), L = T.LR3, h0 = T.peds[%d].mesh; L.im = window.__im; let n = 0, ko = 0; for (const [h, i, t] of window.__lr) { if (!h || !h.userData || h.userData.lr3) continue; const dx = h.position.x - h0.position.x, dz = h.position.z - h0.position.z; if (dx * dx + dz * dz > 45 * 45) continue; try { if (T.lr3Dress(h, T.lr3Key(h, i, t), t)) n++; else ko++; } catch (e) { ko++; } } return [n, ko];""" % subj), flush=True)
        for nm, cam in cams:
            r = ev("const T = __T(), W = __W(); window.__camK = %s; await window.__step(1); T.rf(); const h = T.peds[%d].mesh; return [h.visible, h.userData.lr3 || 0];" % (("(() => { const c = %s; return () => c; })()" % cam) if cam else "null", subj)); shot('%s_%s_%s' % (lieu, nm, et)); print('  ', lieu, nm, et, r, flush=True)
    ev("const T = __T(); T.LR3.im = null; window.__camK = null; return 1;")
ev("const T = __T(), W = __W(); T.LR3.im = window.__im; W.P.nightStart = false; W.creatorSetHour(13); window.__camK = null; window.__tp(0, 0, 0); await window.__step(3); return 1;")
