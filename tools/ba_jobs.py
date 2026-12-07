# Plans de la bande-annonce horizontale V2 (7/12) : un job par plan pour tools/capd_h.js (60 i/s, 116 images = 1 mesure + 4 de transition + marge)
import json, sys, os
S = sys.argv[1]; OUT = S + "/out"; only = sys.argv[2:] 
EACH = "(() => { if (!window.__camK && window.__CAMF) window.__camK = () => window.__CAMF((performance.now() - window.__T0) / 1000); if (window.__hideMk) window.__hideMk(); })()"
def H(h, at=None, car=False, rain=False):
    r = "const W = window.__W(); W.creatorSetHour(%s); W.applySky(W.hourNow());" % h
    if not rain: r += " W.G.wxForce = 0; window.__wx = 0; try { document.getElementById('crSun') && document.getElementById('crSun').click(); } catch (e) {} try { const C = window.__CAP(); if (C.CY.on && C.CY.grp) { C.CY.on = false; C.CY.grp.visible = false; } } catch (e) {}"
    if at: r += " try { const c = W.G.car; c.x = %s; c.z = %s; c.v = 0; W.G.onFoot = false; if (W.carMesh) { W.carMesh.position.x = c.x; W.carMesh.position.z = c.z; } } catch (e) {}" % (at[0], at[1])
    r += " try { if (W.carMesh) W.carMesh.visible = %s; W.G.mission = null; } catch (e) {}" % ("true" if car else "false")
    r += " try { Object.values(W.beacons || {}).forEach(b => { try { if (b && b.isObject3D) b.visible = false; else if (b && b.mesh) b.mesh.visible = false; } catch (e) {} }); if (W.ownMark) W.ownMark.visible = false; if (W.destBeacon) W.destBeacon.visible = false; if (W.meMesh) W.meMesh.visible = false; } catch (e) {} window.__hideMk = () => { try { const W = window.__W(); if (W.ownMark) W.ownMark.visible = false; if (W.destBeacon) W.destBeacon.visible = false; if (W.meMesh) W.meMesh.visible = false; Object.values(W.beacons || {}).forEach(b => { try { if (b && b.isObject3D) b.visible = false; else if (b && b.mesh) b.mesh.visible = false; } catch (e) {} }); } catch (e) {} };"
    return r
J = {}
J["s01_portique"] = dict(wait=4000, setup="""(() => { %s try { if (W.P.car !== 'nacre') W.setCarW('nacre'); } catch (e) {} const Gt = W.GANTRY, h = Gt.ang + Math.PI; window.__OP = { gx: Gt.pos[0], gy: Gt.pos[1], gz: Gt.pos[2], h, lat: -1.6 };
 window.__opCar = T => { const W = window.__W(), c = W.G.car, O = window.__OP, s = -44 + 22 * T, fx = Math.sin(O.h), fz = Math.cos(O.h), rx = Math.cos(O.h), rz = -Math.sin(O.h); c.x = O.gx + fx * s + rx * O.lat; c.z = O.gz + fz * s + rz * O.lat; c.h = O.h; c.v = 0; c.alt = 0; c.pitch = 0; c.roll = 0; try { if (W.G.crash) W.G.crash = null; } catch (e) {} const m = W.carMesh; if (m) { m.position.x = c.x; m.position.z = c.z; m.rotation.set(0, c.h, 0); } try { Object.values(W.beacons || {}).forEach(b => { try { if (b && b.isObject3D) b.visible = false; else if (b && b.mesh) b.mesh.visible = false; } catch (e) {} }); if (W.ownMark) W.ownMark.visible = false; if (W.destBeacon) W.destBeacon.visible = false; if (W.meMesh) W.meMesh.visible = false; } catch (e) {} return [c.x, c.z]; };
 window.__opCar(0); return [Gt.pos, Gt.ang, W.nightK]; })()""" % H(23, None, True),
 cam="""T => { const p = window.__opCar(T), O = window.__OP, fx = Math.sin(O.h), fz = Math.cos(O.h), rx = Math.cos(O.h), rz = -Math.sin(O.h), b = 7.6 - 0.9 * T, sd = 1.4 * (1 - T / 2), up = 1.4 + 0.35 * T;
 return { p: [p[0] - fx * b + rx * sd, O.gy + up, p[1] - fz * b + rz * sd], t: [p[0] + fx * 8, O.gy + 1.8 + 0.4 * T, p[1] + fz * 8], fov: 60 }; }""")
J["s02_ville"] = dict(wait=2500, setup="(() => { %s return W.nightK; })()" % H(23, (30, -40)),
 cam="T => ({ p: [-300 + 34 * T, 165 - 14 * T, 360 - 46 * T], t: [30 + 10 * T, 25, -40 - 20 * T], fov: 56 })")
J["s03_tornade"] = dict(wait=3500, setup="""(() => { %s const C = window.__CAP(); if (!C.CY.on && !C.CY.grp) C.cyStart(true); C.CY.on = true; C.CY.st = 'go'; C.CY.t = 10; W.G.wxForce = 0.9; return [C.CY.on, !!C.CY.grp]; })()""" % H(20.6, (-330, 150), False, True),
 cam="""T => { const W = window.__W(), g = window.__CAP().CY.grp, tz = 40 + 16 * T, tx = -455; if (g) { g.visible = true; g.position.set(tx, Math.max(0, W.GH(tx, tz)), tz); } return { p: [-300 - 14 * T, 34 + 3 * T, 175 - 6 * T], t: [tx, 42, tz], fov: 64 }; }""")
J["s04_archipel"] = dict(wait=2500, setup="(() => { %s return W.ARCH.C; })()" % H(19.3, (-1300, 330)),
 cam="T => ({ p: [-760 - 70 * T, 260 - 10 * T, 560 - 30 * T], t: [-1420 - 40 * T, 0, 360 - 10 * T], fov: 56 })")
J["s05_campagne"] = dict(wait=2500, setup="(() => { %s return 1; })()" % H(18.4, (-300, -950)),
 cam="T => { const W = window.__W(), x = -90 - 44 * T, z = -800 - 26 * T; return { p: [x, Math.max(W.GH(x, z), 0) + 26, z], t: [x - 240, 6, z - 170], fov: 60 }; }")
J["s06_tropiques"] = dict(wait=2500, setup="(() => { %s return window.__LH().POI.fallAt; })()" % H(19.0, (1080, -2200)),
 cam="T => { const f = window.__LH().POI.fallAt || [1120, -2241, 31]; return { p: [f[0] + 260 - 40 * T, (f[2] || 30) + 210 - 12 * T, f[1] + 240 - 34 * T], t: [f[0] - 40, (f[2] || 30) - 20, f[1] - 40], fov: 54 }; }")
J["s07_lettres"] = dict(wait=2500, setup="(() => { %s return 1; })()" % H(23, (0, -1500)),
 cam="T => ({ p: [-14 + 14 * T, 185 + 4 * T, -1460 - 44 * T], t: [0, 150, -1975], fov: 50 })")
J["s08_parc"] = dict(wait=3000, setup="(() => { %s return window.__W().JW.hub; })()" % H(23, (130, -2600)),
 cam="T => { const h = window.__W().JW.hub; return { p: [h[0] + 260 - 46 * T, 190 - 16 * T, h[1] + 230 - 40 * T], t: [h[0] - 30, 10, h[1] - 40], fov: 58 }; }")
J["s09_rex"] = dict(wait=9000, setup="""(() => { %s const C = window.__CAP(); try { C.rexEscStart(); } catch (e) { return 'ERR ' + e.message; } return C.REX.d && C.REX.d.g ? [C.REX.d.g.position.x, C.REX.d.g.position.z] : 0; })()""" % H(23, (-3, -2520)),
 cam="""T => { const g = window.__CAP().REX.d.g, x = g.position.x, z = g.position.z, a = g.rotation.y, fx = Math.sin(a), fz = Math.cos(a); return { p: [x + fx * (30 - 4 * T) + 14, 52 - 8 * T, z + fz * (30 - 4 * T) + 6], t: [x, 9, z], fov: 58 }; }""")
J["s10_volcan"] = dict(wait=250, setup="""(() => { %s const C = window.__CAP(); const v = C.SAVANE.volc; window.__V = v ? { x: v.x, z: v.z, top: v.top } : { x: -39.6, z: -3332.5, top: 130 }; const ok = C.VOL.on ? (C.VOL.t = 0, C.VOL.lava.forEach(q => q.life = 0), true) : C.volStart(true); return [ok, window.__V]; })()""" % H(23, (-200, -3300)),
 cam="T => { const v = window.__V; return { p: [v.x + 175 - 16 * T, 150 + 4 * T, v.z + 160 - 15 * T], t: [v.x, 150, v.z], fov: 64 }; }")
J["s11_phare"] = dict(wait=2500, setup="(() => { %s return window.__LH().POI.lh; })()" % H(23, (1560, -2420)),
 cam="T => { const L = window.__LH().POI.lh; return { p: [L[0] + 170 - 22 * T, 48 + 4 * T, L[2] + 130 - 18 * T], t: [L[0], L[1] + 18, L[2]], fov: 56 }; }")
J["s12_stade"] = dict(wait=2500, setup="(() => { %s const S = W.STADE; return [S.hx, S.hz]; })()" % H(23, (-161, 960)),
 cam="T => { const S = window.__W().STADE, x = S.hx, z = S.hz; return { p: [x + 130 - 18 * T, 62 - 4 * T, z + 110 - 14 * T], t: [x, 4, z], fov: 58 }; }")
J["s13_bolide"] = dict(wait=3000, pre=24, setup="""(() => { %s try { if (W.P.car !== 'nacre') W.setCarW('nacre'); } catch (e) {} window.__bo = T => { const W = window.__W(), c = W.G.car, z = -420 - 42 * T; c.x = 1.8; c.z = z; c.h = Math.PI; c.v = 0; c.alt = 0; c.pitch = 0; c.roll = 0; try { if (W.G.crash) W.G.crash = null; } catch (e) {} const m = W.carMesh; if (m) { m.position.x = c.x; m.position.z = c.z; m.rotation.set(0, c.h, 0); } try { Object.values(W.beacons || {}).forEach(b => { try { if (b && b.isObject3D) b.visible = false; else if (b && b.mesh) b.mesh.visible = false; } catch (e) {} }); if (W.ownMark) W.ownMark.visible = false; if (W.destBeacon) W.destBeacon.visible = false; if (W.meMesh) W.meMesh.visible = false; } catch (e) {} return [c.x, c.z]; }; window.__bo(0); return 1; })()""" % H(23, None, True),
 cam="""T => { const p = window.__bo(T), W = window.__W(), y = (W.carMesh ? W.carMesh.position.y : 9); return { p: [p[0] - 3.5 + 1.2 * T, y + 0.7 + 0.5 * T, p[1] - 16 + 9 * T], t: [p[0], y + 1.2, p[1] + 4], fov: 62 }; }""")
os.makedirs(S + "/jobs", exist_ok=True)
for k, v in J.items():
    if only and k not in only: continue
    j = {"out": OUT + "/" + k, "name": "f", "n": int(os.environ.get("N", "116")), "pre": 2, "fps": 60, "each": EACH}
    if os.environ.get("SHOT"): j["shot"] = True
    j.update(v); json.dump(j, open(S + "/jobs/%s%s.json" % ("z3" if "tornade" in k else "z25" if "volcan" in k else "z1" if "rex" in k else "", k), "w"))
print(len(J), "plans")
