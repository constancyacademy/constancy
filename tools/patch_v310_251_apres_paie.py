# V310.251 · APRÈS LA 1re PAIE, PLATEFORMES, JOUR 1 (Expert jeu 12/12 13h40 : 60 % des joueurs Y8 payés partent là)
# a) la 2e et la 3e commande ont la grande flèche violette 3D (comme la 1re), sans le bandeau de la 1re
# b) la carte « Make it yours » : plus au Jour 1 avant la 3e livraison payée, et en version compacte en haut (jamais sur le joystick)
# c) le taxi : après la 2e livraison (plus la 1re), seulement devant le joueur, à 15-60 m, à l'écran · la grande flèche violette le suit · le chrono ne tourne que s'il est à l'écran
# d) joystick réarmé : un doigt resté posé pendant un panneau reprend la main dès qu'il bouge (plus de « SLIDE HERE » mort)
# e) une bulle à la fois au début : phares, feu d'artifice et « regarde autour » après la 1re paie (plateformes, Jour 1)
# f) stat quitte-ecran-<avatar|taxi|commande2|livraison>-<tranche>s (secondes depuis l'entrée en jeu, page cachée ou quittée, une fois par partie)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
D1 = '(PORTAL && !CREATOR && P && (P.day || 1) === 1)'
# a + c (flèche)
rep('function updateR3Guide(dt) { const M = G.mission, on = !!(PORTAL && !CREATOR && M && M.type === "livraison" && !M.chain && G.mode === "play" && !G.inside && !CINE.on && P && (P.deliveries || 0) === 0);',
    'function updateR3Guide(dt) { const TXg = typeof TX !== "undefined" && TX.on && TX.a && TX.j1, M = TXg ? { type: "livraison", dx: TX.a.x, dz: TX.a.z, txg: 1 } : G.mission, R1 = !!(M && !M.chain && !M.txg), on = !!(PORTAL && !CREATOR && M && M.type === "livraison" && G.mode === "play" && !G.inside && !CINE.on && P && ((R1 && (P.deliveries || 0) === 0) || ((P.day || 1) === 1 && (M.txg || (M.chain && M.chain <= 2))))); /* V310.251a */')
rep('R3A.on = true; r3Ban(true); const g = r3Arrow(), o = target(), dd = Math.hypot(M.dx - o.x, M.dz - o.z); r3Closer(M, o, dd);',
    'R3A.on = true; r3Ban(R1); const g = r3Arrow(), o = target(), dd = Math.hypot(M.dx - o.x, M.dz - o.z); if (R1) r3Closer(M, o, dd);')
rep('R3A.t -= dt; if (R3A.t <= 0) { R3A.t = 0.4; let tx = M.dx, tz = M.dz; try { const r = gpsRoute();', 'R3A.t -= dt; if (R3A.t <= 0) { R3A.t = M.txg ? 0.1 : 0.4; let tx = M.dx, tz = M.dz; if (!M.txg) try { const r = gpsRoute();')
rep('if (!still && !R3A.mv) { R3A.mv = 1;', 'if (R1 && !still && !R3A.mv) { R3A.mv = 1;')
rep('if (dd < 30 && !R3A.pres) { R3A.pres = 1;', 'if (R1 && dd < 30 && !R3A.pres) { R3A.pres = 1;')
rep('  if (R3A.idle > 15 && R3A.n < 3) {', '  if (R1 && R3A.idle > 15 && R3A.n < 3) {')
# b
rep('function j1Arm() { if (P && (P.day || 1) === 1 && !(P.cars || []).includes("coupe")) G.j1Arm = performance.now(); proloAfterM1(); lookCardArm(); }',
    'function j1Arm() { if (!G.pay1) G.pay1 = performance.now(); if (P && (P.day || 1) === 1 && !(P.cars || []).includes("coupe")) G.j1Arm = performance.now(); proloAfterM1(); if (!(' + D1 + ' && (G.j1N || 0) < 2)) lookCardArm(); } /* V310.251b : la carte après la 3e livraison au Jour 1 */')
rep('G.lookWait = G.msgR ? 0 : 1; /* V310.207 : en roulant, rien n\'attend la carte */', 'G.lookWait = G.msgR || ' + D1 + ' ? 0 : 1; /* V310.207 : en roulant, rien n\'attend la carte · V310.251b */')
rep('const CMP = !!G.msgR; /* V310.207 : carte compacte en haut, 3 looks, 8 s, en roulant */', 'const CMP = !!G.msgR || ' + D1 + '; /* V310.207 : carte compacte en haut, 3 looks, 8 s, en roulant · V310.251b : toujours compacte au Jour 1 */')
# c
rep('if (n === (G.msgR ? (MR.on ? -1 : 1) : 0) && !G.j1TxDone', 'if (n === (G.msgR ? (MR.on ? -1 : 1) : 1) && !G.j1TxDone /* V310.251c : après la 2e livraison */')
rep('const d = Math.hypot(a.x - c.x, a.z - c.z); if (d < 25 || d > 110) return; const sc = d + (a.model === "car_taxi" ? -40 : 0);',
    'const d = Math.hypot(a.x - c.x, a.z - c.z); if (d < (G.j1Sp ? 15 : 25) || d > (G.j1Sp ? 60 : 110)) return; if (G.j1Sp) { const f = ((a.x - c.x) * Math.sin(c.h) + (a.z - c.z) * Math.cos(c.h)) / d; if (f < 0.5 || !txOnScreen(a)) return; } /* V310.251c : devant, à l\'écran */ const sc = d + (a.model === "car_taxi" ? -40 : 0);')
rep('  TX.on = true; TX.a = best; TX.t = 60; TX.near = 0; best.txTgt = true;', '  TX.on = true; TX.a = best; TX.t = 60; TX.near = 0; TX.j1 = !!G.j1Sp; best.txTgt = true;')
rep('  TX.t -= dt; const me = G.onFoot ? G.me : G.car, d = Math.hypot(a.x - me.x, a.z - me.z);', '  if (!TX.j1 || txOnScreen(a)) TX.t -= dt; /* V310.251c */ const me = G.onFoot ? G.me : G.car, d = Math.hypot(a.x - me.x, a.z - me.z);')
rep('function txStart() {', 'function txOnScreen(a) { try { const v = (txOnScreen.v || (txOnScreen.v = new THREE.Vector3())).copy(a.mesh.position); v.y += 1; v.project(camera); return v.z < 1 && Math.abs(v.x) < 0.92 && Math.abs(v.y) < 0.92; } catch (e) { return true; } }\nfunction txStart() {')
# d
rep('''cv.addEventListener("pointermove", e => {
  if (e.pointerId === G.lookId && G.lookO) {''', '''cv.addEventListener("pointermove", e => {
  if (joyId === null && G.mode === "play" && (e.buttons & 1) && e.pointerType !== "mouse" && e.pointerId !== G.lookId && e.clientY >= window.innerHeight * 0.62 && !document.getElementById("lookCard")) { joyId = e.pointerId; joyO = { x: e.clientX, y: e.clientY }; G.joy = { x: 0, y: 0 }; joyEl.style.left = e.clientX + "px"; joyEl.style.top = e.clientY + "px"; joyEl.classList.remove("hidden"); joyKnob.style.transform = ""; $("joyHint").classList.add("hidden"); try { cv.setPointerCapture(e.pointerId); } catch (_) {} if (!G.joyRe) { G.joyRe = 1; stat("joy-rearme"); } } /* V310.251d : doigt resté posé pendant un panneau */
  if (e.pointerId === G.lookId && G.lookO) {''')
# e
rep('if (nightK > 0.55 && P && !P.lightTip && G.mode === "play"', 'if (nightK > 0.55 && P && !P.lightTip && !(' + D1 + ' && (!(G.pay1 && performance.now() - G.pay1 > 25000) || G.helpTimer > 0 || (typeof TX !== "undefined" && TX.on))) && G.mode === "play"')
rep('if (FW.nightShown !== P.day && G.mode === "play" && h >= 21) {', 'if (FW.nightShown !== P.day && G.mode === "play" && h >= 21 && !(' + D1 + ' && !(G.pay1 && performance.now() - G.pay1 > 45000))) {')
rep('if (!P.lookTip) { P.lookTip = true; help(e.pointerType === "mouse"', 'if (!P.lookTip && !(' + D1 + ' && !(G.pay1 && performance.now() - G.pay1 > 25000))) { P.lookTip = true; help(e.pointerType === "mouse"')
# f
rep('  if (!DR) window.__zipIn = 1; /* V310.247a : en jeu, quel que soit le jour */', '  if (!DR) { window.__zipIn = 1; if (!window.__inT) window.__inT = performance.now(); } /* V310.247a : en jeu, quel que soit le jour · V310.251f */')
rep('function stat(name) {', '''/* V310.251f · où part le joueur des plateformes après l'entrée en jeu */
function quitteEcran() { try { if (!PORTAL || CREATOR || !window.__inT || window.__qeDone || document.visibilityState === "visible" && quitteEcran.ev !== "pagehide") return; window.__qeDone = 1; const t = (performance.now() - window.__inT) / 1000, tr = t < 30 ? "0-30" : t < 60 ? "30-60" : t < 120 ? "60-120" : t < 300 ? "120-300" : "300plus";
  const k = document.getElementById("lookCard") ? "avatar" : (typeof TX !== "undefined" && TX.on) ? "taxi" : (G.pay1 || (P && (P.deliveries || 0) > 0)) ? "commande2" : "livraison"; stat("quitte-ecran-" + k + "-" + tr + "s"); } catch (e) {} }
document.addEventListener("visibilitychange", () => { quitteEcran.ev = "vis"; quitteEcran(); }); addEventListener("pagehide", () => { quitteEcran.ev = "pagehide"; quitteEcran(); });
function stat(name) {''')
rep('[/^jouer-bloque-/, "jouer-bloque"] /* V310.243b */,', '[/^jouer-bloque-/, "jouer-bloque"] /* V310.243b */, ...["avatar", "taxi", "commande2", "livraison"].map(k => [new RegExp("^quitte-ecran-" + k + "-"), "quitte-" + k]) /* V310.251f */,')
open(p, "w", encoding="utf-8").write(s); print("251 ok")
