#!/usr/bin/env python3
# V310.296 · tonneaux (jeux de référence) : un choc très violent (≥ ~90 km/h) peut faire partir la voiture du joueur en tonneau
#  · une rotation complète sur le côté avec un saut, la voiture retombe sur ses roues, le joueur reprend la main
#  · jamais en vue intérieure, jamais à moto, jamais à l'arrêt · ?roll=1 : tonneau à chaque gros choc (tests)
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        raise SystemExit("compte %d au lieu de %d pour : %s" % (c, n, a[:90]))
    s = s.replace(a, b)

JS = r'''/* V310.296 : tonneaux */
const ROLL = { on: false, t: 0, dur: 1.35, sd: 1, n: 1, hc: 0.7, lift: 1.2, force: /[?&]roll=1/.test(location.search), cnt: 0 }; window.__ROLL = ROLL;
function rollStart(k) { if (ROLL.on || G.fpv || G.onFoot || G.inside || !carMesh || !G.ride || G.ride.kind !== "own" || (typeof DREAM !== "undefined" && DREAM.on)) return false; if (k < 0.75 || (!ROLL.force && Math.random() > 0.45)) return false;
  let hc = 0.7; try { const bb = new THREE.Box3().setFromObject(carMesh); hc = clamp((bb.max.y - bb.min.y) * 0.45, 0.5, 1.1); } catch (e) {}
  Object.assign(ROLL, { on: true, t: 0, sd: Math.random() < 0.5 ? -1 : 1, n: k > 0.92 ? 2 : 1, hc, lift: k > 0.92 ? 1.7 : 1.15, dur: k > 0.92 ? 1.6 : 1.3 }); ROLL.cnt++; G.car.v = 0; try { stat("tonneau"); } catch (e) {} return true; }
function rollTick(c, dt) { ROLL.t += dt; const u = Math.min(1, ROLL.t / ROLL.dur), e = u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2, r = ROLL.sd * Math.PI * 2 * ROLL.n * e;
  c.v = 0; const Lx = ROLL.hc * Math.sin(r), y = ROLL.hc * (1 - Math.cos(r)) + ROLL.lift * Math.sin(Math.PI * u) + 0.3 * Math.abs(Math.sin(r)), ch = Math.cos(c.h), sh = Math.sin(c.h);
  carMesh.rotation.order = "YXZ"; carMesh.position.set(c.x + ch * Lx, (c.jy || 0) + y, c.z - sh * Lx); carMesh.rotation.set(0, c.h, r);
  if (typeof meMesh !== "undefined" && meMesh) meMesh.visible = false;
  if (u >= 1) { ROLL.on = false; carMesh.rotation.z = 0; carMesh.position.set(c.x, c.jy || 0, c.z); try { crash(0.55); } catch (e) {} try { if (typeof thump === "function") thump(0.5); } catch (e) {} try { navigator.vibrate && navigator.vibrate([30, 40, 60]); } catch (e) {}
    try { help(shT("<b>Tonneau !</b> La voiture retombe sur ses roues.", "<b>Rollover!</b> The car lands back on its wheels."), 3); } catch (e) {} } }
'''

rep("/* V310.294 : dégâts visibles + garage qui répare */\n", JS + "/* V310.294 : dégâts visibles + garage qui répare */\n")
# le choc violent lance le tonneau (avant que le choc ne coupe la vitesse dans la suite du calcul)
rep("try { dmgHit(Math.min(1, Math.abs(G.car.v) / 28)); } catch (e) {} },",
    "try { dmgHit(Math.min(1, Math.abs(G.car.v) / 28)); } catch (e) {} try { if (!G.dmgSkip) rollStart(Math.min(1, Math.abs(G.car.v) / 28)); } catch (e) {} },")
# pendant le tonneau, la voiture ne se conduit pas
rep("  const c = G.car, def = carDef(), inp = input();\n  const inTownC", "  const c = G.car, def = carDef(), inp = input();\n  if (ROLL.on) { rollTick(c, Math.min(dt, 0.05)); return; } /* V310.296 */\n  const inTownC")
open(P, "w", encoding="utf-8").write(s)
print("ok 296")
