#!/usr/bin/env python3
"""• Développeur · Multijoueur, 27.12.2026 · JOY1, la voiture fait ce que fait le doigt.
Thomas, 27.12 à 17h53 : « Le joystick a tendance à bouger tout seul. Pareil sur téléphone : quand j'accélérais avec la voiture, des fois elle ralentissait toute seule. »
· Aucun départ automatique : sur les portails et la page d'essai, la voiture partait et tournait seule après 6 à 8 s sans geste (V310.220b). Le doigt animé reste.
· Pouce reposé au centre du rond : plus de coup de frein tout de suite, il faut y rester 0,35 s.
· Pouce qui glisse sur le côté en accélérant : les gaz restent (avant : coupés à l'horizontale, frein dès 7° dessous). Un pouce posé directement sur le côté ne donne toujours pas de gaz.
· Un écran qui passe pendant qu'on tient le rond : le geste reprend là où il était, même si le doigt n'a pas bougé. Un doigt réarmé garde son centre d'origine.
· Souris relâchée hors de vue, appel, onglet caché : le rond revient au centre et ne suit plus rien.
· Manette ou boîtier vu comme une manette : la souris, le doigt et le clavier passent devant, un manche un peu décalé au repos ne dirige plus.
Vitesses, accélération et freinage : inchangés.
?joy1=0 pour revenir. Usage : python3 tools/patch_v310_325_joystick.py index.html · rejouable."""
MARQUE = "const JOY1 = "
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("const GPAD = { prev: [], on: false, nav: 0 };", """/* V310.325 · JOY1 : la voiture fait ce que fait le doigt · ?joy1=0 */
const JOY1 = { on: !/[?&]joy1=0\\b/.test(location.search), c0: 0, gaz: 0, der: null, o: null, id: null, t: 0 };
/* frein au centre du rond seulement si le doigt y reste · pouce qui glisse sur le côté en accélérant : les gaz tiennent jusqu'à 20° sous l'horizontale */
function joyFrein() { const r = Math.hypot(G.joy.x, G.joy.y); if (r >= 0.2) { JOY1.c0 = 0; return false; } if (!JOY1.on) return true; const t = performance.now(); if (!JOY1.c0) JOY1.c0 = t; if (t - JOY1.c0 < 350) return false; JOY1.gaz = 0; return true; }
function joyGaz(fwd) { const r = Math.hypot(G.joy.x, G.joy.y), u = -G.joy.y / (r || 1); if (!JOY1.on || G.onFoot || r < 0.2) return fwd; if (u > 0.12) JOY1.gaz = 1; else if (u < -0.34) JOY1.gaz = 0; return JOY1.gaz && u <= 0.12 ? clamp((r - 0.15) / 0.2, 0.35, 1) : fwd; }
/* un écran s'ouvre puis se ferme pendant que le doigt tient le rond : le geste reprend */
function joyMode(play) { try { if (!JOY1.on) return; if (!play) { if (G.joy && joyId !== null) JOY1.der = G.joy; return; } if (joyId !== null && (G.joy || JOY1.der)) { G.joy = G.joy || JOY1.der; joyEl.classList.remove("hidden"); $("joyHint").classList.add("hidden"); } JOY1.der = null; } catch (e) {} }
function joyLache() { JOY1.der = null; JOY1.gaz = 0; JOY1.c0 = 0; joyId = null; G.joy = null; joyEl.classList.add("hidden"); if (G.mode === "play") $("joyHint").classList.remove("hidden"); }
const GPAD = { prev: [], on: false, nav: 0 };""")
# manette
rep("ax = i => stuckA(i) ? 0 : (gp.axes[i] || 0);", "ax = i => stuckA(i) ? 0 : (gp.axes[i] || 0) - (JOY1.on ? RS.ax[i] || 0 : 0);")
rep("  if (GPAD.on && GPAD.state && (GPAD.state.fwd", "  if (GPAD.on && GPAD.state && !(JOY1.on && (G.joy || keys.size)) && (GPAD.state.fwd")
# rond
rep("joyBrake = Math.hypot(G.joy.x, G.joy.y) < 0.2; if (Math.abs(fwd) < 0.12)", "joyBrake = joyFrein(); if (Math.abs(fwd) < 0.12)")
rep("/* V310.309 : pleins gaz dès que le curseur monte un peu, même en tournant */", "/* V310.309 : pleins gaz dès que le curseur monte un peu, même en tournant */ fwd = joyGaz(fwd);")
# écrans
rep('  if (!play) { G.joy = null; G.brake = false; keys.clear(); $("joy").classList.add("hidden"); }', '  if (!play) { joyMode(false); G.joy = null; G.brake = false; keys.clear(); $("joy").classList.add("hidden"); }')
rep('  $("joyHint").classList.toggle("hidden", !play);\n}', '  $("joyHint").classList.toggle("hidden", !play); if (play) joyMode(true);\n}')
# gestes
rep('  if (G.mode !== "play" || joyId !== null) return;\n  if (e.clientY < window.innerHeight', '  if (JOY1.on && e.isPrimary) { if (joyId !== null) joyLache(); G.lookId = null; G.lookO = null; } /* premier doigt posé : aucun autre ne tient plus rien */\n  if (G.mode !== "play" || joyId !== null) return;\n  if (e.clientY < window.innerHeight')
rep('joyId = e.pointerId; joyO = { x: e.clientX, y: e.clientY }; G.joy = { x: 0, y: 0 }; joyEl.style.left = e.clientX + "px"; joyEl.style.top = e.clientY + "px";', 'joyId = e.pointerId; joyO = JOY1.on && JOY1.o && JOY1.id === e.pointerId && performance.now() - JOY1.t < 5000 ? JOY1.o : { x: e.clientX, y: e.clientY }; G.joy = { x: 0, y: 0 }; joyEl.style.left = joyO.x + "px"; joyEl.style.top = joyO.y + "px";')
rep("  if (e.pointerId !== joyId) return;\n  let dx", '  if (e.pointerId !== joyId) return; if (JOY1.on && e.pointerType === "mouse" && !e.buttons) { joyLache(); return; } /* bouton relâché hors de vue */\n  let dx')
rep("if (e.pointerId !== joyId) return; joyId = null; G.joy = null;", "if (e.pointerId !== joyId) return; joyId = null; G.joy = null; JOY1.der = null; JOY1.gaz = 0; JOY1.c0 = 0;")
rep('window.addEventListener("blur", () => { keys.clear();', 'window.addEventListener("blur", () => { if (joyId !== null) { JOY1.o = joyO; JOY1.id = joyId; JOY1.t = performance.now(); } JOY1.der = null; keys.clear();')
rep("if (document.hidden) { keys.clear(); G.turbo = false; G.padTurbo = false; G.tbPtr = null; }", "if (document.hidden) { if (JOY1.on) { joyLache(); JOY1.o = null; } keys.clear(); G.turbo = false; G.padTurbo = false; G.tbPtr = null; }")
# plus de départ automatique
rep("!AIDC.creep && !AIDC.creepDone && !G.onFoot && G.mission) { AIDC.creep = n;", "!JOY1.on && !AIDC.creep && !AIDC.creepDone && !G.onFoot && G.mission) { AIDC.creep = n;")

open(f, "w", encoding="utf-8").write(s)
print("joystick posé")
