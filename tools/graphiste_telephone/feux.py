#!/usr/bin/env python3
# • Graphiste · feux tricolores sur téléphone : même image figée, disques allégés (8 et 10 côtés) puis d'origine (16 et 18)
import sys, json, urllib.request, urllib.parse, os
P = sys.argv[1]; D = '/home/user/t/w11/feux/'; os.makedirs(D, exist_ok=True)
def ev(js, t=600):
    d = json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval" % P, data=js.encode()), timeout=t).read().decode())
    if 'err' in d: raise RuntimeError(d['err'][:900])
    return d.get('ok')
def shot(name): urllib.request.urlopen("http://localhost:%s/shot?path=%s&q=96" % (P, urllib.parse.quote(D + name + '.jpg')), timeout=120).read()
HUD = "if (!document.getElementById('gfxHide')) { const st = document.createElement('style'); st.id = 'gfxHide'; st.textContent = 'body > *:not(#game):not(script):not(style){visibility:hidden !important}'; document.head.appendChild(st); }"
print(ev("const T = __T(), TL = T.TL, r = T.renderer; %s if (window.__pr0 === undefined) window.__pr0 = r.getPixelRatio(); r.setPixelRatio(1); window.__tl = { a: [TL.inst.geometry, TL.halo.geometry], b: [new THREE.CircleGeometry(0.16, 16), new THREE.CircleGeometry(0.4, 18)] }; return { lentille: TL.inst.geometry.index.count / 3, halo: TL.halo.geometry.index.count / 3, n: [TL.inst.count, TL.halo.count], PHONE: T.PHONE };" % HUD), flush=True)
CNT = "const count = () => { r.info.autoReset = false; r.info.reset(); T.rf(); const o = [r.info.render.calls, r.info.render.triangles]; r.info.autoReset = true; return o; };"
for name, tp, hh, cam in (('carrefour_jour', '0, 34, 0', 13, None), ('carrefour_nuit', '0, 34, 0', 0, None), ('pres_nuit', '0, 44, 0', 0, 1), ('avenue_jour', '0, 0, 0', 13, None)):
    ev("const T = __T(), W = __W(); %s window.__camK = null; window.__hold = true; window.__tp(%s); await window.__step(10); return 1;" % ("W.P.nightStart = false; W.creatorSetHour(13);" if hh else "W.P.nightStart = 1; W.creatorSetHour(8.3);", tp))
    if cam: ev("const T = __T(), TL = T.TL, m = new THREE.Matrix4(), v = new THREE.Vector3(), c = T.camera.position; let best = null; for (let i = 0; i < TL.inst.count; i++) { TL.inst.getMatrixAt(i, m); v.setFromMatrixPosition(m); const d = v.distanceTo(c); if (d > 6 && d < 40 && v.z > c.z + 4 && (!best || d < best[0])) best = [d, v.x, v.y, v.z]; } window.__camK = () => ({ p: [best[1] - 1.5, best[2] - 0.6, best[3] - 9], t: [best[1], best[2], best[3]], fov: 30 }); await window.__step(1); return best;")
    a = ev("const T = __T(), r = T.renderer; %s return count();" % CNT); shot(name + '_allege')
    b = ev("const T = __T(), r = T.renderer, TL = T.TL; %s TL.inst.geometry = window.__tl.b[0]; TL.halo.geometry = window.__tl.b[1]; return count();" % CNT); shot(name + '_origine')
    ev("const T = __T(), TL = T.TL; TL.inst.geometry = window.__tl.a[0]; TL.halo.geometry = window.__tl.a[1]; T.rf(); return 1;"); print(name, 'allégé', a, 'origine', b, 'gain', b[1] - a[1], flush=True)
ev("const T = __T(), W = __W(); T.renderer.setPixelRatio(window.__pr0); window.__camK = null; W.P.nightStart = false; W.creatorSetHour(13); window.__tp(0, 0, 0); await window.__step(3); return 1;")
