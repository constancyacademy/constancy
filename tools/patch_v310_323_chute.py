#!/usr/bin/env python3
# V310.323 · Deux-roues : sur un choc de face à plus de 50 km/h, le pilote et la moto chutent ensemble (Thomas, 23.12.2026 17h36 : « c'est pas du tout réaliste »)
#   Le pilote part en roulade et se relève en moins de 3 s, la moto se couche et glisse. On la relève en remontant dessus. À moins de 50 km/h ou de biais : comme avant.
# usage : python3 tools/patch_v310_323_chute.py index.html   (après patch_v310_322_sortie.py et _pilote.py · rejouable · ?chute=0 : comme avant)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "const CHUTE" in s: print("chute : déjà posé"); sys.exit(0)
assert "const PILO" in s, "poser patch_v310_322_pilote.py avant"
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:90]); s = s.replace(a, b)
rep('function gstDust(x, z, n) {', '''/* chute en deux-roues sur un choc de face (?chute=0) : le pilote roule de côté, la machine se couche et glisse */
const CHUTE = { on: !/[?&]chute=0/.test(location.search), r: null, t: 0, sd: 1 };
function chuteGo(sp) { const c = G.car, h = c.h, mesh = carMesh, x = c.x, z = c.z; if (!CHUTE.on || !GST.saut || !gstCan(meMesh) || G.onFoot || G.mode !== "play" || G.entering || G.saut || G.inside || DK.onDeck || (DREAM && DREAM.on) || isWater(x, z) || c.air > 0.3) return false;
  G.wantExit = false; c.v = 0; c.air = 0; c.air0 = null; if (c.jy != null) c.jy = GH(x, z); toggleCar(); if (!G.onFoot) return false; const me = G.me, r = rentals.find(q => q.mesh === mesh), sd = Math.random() < 0.5 ? 1 : -1, v = Math.min(9.5, sp * 0.45);
  const o = { x: x - Math.sin(h) * 0.6 + Math.cos(h) * 1.1 * sd, z: z - Math.cos(h) * 0.6 - Math.sin(h) * 1.1 * sd, _lx: x, _lz: z }; collide(o, 0.4, true); me.x = me._lx = o.x; me.z = me._lz = o.z; me.v = 0; me.jy = 0; me.vy = 0;
  const a0 = h + 0.85 * sd; me.h = a0; const n = v < 7.5 ? 1 : 2; G.saut = { t: 0, v, h: a0 - 0.5, n, k: 1, st: "roule", a: a0, x: me.x, z: me.z, ts: 1.12 + v * 0.03 }; meMesh.visible = true; const a = gstOne(meMesh, G.saut.ts, 0.05); if (a) a.time = 0.1;
  if (r) { CHUTE.r = r; CHUTE.t = 0; CHUTE.sd = -sd; CHUTE.v = Math.min(5, sp * 0.2); CHUTE.a = h - 0.7 * sd; CHUTE.y = mesh.position.y - GH(x, z); } gstDust(x, z, PHONE ? 5 : 12); try { crash(0.45); } catch (e) {} try { shakeAdd(0.35); } catch (e) {} try { navigator.vibrate && navigator.vibrate([25, 30, 40]); } catch (e) {} try { stat("chute-deux-roues"); } catch (e) {} return true; }
function chuteTick(dt) { const r = CHUTE.r, m = r.mesh; if (!m || m === carMesh || !rentals.includes(r)) { CHUTE.r = null; return; } CHUTE.t += dt; const u = Math.min(1, CHUTE.t / 0.42), e = u * u, b = CHUTE.t > 0.42 ? Math.max(0, 1 - (CHUTE.t - 0.42) / 0.3) : 0;
  if (CHUTE.v > 0) { CHUTE.v = Math.max(0, CHUTE.v - 7 * dt); const o = CHUTE.o || (CHUTE.o = {}); o.x = r.x + Math.sin(CHUTE.a) * CHUTE.v * dt; o.z = r.z + Math.cos(CHUTE.a) * CHUTE.v * dt; o._lx = r.x; o._lz = r.z; collide(o, 0.8, true); if (!isWater(o.x, o.z)) { r.x = o.x; r.z = o.z; } r.h += CHUTE.sd * CHUTE.v * 0.22 * dt; }
  m.rotation.order = "YXZ"; m.rotation.set(0, r.h, CHUTE.sd * (1.38 * e - 0.1 * Math.sin(b * Math.PI) * b)); m.position.set(r.x, GH(r.x, r.z) + CHUTE.y * (1 - e) + 0.2 * e, r.z); if (CHUTE.t > 1.2 && CHUTE.v <= 0) CHUTE.r = null; }
function gstDust(x, z, n) {''')
rep('  DK.onDeck = DK.ready && c.jy != null && c.jy > 0.45 &&', '''  if (two && _hit && sp > 14 && ((c.x - wx0) * Math.sin(c.vh) + (c.z - wz0) * Math.cos(c.vh)) * Math.sign(c.v || 1) < sp * dt * 0.35 && chuteGo(sp)) return; /* choc de face en deux-roues */
  DK.onDeck = DK.ready && c.jy != null && c.jy > 0.45 &&''')
rep('gstCoast(dt); if (GST.ped', 'gstCoast(dt); if (CHUTE.r) chuteTick(dt); if (GST.ped')
open(p, "w", encoding="utf-8").write(s); print("chute posée", len(s))
