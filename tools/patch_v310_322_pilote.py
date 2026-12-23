#!/usr/bin/env python3
# V310.322 · Pilote et véhicule ensemble dans les sauts (Thomas, 23.12.2026 17h36 : « la moto, elle part complètement vers le haut, elle rebondit… mais moi, je reste au sol »)
#   1. Deux-roues : le pilote suit la moto (hauteur, montée, descente), debout sur les repose-pieds en l'air, il encaisse à la réception. Conducteur d'une voiture : pareil sur une rampe et en l'air.
#   2. À la réception dans une descente, le véhicule suit la pente au lieu de rebondir.
#   3. La caméra monte avec le saut. On ne descend plus en plein vol : la descente attend la réception.
# usage : python3 tools/patch_v310_322_pilote.py index.html   (rejouable · ?pilote=0 : comme avant)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "const PILO" in s: print("pilote : déjà posé"); sys.exit(0)
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:90]); s = s.replace(a, b)
rep('/* ---- 2. Le joueur saute de la voiture en marche ---- */', '''/* pilote et véhicule ensemble dans les sauts (?pilote=0) · PILO.k : 0 posé, 1 en l'air · PILO.b : jambes qui plient à la réception · PILO.c : la caméra suit le saut */
const PILO = { on: !/[?&]pilote=0/.test(location.search), k: 0, b: 0, c: 0, p: 0 };
/* ---- 2. Le joueur saute de la voiture en marche ---- */''')
# réception : le véhicule garde la pente du sol
rep('if (c.air > 0.4) landJump(d, c.air); c.jy = gnd; c.jv = 0; c.air = 0; c.air0 = null; }',
    'if (PILO.on && c.air > 0.25) { PILO.b = Math.min(1, -c.jv / 14); if (two) gstDust(c.x, c.z, PHONE ? 4 : 9); } if (c.air > 0.4) landJump(d, c.air); c.jy = gnd; c.jv = PILO.on && c.pg != null ? clamp((gnd - c.pg) / Math.max(dt, 0.004), -14, 0) : 0; c.air = 0; c.air0 = null; }')
# inclinaison de la moto adoucie, et mesure du vol
rep('  c.pg = gnd;\n', '''  c.pg = gnd; if (PILO.on) { const fly = c.air > 0.12 ? 1 : 0; PILO.k += (fly - PILO.k) * Math.min(1, dt * 7); PILO.b = Math.max(0, PILO.b - dt * 3.2); PILO.c += ((c.air > 0 || rh > 0 ? c.jy - gh : 0) - PILO.c) * Math.min(1, dt * 10); if (two) { PILO.p += (pitch - PILO.p) * Math.min(1, dt * 12); pitch = PILO.p; } }
''')
# conducteur d'une voiture, sur une rampe ou en l'air
rep('meMesh.position.set(c.x + ch * sx + sh * sz2, gh + pr.seatY, c.z - sh * sx + ch * sz2); meMesh.rotation.set(carMesh.rotation.x, c.h, 0, "YXZ");',
    '{ const up = PILO.on && (c.jy > gh + 0.03) ? c.jy - gh : 0, a = up ? carMesh.rotation.x : 0, zz = up ? pr.seatY * Math.sin(a) + sz2 * Math.cos(a) : sz2; meMesh.position.set(c.x + ch * sx + sh * zz, gh + up + (up ? pr.seatY * Math.cos(a) - sz2 * Math.sin(a) : pr.seatY), c.z - sh * sx + ch * zz); } meMesh.rotation.set(carMesh.rotation.x, c.h, 0, "YXZ");')
# pilote d'un deux-roues : posé par le code d'avant à partir du sol, puis ramené sur la moto
rep('''      if (k.seat) meMesh.position.y = (G.ride.kind === "moto" ? 0.35 : 0.2) - 0.25;
    }
''', '''      if (k.seat) meMesh.position.y = (G.ride.kind === "moto" ? 0.35 : 0.2) - 0.25 + (PILO.on ? gh : 0);
    }
    if (PILO.on) { const a = carMesh.rotation.x, yo = meMesh.position.y - gh - 0.05 + 0.13 * PILO.k - 0.1 * PILO.b, zo = yo * Math.sin(a) - 0.06 * PILO.k; meMesh.position.set(c.x + Math.sin(c.h) * zo, carMesh.position.y + yo * Math.cos(a), c.z + Math.cos(c.h) * zo); meMesh.rotation.set(a + 0.1 * PILO.k + 0.12 * PILO.b, c.h, meMesh.rotation.z, "YXZ"); }
''')
# caméra
rep('  const k = G.snapCam ? 1 : 1 - Math.exp(-dt * (foot ? 4 : 4.5', '  const cAir = PILO.on && !foot && !G.inside && !onBoat && PILO.c > 0.05 ? PILO.c - 0.05 : 0; cy += cAir;\n  const k = G.snapCam ? 1 : 1 - Math.exp(-dt * (foot ? 4 : 4.5')
rep('(foot ? VF[2] : VC[2]) + gy - (G.camLS || 0) * 2.5', '(foot ? VF[2] : VC[2]) + gy + cAir - (G.camLS || 0) * 2.5')
# pas de descente en plein vol
rep('''    // en roulant : on freine automatiquement puis on descend (plus besoin de s'arrêter soi-même)
''', '''    if (PILO.on && G.car.air > 0.05 && !(RIDES[G.ride.kind] && (RIDES[G.ride.kind].plane || RIDES[G.ride.kind].boat))) { G.wantExit = true; return; }
    // en roulant : on freine automatiquement puis on descend (plus besoin de s'arrêter soi-même)
''')
rep('c.v = 0;\n    // en descendant : la portière', 'c.v = 0; PILO.k = PILO.b = PILO.c = PILO.p = 0;\n    // en descendant : la portière')
open(p, "w", encoding="utf-8").write(s); print("pilote posé", len(s))
