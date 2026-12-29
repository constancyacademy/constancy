#!/usr/bin/env python3
"""• Développeur · Multijoueur, 27.12.2026 · CHOC2, on reprend la main tout de suite après un choc.
Thomas, 27.12 à 17h53 : « quand on cogne un truc, faut arrêter d'être bloqué pendant 3 000 ans. »
· Tonneau : gardé (même hasard, mêmes vitesses, même départ), mais la voiture finit son tour et retombe sur ses roues en une seconde environ, en roulant encore. Avant : 3 à 8 s sans commandes. Pas deux tonneaux en moins de 6 s.
· Contre un mur, un arbre, un poteau, une voiture, le camion à tacos, le mécanicien, une clôture ou une personne arrêtée (jamais touchée) : si on garde les gaz, la voiture se dégage le long de l'obstacle, du côté où l'on tourne. Coincée 0,35 s, elle recule de 3 m en tournant. Avant : collée tant qu'on accélérait.
· Mur frôlé : la vitesse baisse selon l'angle du choc (avant : autant de face que de côté).
Marche arrière, accélération, vitesse maximum, dégâts et sons : inchangés.
?choc2=0 pour revenir. Usage : python3 tools/patch_v310_325_choc2.py index.html · rejouable, après patch_v310_325_joystick.py."""
MARQUE = "const CHO2 = "
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("/* choc : tronc, poteau, rocher = arrêt franc et léger rebond", """/* V310.325 · CHOC2 : on reprend la main tout de suite après un choc · ?choc2=0 */
const CHO2 = { on: !/[?&]choc2=0\\b/.test(location.search), t: 0, t0: 0, s: 0, fait: 0, inp: null, dt: 0, bl: 0, rec: 0, nx: 0, nz: 0, x: null, z: 0, ar: 0, as: 0 };
/* (nx, nz) part de l'obstacle vers la voiture · gaz tenus contre lui depuis 0,2 s : le nez tourne jusqu'à le longer. Renvoie la part du mouvement qui va vers l'obstacle (0 à 1) */
function choDeg(nx, nz) { const c = G.car, now = performance.now(), i = CHO2.inp, mx = Math.sin(c.h), mz = Math.cos(c.h), into = -(mx * nx + mz * nz);
  if (now - CHO2.t > 900) { CHO2.t0 = now; CHO2.s = CHO2.nx = CHO2.nz = 0; } CHO2.t = now; CHO2.nx = CHO2.nx * 0.95 + nx; CHO2.nz = CHO2.nz * 0.95 + nz;
  if (!CHO2.on || CHO2.fait || !i || !(i.fwd > 0 || G.tbOn) || i.brake || c.v < -0.5 || c.v > 9 || into <= 0.03 || now - CHO2.t0 < 200) return into;
  CHO2.fait = 1; if (Math.abs(i.side) > 0.35) CHO2.s = -Math.sign(i.side); else if (!CHO2.s) CHO2.s = nx * mz - nz * mx < 0 ? -1 : 1;
  c.h += CHO2.s * CHO2.dt * (1.2 + 1.8 * into); c.vh = c.h; return into; }
/* début d'image : la vitesse affichée suit le chemin vraiment fait contre l'obstacle (sinon la marche arrière tarde) · coincé 0,35 s gaz tenus, entre un arbre et un mur par exemple : petit recul de 3 m en tournant, puis on repart */
function choPas(c, dt, inp) { if (!CHO2.on) return; CHO2.inp = inp; CHO2.dt = Math.min(dt, 0.05); CHO2.fait = 0; const now = performance.now(), px = CHO2.x, pz = CHO2.z; CHO2.x = c.x; CHO2.z = c.z; if (px == null || dt <= 0 || ROLL.on) { CHO2.bl = CHO2.rec = 0; return; }
  const gaz = inp.fwd > 0 && !inp.brake;
  if (CHO2.rec > 0) { CHO2.rec -= dt; if (!gaz) { CHO2.rec = 0; return; } c.v = -7; c.h += CHO2.s * CHO2.dt * 1.9; c.vh = c.h; if (CHO2.rec <= 0) { c.v = 0; CHO2.t = 0; } return; }
  const vrai = Math.hypot(c.x - px, c.z - pz) / dt;
  /* marche arrière tenue avec un obstacle juste derrière : au bout de 0,45 s sans avancer, l'arrière tourne pour le longer, puis change de côté s'il ne passe pas */
  if (inp.fwd < 0 && c.v < 1.5 && vrai < 0.6) { CHO2.ar += dt; if (CHO2.ar > 0.45) { if (Math.abs(inp.side) > 0.35) CHO2.as = Math.sign(inp.side); else if (!CHO2.as) CHO2.as = CHO2.s || 1; if (CHO2.ar > 2) { CHO2.ar = 0.45; CHO2.as = -CHO2.as; } c.h += CHO2.as * CHO2.dt * 1.5; c.vh = c.h; } } else if (!(inp.fwd < 0)) CHO2.ar = CHO2.as = 0; else CHO2.ar = Math.max(0, CHO2.ar - dt);
  const touche = now - CHO2.t < 200; if (!touche || !(c.v > 0)) { CHO2.bl = Math.max(0, CHO2.bl - dt); return; }
  if (now - CHO2.t0 > 200 && c.v > vrai + 2) c.v = vrai + 2;
  if (gaz && vrai < 1.2) { CHO2.bl += dt; if (CHO2.bl > 0.35) { CHO2.bl = 0; CHO2.rec = 0.55; /* le nez tourne vers le côté libre, le même tant qu'on n'est pas sorti */ if (Math.abs(inp.side) > 0.35) CHO2.s = -Math.sign(inp.side); else if (now - (CHO2.dr || -1e5) < 4000) CHO2.s = CHO2.ds; else CHO2.s = CHO2.nx * Math.cos(c.h) - CHO2.nz * Math.sin(c.h) < 0 ? -1 : 1; CHO2.ds = CHO2.s; CHO2.dr = now; } } else CHO2.bl = Math.max(0, CHO2.bl - 2 * dt); }
/* obstacle rond posé par un lieu (camion à tacos, mécanicien, clôture) : un seul coup de frein au choc, puis on glisse le long */
function choRond(nx, nz) { const c = G.car, neuf = performance.now() - CHO2.t > 450, into = choDeg(nx, nz); if (!CHO2.on || neuf) c.v *= 0.3; else if (into * Math.sign(c.v || 1) > 0) c.v *= 1 - 0.7 * Math.abs(into); }
/* une personne : la voiture s'arrête toujours devant elle, puis la contourne si on garde les gaz (avant : arrêtée tant qu'on restait face à elle) */
function choGens(nx, nz) { const c = G.car, neuf = performance.now() - CHO2.t > 450, into = choDeg(nx, nz) * Math.sign(c.v || 1); if (!CHO2.on || neuf || into > 0.5) c.v = 0; else if (into > 0) c.v *= 1 - into; }
/* choc : tronc, poteau, rocher = arrêt franc et léger rebond""")
rep('if (av > 10) { G.hitEl = "mur"; sfx.bump(); } c.v *= Math.pow(0.02, dt); return; }',
    'if (av > 10) { G.hitEl = "mur"; sfx.bump(); } let q = 1; if (CHO2.on && H.px != null && c.v > 0) q = clamp(choDeg(H.px, H.pz), 0.05, 1); c.v *= Math.pow(0.02, dt * q); return; }')
rep("  if (into > 0.6) c.v *= -0.12; else if (into > 0.05) c.v *= 1 - into; }",
    "  if (CHO2.on && c.v > 0) choDeg(H.nx, H.nz);\n  if (into > 0.6 && !(CHO2.on && av < 3 && CHO2.fait)) c.v *= -0.12; else if (into > 0.05) c.v *= 1 - into; }")
# poussée du mur : de l'endroit visé vers l'endroit permis
rep("if (_hit && OBST.on) obstHit(c, dt);", "if (_hit && OBST.on) { const px = c.x - wx0 - Math.sin(c.vh) * c.v * dt, pz = c.z - wz0 - Math.cos(c.vh) * c.v * dt, pl = Math.hypot(px, pz); collideProps.px = pl > 1e-4 ? px / pl : null; collideProps.pz = pz / (pl || 1); obstHit(c, dt); }")
rep("  if (ROLL.on) { rollTick(c, Math.min(dt, 0.05)); return; } /* V310.296 */", "  choPas(c, dt, inp);\n  if (ROLL.on) { rollTick(c, Math.min(dt, 0.05)); return; } /* V310.296 */")
# voitures
rep("if (nl < 1e-4 || Math.abs(v) < 0.05) return true;", "if (nl < 1e-4 || Math.abs(v) < 0.05) return true; if (v > 0) choDeg(nx / nl, nz / nl);")
# lieux
rep("if (Math.abs(G.car.v) > 6) sfx.bump(); G.car.v *= 0.3; } }\n    else if (G.onFoot) { const ex", "if (Math.abs(G.car.v) > 6) sfx.bump(); choRond(ex / n, ez / n); } }\n    else if (G.onFoot) { const ex")
rep("if (Math.abs(G.car.v) > 6) sfx.bump(); G.car.v *= 0.3; } }\n      else if (G.onFoot) { const dx", "if (Math.abs(G.car.v) > 6) sfx.bump(); choRond(dx / n, dz / n); } }\n      else if (G.onFoot) { const dx")
rep("if (!G.onFoot && G.car.v) G.car.v *= 0.3; if (!JUNGLE.fenceT", "if (!G.onFoot && G.car.v) choRond((o.x - fx) / (R + 1.4), (o.z - fz) / (R + 1.4)); if (!JUNGLE.fenceT")
rep("G.car.x += dx / n * (2.4 - dc); G.car.z += dz / n * (2.4 - dc); G.car.v = 0; }", "G.car.x += dx / n * (2.4 - dc); G.car.z += dz / n * (2.4 - dc); choGens(dx / n, dz / n); }", 2)
rep("« Le feu est rouge pour toi ! »\", 2); } G.car.v = 0; }", "« Le feu est rouge pour toi ! »\", 2); } choGens(dx / n, dz / n); }")
rep("« Hé ! Doucement ! »\", 2); } G.car.v = 0; }", "« Hé ! Doucement ! »\", 2); } { const n = Math.hypot(rx, rz) || 1; choGens(-rx / n, -rz / n); } }")
# tonneau
rep("if (k < 0.75 || (!ROLL.force && Math.random() > 0.45)) return false;", "if (k < 0.75 || (!ROLL.force && Math.random() > 0.45)) return false; if (CHO2.on && performance.now() - (ROLL.fin || -1e5) < 6000) return false;")
rep("  if (R.ph === 1 && rollSim(c, dt)) {", """  if (CHO2.on && R.ph === 1 && (rollSim(c, dt) || R.t > 0.36)) { const T = Math.PI * 2, a = Math.abs(R.r); R.ph = 4; R.ft = R.t; R.r0 = R.r; R.y0 = R.y; R.r1 = a % T < Math.PI / 2 ? Math.sign(R.r) * (a - a % T) : Math.sign(R.r) * (a - a % T + T); R.w0 = clamp(R.w, -9, 9); if (R.w0 * (R.r1 - R.r0) < 0) R.w0 = 0; }
  if (R.ph === 4) { const D = 0.38, u = clamp((R.t - R.ft) / D, 0, 1), u2 = u * u, u3 = u2 * u, x0 = c.x, z0 = c.z, k = Math.exp(-1.6 * dt); /* le tour commencé se termine sur les roues, la voiture avance encore */
    R.r = R.r0 + (R.r1 - R.r0) * (3 * u2 - 2 * u3) + R.w0 * D * (u3 - 2 * u2 + u); R.y = Math.max(R.gy + Math.abs(Math.sin(R.r)) * R.W / 2 + Math.abs(Math.cos(R.r)) * R.cy, R.y0 + (R.gy + R.cy - R.y0) * u + 1.2 * u * (1 - u));
    R.vl *= k * k; R.vf *= k; const ch = Math.cos(c.h), sh = Math.sin(c.h); c.x += (ch * R.vl + sh * R.vf) * dt; c.z += (-sh * R.vl + ch * R.vf) * dt; try { const xb = c.x, zb = c.z; if (collideCar(c, carDef().rad || 2.1)) { R.vf *= 0.5; R.vl *= -0.3; } else { c.x = xb; c.z = zb; } } catch (e) { c.x = x0; c.z = z0; }
    if (u >= 1) { R.r = 0; R.y = R.gy + R.cy; R.ph = 3; ROLL.fin = performance.now(); } }
  if (!CHO2.on && R.ph === 1 && rollSim(c, dt)) {""")
rep("  if (R.ph === 3) { ROLL.on = false; carMesh.rotation.z = 0;", "  if (R.ph === 3) { ROLL.on = false; if (CHO2.on) { c.v = clamp(R.vf || 0, 0, 9); OBST.t = performance.now(); } carMesh.rotation.z = 0;")

open(f, "w", encoding="utf-8").write(s)
print("choc2 posé")
