#!/usr/bin/env python3
# • Graphiste · corps de passant allégés : planche finale, même image figée, corps complets remis puis corps allégés (session téléphone avec le branchement, après gain.py)
import sys, json, urllib.request, urllib.parse, os
P = sys.argv[1]; D = '/home/user/t/w11/corps/fin/'; os.makedirs(D, exist_ok=True)
def ev(js, t=600):
    d = json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval" % P, data=js.encode()), timeout=t).read().decode())
    if 'err' in d: raise RuntimeError(d['err'][:900])
    return d.get('ok')
def shot(name): urllib.request.urlopen("http://localhost:%s/shot?path=%s&q=95" % (P, urllib.parse.quote(D + name + '.jpg')), timeout=120).read()
HUD = "if (!document.getElementById('gfxHide')) { const st = document.createElement('style'); st.id = 'gfxHide'; st.textContent = 'body > *:not(#game):not(script):not(style){visibility:hidden !important}'; document.head.appendChild(st); }"
SWAP = """const nm = { m: {}, f: {} }; for (const k of ['m', 'f']) for (const n in T.HQ.tel[k]) nm[k][n] = T.HQ.tel[k][n].attributes.position.count;
const L = []; T.scene.traverse(o => { if (!o.isSkinnedMesh || o.skeleton.bones.length !== 25) return; const c = o.geometry.attributes.position.count; for (const k of ['m', 'f']) if (nm[k][o.name] === c) L.push([o, o.geometry, window.__full[k][o.name]]); }); window.__L = L;
const count = () => { r.info.autoReset = false; r.info.reset(); T.rf(); const o = [r.info.render.calls, r.info.render.triangles]; r.info.autoReset = true; return o; };"""
ev("const T = __T(), W = __W(), r = T.renderer; %s W.P.nightStart = false; W.creatorSetHour(13); if (window.__pr0 === undefined) window.__pr0 = r.getPixelRatio(); r.setPixelRatio(1); return 1;" % HUD)
def pair(name):
    a = ev("const T = __T(), r = T.renderer; %s const a = count(); return a;" % SWAP); shot(name + '_allege')
    b = ev("const T = __T(), r = T.renderer; const count = () => { r.info.autoReset = false; r.info.reset(); T.rf(); const o = [r.info.render.calls, r.info.render.triangles]; r.info.autoReset = true; return o; }; for (const [o, g, f] of window.__L) o.geometry = f; return count();"); shot(name + '_complet')
    ev("const T = __T(); for (const [o, g] of window.__L) o.geometry = g; T.rf(); return 1;"); print(name, 'allégé', a, 'complet', b, flush=True)
for name, tp in (('avenue', '0, 0, 0'), ('sud', '0, 112, 3.1416')):
    ev("const T = __T(); window.__camK = null; window.__hold = true; window.__tp(%s); await window.__step(10); return 1;" % tp); pair('large_' + name)
sexes = ev("const T = __T(); return T.peds.map((p, i) => { let n = ''; p.mesh.traverse(o => { if (o.isSkinnedMesh && o.skeleton.bones.length === 25 && /uper/.test(o.name)) n = o.name; }); return [i, n, !!p.mesh.userData.kid]; }).filter(x => x[1] && !x[2]);")
m = [x[0] for x in sexes if 'Male' in x[1]][:3]; f = [x[0] for x in sexes if 'Female' in x[1]][:3]
for tag, i in [('h1', m[0]), ('f1', f[0]), ('h2', m[1]), ('f2', f[1]), ('h3', m[2]), ('f3', f[2])]:
    r = ev("""const T = __T(), W = __W(), c0 = W.G.car, p = T.peds[%d], h = p.mesh; let fx = Math.sin(h.rotation.y), fz = Math.cos(h.rotation.y); c0.x = c0._lx = h.position.x + fx * 20 + fz * 6; c0.z = c0._lz = h.position.z + fz * 20 - fx * 6; c0.h = 0; c0.v = 0; window.__camK = null; window.__hold = true; await window.__step(4);
fx = Math.sin(h.rotation.y); fz = Math.cos(h.rotation.y); const y0 = h.position.y, C = [h.position.x + fx * 5.4 + fz * 0.3, y0 + 1.6, h.position.z + fz * 5.4 - fx * 0.3]; window.__camK = () => ({ p: C, t: [h.position.x, y0 + 1.12, h.position.z], fov: 36 }); await window.__step(1); return [h.visible, h.userData.clip];""" % i)
    pair('pres_' + tag); print(tag, i, r, flush=True)
ev("const T = __T(); T.renderer.setPixelRatio(window.__pr0); window.__camK = null; window.__tp(0, 0, 0); await window.__step(3); return 1;")
