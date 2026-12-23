#!/usr/bin/env python3
# • Graphiste · corps de passant allégé : MÊME passant, même pose, même image, corps complet puis corps allégés (échange de géométrie à l'arrêt)
# usage : corpsab.py PORT [niveaux]   (session aux corps complets)
import sys, json, urllib.request, urllib.parse
P = sys.argv[1]; LV = (sys.argv[2] if len(sys.argv) > 2 else '2000,3200,5000').split(','); VUES = sys.argv[3].split(',') if len(sys.argv) > 3 else None; D = '/home/user/t/w11/corps/ab/'
import os; os.makedirs(D, exist_ok=True)
def ev(js, t=600):
    d = json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval" % P, data=js.encode()), timeout=t).read().decode())
    if 'err' in d: raise RuntimeError(d['err'][:900])
    return d.get('ok')
def shot(name): urllib.request.urlopen("http://localhost:%s/shot?path=%s&q=95" % (P, urllib.parse.quote(D + name + '.jpg')), timeout=120).read()
HUD = "if (!document.getElementById('gfxHide')) { const st = document.createElement('style'); st.id = 'gfxHide'; st.textContent = 'body > *:not(#game):not(script):not(style){visibility:hidden !important}'; document.head.appendChild(st); }"
print(ev("""const T = __T(), W = __W(), r = T.renderer, HQ = T.HQ; %s W.P.nightStart = false; W.creatorSetHour(13); window.__camK = null; window.__hold = true; window.__tp(0, 0, 0); await window.__step(8);
if (window.__pr0 === undefined) window.__pr0 = r.getPixelRatio(); r.setPixelRatio(1);
const L = new THREE.GLTFLoader(), ld = u => new Promise((ok, ko) => L.load(u, ok, undefined, ko)), FG = /^(index|middle|pinky|ring|thumb)_/;
const big = sc => { let o = null; sc.traverse(q => { if ((q.isSkinnedMesh || q.isMesh) && q.geometry.attributes.skinIndex && (!o || q.geometry.attributes.position.count > o.geometry.attributes.position.count)) o = q; }); return o; };
const mapOf = sc => { const o = big(sc), B = o.skeleton.bones, keep = [], map = new Array(B.length).fill(-1); B.forEach((b, i) => { if (!FG.test(b.name)) { map[i] = keep.length; keep.push(i); } }); B.forEach((b, i) => { if (map[i] >= 0) return; let q = b.parent; while (q && FG.test(q.name)) q = q.parent; const pi = B.indexOf(q); map[i] = pi >= 0 ? map[pi] : 0; }); return [map, B.length, keep.length]; };
window.__geoL = { m: {}, f: {} }; const out = {};
for (const k of ['m', 'f']) { const [map, nb, nk] = mapOf(HQ[k].scene); out[k] = [nb, nk];
  for (const n of %s) { const gl = await ld('/w11/corps/h' + k + '_geo' + n + '.json'), set = {}; let tot = 0; gl.scene.traverse(q => { if (!q.isMesh || !q.geometry.attributes.skinIndex) return; const g = q.geometry.clone(), si = g.attributes.skinIndex; for (let v = 0; v < si.array.length; v++) si.array[v] = map[si.array[v]]; si.needsUpdate = true; g.computeBoundingSphere(); g.boundingSphere.radius *= 2.2; set[g.index.count > 6000 ? '__corps' : q.name] = g; tot += g.index.count / 3; }); window.__geoL[k][n] = set; out[k].push([n, Object.keys(set).join('+'), tot]); } }
return out;""" % (HUD, json.dumps(LV))), flush=True)
sexes = ev("const T = __T(); return T.peds.map((p, i) => { let n = ''; p.mesh.traverse(o => { if (o.isSkinnedMesh && o.geometry.index && o.geometry.index.count > 9000) n = o.name; }); return [i, n, !!p.mesh.userData.kid]; }).filter(x => x[1] && !x[2]);")
m = [x[0] for x in sexes if 'Male' in x[1]][:2]; f = [x[0] for x in sexes if 'Female' in x[1]][:2]
for tag, i, k in [('h1', m[0], 'm'), ('f1', f[0], 'f'), ('h2', m[1], 'm'), ('f2', f[1], 'f')]:
    for nm, dist, side, dy, ty, fov in (('pres', 4.6, 0.3, 1.45, 0.92, 36), ('buste', 2.3, 0.2, 1.6, 1.42, 34), ('rue', 9.0, 0.6, 1.6, 0.95, 40), ('visage', 1.9, 0.25, -0.02, -0.05, 20)):
        if VUES and nm not in VUES: continue
        r = ev("""const T = __T(), W = __W(), c0 = W.G.car, p = T.peds[%d], h = p.mesh; let fx = Math.sin(h.rotation.y), fz = Math.cos(h.rotation.y); c0.x = c0._lx = h.position.x + fx * 20 + fz * 6; c0.z = c0._lz = h.position.z + fz * 20 - fx * 6; c0.h = 0; c0.v = 0; window.__camK = null; window.__hold = true; await window.__step(4);
fx = Math.sin(h.rotation.y); fz = Math.cos(h.rotation.y); let hb = null; h.traverse(o => { if (o.isBone && o.name === 'Head' && !hb) hb = o; }); const hp = new THREE.Vector3(); if (hb) hb.getWorldPosition(hp); const y0 = %s ? hp.y : h.position.y, C = [h.position.x + fx * %f + fz * %f, y0 + %f, h.position.z + fz * %f - fx * %f]; window.__camK = () => ({ p: C, t: [h.position.x, y0 + %f, h.position.z], fov: %f }); await window.__step(1);
let b = null; const L = []; h.traverse(o => { if (!o.isSkinnedMesh || !o.geometry.index) return; if (o.geometry.index.count > 9000) { b = o; L.push([o, o.geometry, '__corps']); } else if (o.name === 'Eyes' || o.name === 'Eyebrows') L.push([o, o.geometry, o.name]); }); window.__ab = { L }; T.rf(); return [h.visible, h.userData.clip, b.name, b.geometry.index.count / 3, +y0.toFixed(2)];""" % (i, 'true' if nm == 'visage' else 'false', dist, side, dy, dist, side, ty, fov))
        shot('%s_%s_complet' % (tag, nm))
        for n in LV:
            ev("const T = __T(), a = window.__ab, S = window.__geoL['%s']['%s']; for (const [o, g0, nm] of a.L) o.geometry = S[nm] || g0; T.rf(); return 1;" % (k, n)); shot('%s_%s_%s' % (tag, nm, n))
        ev("const T = __T(), a = window.__ab; for (const [o, g0] of a.L) o.geometry = g0; T.rf(); return 1;")
        print(tag, nm, i, r, flush=True)
ev("const T = __T(); T.renderer.setPixelRatio(window.__pr0); window.__camK = null; window.__tp(0, 0, 0); await window.__step(3); return 1;")
