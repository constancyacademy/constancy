import json, urllib.request, urllib.parse, sys
P='8791'; D='/home/user/t/w12/roll/'
def ev(js, t=300):
    d = json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval" % P, data=js.encode()), timeout=t).read().decode())
    if 'err' in d: raise RuntimeError(d['err'][:900])
    return d.get('ok')
def shot(n): urllib.request.urlopen("http://localhost:%s/shot?path=%s&q=90" % (P, urllib.parse.quote(D + n + '.jpg')), timeout=120).read()
HUD = "if (!document.getElementById('gfxHide')) { const st = document.createElement('style'); st.id = 'gfxHide'; st.textContent = 'body > *:not(#game):not(script):not(style){visibility:hidden !important}'; document.head.appendChild(st); }"
I = ev("const T = __T(); const want = (sys => { for (const k of sys) { const i = T.peds.findIndex(p => p.mesh.userData.lr3 === k && !p.kid && !p.baby && !p.lead && !p.mesh.userData.hold && p.mesh.userData.clipSet && p.mesh.userData.clipSet.Roll); if (i >= 0) return i; } return 0; })(%s); return want;" % json.dumps(sys.argv[1].split(',')))
print('passant', I)
print(ev("""const T = __T(), W = __W(), h = T.peds[%d].mesh; %s W.P.nightStart = false; W.creatorSetHour(13); window.__hold = true;
const fx = Math.sin(h.rotation.y), fz = Math.cos(h.rotation.y), ax = Math.abs(fx) > Math.abs(fz);
const rx = ax ? h.position.x - Math.sign(fx) * 24 : Math.round((h.position.x + 392) / 56) * 56 - 392, rz = ax ? Math.round((h.position.z + 392) / 56) * 56 - 392 : h.position.z - Math.sign(fz) * 24;
window.__camK = null; window.__tp(rx, rz, ax ? (fx > 0 ? Math.PI / 2 : -Math.PI / 2) : (fz > 0 ? 0 : Math.PI)); await window.__step(20);
return [Math.round(h.position.x), Math.round(h.position.z), h.visible, String(h.userData.lr3), !!(h.userData.clipSet && h.userData.clipSet.Roll), T.gstCan(h)];""" % (I, HUD)))
r = ev("""const T = __T(), W = __W(), h = T.peds[%d].mesh, c = W.G.car; const fx = Math.sin(c.h), fz = Math.cos(c.h);
const p0 = [h.position.x, h.position.y, h.position.z]; const lx = fz, lz = -fx;
const cam = { p: [p0[0] + lx * 1.8 + fx * 6.5, p0[1] + 1.5, p0[2] + lz * 1.8 + fz * 6.5], t: [p0[0] + lx * 1.8, p0[1] + 0.8, p0[2] + lz * 1.8], fov: 46 };
window.__camK = () => cam; await window.__step(1); T.rf();
window.__R = T.gstStart(h, false, 1, 1.2, fx, fz); return [window.__R.st, window.__R.roll, h.userData.clip, window.__R.D];""" % I)
print('start', r); shot('f00')
for k in range(1, 13):
    r = ev("const T = __T(), h = T.peds[%d].mesh; await window.__step(1); T.rf(); const R = h.userData.gstR; return [R ? R.st : '-', h.userData.clip, +h.position.y.toFixed(2), h.userData.act ? +h.userData.act.time.toFixed(2) : -1];" % I)
    shot('f%02d' % k); print(k, r)
print(urllib.request.urlopen("http://localhost:%s/errs" % P, timeout=30).read().decode()[:300])
