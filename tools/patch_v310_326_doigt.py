#!/usr/bin/env python3
"""• Développeur · Multijoueur, 30.12.2026 · DOIGT1, un départ clair au doigt.
3 des 8 nouveaux joueurs relevés le 27.12 n'ont jamais roulé, tous au tactile (cause chez eux pas prouvée). Trois freins trouvés par le • Testeur :
· Pouce posé sur le rond sans glisser : rien ne se passait. Maintenant, tenu 0,3 s, la voiture part doucement et le rond monte à l'écran. Un joueur qui sait déjà glisser : seulement à l'arrêt, après 0,6 s, et pas au point de livraison, pour que le frein au centre validé reste.
· Glissé parti de la mini-carte ou des boutons du dessus, sous le pouce gauche : rien. Maintenant, au-delà de 10 px, c'est le joystick. Un simple appui ouvre toujours la carte.
· Une voiture de circulation pouvait bloquer le départ. Aucune à moins de 15 m quand on prend la main (déplacée avant la première image), et celles qui arrivent attendent que le joueur soit parti.
Au doigt seulement pour les deux premiers points. Caméra au doigt, frein, marche arrière, souris, clavier, manette, vitesses : inchangés.
?doigt1=0 pour revenir. Usage : python3 tools/patch_v310_326_doigt.py index.html · rejouable."""
MARQUE = "const DOIGT1 = "
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("const GPAD = { prev: [], on: false, nav: 0 };", """/* V310.326 · DOIGT1 : un départ clair au doigt · ?doigt1=0 */
const DOIGT1 = { on: !/[?&]doigt1=0\\b/.test(location.search), p: null, connu: 0, tenu: 0, c: null, clic: 0, st: 0, x: 0, z: 0, t: 0 };
/* doigt posé sur le rond : g = il a déjà glissé (ou il était là avant un écran), donc le centre reste le frein */
function dgPose(g) { DOIGT1.p = { t: performance.now(), g: !!g }; DOIGT1.tenu = 0; }
/* appui tenu sans glisser : la voiture part doucement · rend les gaz, ou 0 */
function dgTenu() { const D = DOIGT1, p = D.p; if (!D.on || !p || G.joyM || G.onFoot || !carMesh || !G.joy) return 0; const r = Math.hypot(G.joy.x, G.joy.y), n = performance.now();
  if (r >= (D.tenu ? 0.5 : 0.2)) { p.g = true; D.connu = 1; D.tenu = 0; return 0; } if (p.g) return 0;
  if (!D.tenu) { if (n - p.t < (D.connu ? 600 : 300) || G.car.air || !(G.ride && (G.ride.kind === "own" || (RIDES[G.ride.kind] || {}).car))) return 0;
    if (D.connu) { const M = G.mission; if (Math.abs(G.car.v) > 1 || (M && M.dx != null && Math.hypot(M.dx - G.car.x, M.dz - G.car.z) < 16)) { p.g = true; return 0; } }
    D.tenu = n; try { stat("doigt-tenu"); } catch (e) {} }
  if (r < 0.2) joyKnob.style.transform = "translate(0px,-34px)"; JOY1.c0 = 0; JOY1.gaz = 1; return Math.min(0.75, 0.35 + (n - D.tenu) / 2000); }
/* prend la main : personne à moins de 15 m, et ceux qui arrivent attendent */
function dgDist(a) { let d = Math.hypot(a.x - G.car.x, a.z - G.car.z); if (G.onFoot) d = Math.min(d, Math.hypot(a.x - G.me.x, a.z - G.me.z)); return d - Math.max(0, (a.hl || 2.2) - 2.2); }
function dgDepart() { const D = DOIGT1; if (!D.on) return; if (!G.started) { D.st = 0; return; } if (G.mode !== "play") return; const o = target();
  if (D.st === 0) { D.st = 1; D.x = o.x; D.z = o.z; D.t = performance.now(); for (const a of traffic) { if (a.frozen || a.racer || a.gone || a.chk || dgDist(a) > 17) continue;
      for (let k = 0; k < 40; k++) { const i = Math.floor(rand(0, NB + 1)), j = Math.floor(rand(0, NB + 1)), x = rc(i), z = rc(j), d = Math.hypot(x - o.x, z - o.z); if (d < 60 || d > 260 || traffic.some(b => b !== a && Math.hypot(b.x - x, b.z - z) < 14)) continue; a.from = [i, j]; a.to = a.prev = a.nextTo = null; a.turnIn = null; a.t = 0; a.x = x; a.z = z; a.mesh.position.set(x, a.mesh.position.y, z); break; } } }
  else if (D.st === 1 && (Math.hypot(o.x - D.x, o.z - D.z) > 18 || performance.now() - D.t > 60000)) D.st = 2; }
function dgRetient(a, dx, dz) { const d = dgDist(a); if (d < 15 || d > 45 || dx * Math.sin(a.h) + dz * Math.cos(a.h) <= 0) return; a.speed = Math.min(a.speed, d < 16.5 ? 0 : Math.sqrt(10 * (d - 16.5))); }
const GPAD = { prev: [], on: false, nav: 0 };""")
rep("joyBrake = joyFrein(); if (Math.abs(fwd) < 0.12)", "const dg = dgTenu(); joyBrake = dg ? false : joyFrein(); if (Math.abs(fwd) < 0.12)")
rep("fwd = joyGaz(fwd); if (Math.abs(side)", "fwd = joyGaz(fwd); if (dg) fwd = Math.max(fwd, dg); if (Math.abs(side)")
# rond posé, rond réarmé
rep('  joyId = e.pointerId; joyO = { x: e.clientX, y: e.clientY }; G.joy = { x: 0, y: 0 }; G.joyM = e.pointerType === "mouse"; /* V310.263 */', '  joyId = e.pointerId; joyO = { x: e.clientX, y: e.clientY }; G.joy = { x: 0, y: 0 }; G.joyM = e.pointerType === "mouse"; /* V310.263 */ dgPose(false);')
rep(': { x: e.clientX, y: e.clientY }; G.joy = { x: 0, y: 0 }; joyEl.style.left = joyO.x', ': { x: e.clientX, y: e.clientY }; G.joy = { x: 0, y: 0 }; dgPose(true); joyEl.style.left = joyO.x')
rep("if (joyId !== null && (G.joy || JOY1.der)) { G.joy", "if (joyId !== null && (G.joy || JOY1.der)) { dgPose(true); G.joy")
# glissé parti de la mini-carte ou des boutons du dessus
rep('["pointerup", "pointercancel", "lostpointercapture"].forEach(ev => cv.addEventListener(ev, joyEnd));', """["pointerup", "pointercancel", "lostpointercapture"].forEach(ev => cv.addEventListener(ev, joyEnd));
/* DOIGT1 : un glissé parti de la mini-carte ou de ses boutons devient le joystick, un simple appui garde son action */
{ const D = DOIGT1, bl = document.querySelector("#hud .bl") || $("minimap").parentElement;
  if (D.on) { bl.addEventListener("pointerdown", e => { D.c = null; if (e.pointerType === "mouse" || G.mode !== "play") return; if (e.isPrimary && joyId !== null) joyLache(); if (joyId === null) D.c = { id: e.pointerId, x: e.clientX, y: e.clientY }; });
    window.addEventListener("pointermove", e => { const c = D.c; if (!c || e.pointerId !== c.id) return; if (G.mode !== "play" || joyId !== null) { D.c = null; return; } if (Math.hypot(e.clientX - c.x, e.clientY - c.y) < 10) return;
      D.c = null; D.clic = c.id; joyId = c.id; joyO = { x: c.x, y: c.y }; G.joyM = false; dgPose(true); joyEl.style.left = c.x + "px"; joyEl.style.top = c.y + "px"; joyEl.classList.remove("hidden"); $("joyHint").classList.add("hidden");
      const R = 60, dx = e.clientX - c.x, dy = e.clientY - c.y; G.joy = { x: dx / R, y: dy / R, over: Math.hypot(dx, dy) / R }; joyKnob.style.transform = `translate(${dx}px,${dy}px)`; try { audioInit(); } catch (_) {} try { cv.setPointerCapture(c.id); } catch (_) {} try { stat("doigt-carte"); } catch (_) {} }, true);
    ["pointerup", "pointercancel"].forEach(ev => window.addEventListener(ev, e => { if (D.c && e.pointerId === D.c.id) D.c = null; if (D.clic && e.pointerId === D.clic) { D.clicT = performance.now(); D.clic = 0; joyEnd(e); } }));
    window.addEventListener("click", e => { if (D.clicT && performance.now() - D.clicT < 400 && e.target && e.target.closest && e.target.closest(".bl")) { e.stopPropagation(); e.preventDefault(); } D.clicT = 0; }, true); } }""")
# circulation
rep("  cho1Tick(dt);\n  traffic.forEach(a => {\n", "  cho1Tick(dt); dgDepart();\n  traffic.forEach(a => {\n")
rep("    if (a.txStop > 0) { a.txStop -= dt;", "    if (DOIGT1.st === 1) dgRetient(a, dx, dz);\n    if (a.txStop > 0) { a.txStop -= dt;")

open(f, "w", encoding="utf-8").write(s)
print("doigt posé")
