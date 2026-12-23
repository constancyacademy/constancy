#!/usr/bin/env python3
# • Graphiste · corps de passant allégés : gain mesuré sur la MÊME image figée (corps allégés, puis corps complets remis sur les mêmes passants)
# usage : gain.py PORT   (session téléphone avec le branchement)
import sys, json, urllib.request
P = sys.argv[1]
def ev(js, t=600):
    d = json.loads(urllib.request.urlopen(urllib.request.Request("http://localhost:%s/eval" % P, data=js.encode()), timeout=t).read().decode())
    if 'err' in d: raise RuntimeError(d['err'][:900])
    return d.get('ok')
print(ev("""const T = __T(), HQ = T.HQ, FG = /^(index|middle|pinky|ring|thumb)_/;
const fullSet = k => { const set = {}; HQ[k].scene.traverse(o => { if (!o.isSkinnedMesh) return; const B = o.skeleton.bones, keep = [], map = new Array(B.length).fill(-1); B.forEach((b, i) => { if (!FG.test(b.name)) { map[i] = keep.length; keep.push(i); } }); B.forEach((b, i) => { if (map[i] >= 0) return; let q = b.parent; while (q && FG.test(q.name)) q = q.parent; const pi = B.indexOf(q); map[i] = pi >= 0 ? map[pi] : 0; });
  const g = o.geometry.clone(), si = g.attributes.skinIndex; for (let v = 0; v < si.array.length; v++) si.array[v] = map[si.array[v]]; si.needsUpdate = true; set[o.name] = g; }); return set; };
window.__full = { m: fullSet('m'), f: fullSet('f') }; const t = HQ.tel || {};
return { tel: Object.keys(t).map(k => t[k] ? Object.keys(t[k]).map(n => n + ':' + t[k][n].index.count / 3) : null), complet: Object.keys(window.__full.m).map(n => n + ':' + window.__full.m[n].index.count / 3) };"""), flush=True)
for name, tp, h in (('avenue, jour', '0, 0, 0', 13), ('centre vers le sud, jour', '0, 112, 3.1416', 13), ('maisons, jour', '-224, 224, 0', 13), ('est, jour', '280, 0, 0', 13), ('avenue, nuit', '0, 0, 0', 0)):
    r = ev("""const T = __T(), W = __W(), r = T.renderer; %s window.__camK = null; window.__hold = true; window.__tp(%s); await window.__step(10);
const tm = T.HQ.tel.m, tf = T.HQ.tel.f, nm = { m: {}, f: {} }; for (const k of ['m', 'f']) for (const n in T.HQ.tel[k]) nm[k][n] = T.HQ.tel[k][n].attributes.position.count;
const L = []; T.scene.traverse(o => { if (!o.isSkinnedMesh || o.skeleton.bones.length !== 25) return; const c = o.geometry.attributes.position.count; for (const k of ['m', 'f']) if (nm[k][o.name] === c) L.push([o, o.geometry, window.__full[k][o.name]]); });
const count = () => { r.info.autoReset = false; r.info.reset(); T.rf(); const o = [r.info.render.calls, r.info.render.triangles]; r.info.autoReset = true; return o; };
let vus = 0; const a = count(); for (const [o, g, f] of L) o.geometry = f; const b = count(); for (const [o, g] of L) o.geometry = g; const a2 = count();
return { pieces: L.length, allege: a, complet: b, allege2: a2 };""" % ("W.P.nightStart = false; W.creatorSetHour(13);" if h else "W.P.nightStart = 1; W.creatorSetHour(8.3);", tp))
    print('%-26s pièces échangées %d · corps complets : %d dessins, %d triangles · corps allégés : %d dessins, %d triangles · gain %d triangles (%.1f %%)' % (name, r['pieces'], r['complet'][0], r['complet'][1], r['allege'][0], r['allege'][1], r['complet'][1] - r['allege'][1], 100 * (r['complet'][1] - r['allege'][1]) / r['complet'][1]), r['allege2'], flush=True)
ev("const T = __T(), W = __W(); W.P.nightStart = false; W.creatorSetHour(13); window.__tp(0, 0, 0); await window.__step(3); return 1;")
