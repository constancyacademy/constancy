#!/usr/bin/env python3
"""• Développeur · Missions, 27.12.2026 · CINE1 : la cinématique au micro sur l'immeuble (retour de Thomas du 27.12, 17h53, fiche 18 h et i).
· Elle « coupe la conduite d'un coup » : elle ne part plus jamais en roulant. Elle attend que le joueur soit arrêté depuis une seconde, au volant ou à pied, sans mission ni action en cours, avec la vue dégagée jusqu'à l'écran.
· Entrée et sortie sans secousse : l'image quitte la vue du jeu et y revient en glissant. En vue du siège, un fondu.
· Un toucher, Entrée, Échap ou Espace la passe. La conduite est rendue aussitôt, au même endroit, dans la même voiture.
Le contenu ne change pas : même personnage, mêmes voix, mêmes textes, même écran, trois fois par jour au plus. Aucun dessin en plus.
?cine1=0 pour revenir. À poser après patch_v310_325_convoi.py. Usage : python3 tools/patch_v310_325_cine.py index.html · rejouable."""
MARQUE = "const CN1 = "
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

JS = r'''/* ---------- V310.325 · CINE1 · LA CINÉMATIQUE AU MICRO NE COUPE PLUS LA CONDUITE · ?cine1=0 ----------
   itvCam : la vue du jeu continue d'être calculée, l'image glisse d'elle vers l'écran géant, puis de l'écran vers elle */
const CN1 = { on: !/[?&]cine1=0\b/.test(location.search), raw: null, k: 0, out: 0, OD: 1.1, k0: 1, fp: false, arret: 0, pos: new THREE.Vector3(), q: new THREE.Quaternion(), o: new THREE.Object3D(), m: new THREE.Matrix4(), IN: 2 };
/* arrêté depuis une seconde, et rien d'autre en cours */
function cn1Pret(dt) { const c = G.car, stop = filLibre() && !G.j1Arm && !SCN.on && !(SCN.out > 0) && !G.swimming && !G.doorClose && !document.querySelector(".chestc,#lookCard") && (G.onFoot ? !(G.me.lvl > 0) && Math.hypot(G.me.x - (CN1.x || 0), G.me.z - (CN1.z || 0)) < 0.02 : Math.abs(c.v) < 0.5 && !(c.air > 0)); CN1.x = G.me.x; CN1.z = G.me.z; CN1.arret = stop ? CN1.arret + dt : 0; return CN1.arret > 1; }
function cn1But(S) { const n = new THREE.Vector3(0, 0, 1).applyQuaternion(S.m.quaternion), p = S.m.position; return new THREE.Vector3(p.x + n.x * 46, p.y * 0.72, p.z + n.z * 46); }
/* aucun immeuble entre la vue du joueur et l'écran */
function cn1Libre(S) { const a = camera.position, b = cn1But(S), n = Math.ceil(a.distanceTo(b) / 3); for (const L of BLOCK_BOXES.values()) for (const B of L) { const h = (B[4] || 12) + 1; for (let i = 1; i <= n; i++) { const k = i / n, x = a.x + (b.x - a.x) * k, z = a.z + (b.z - a.z) * k; if (x > B[0] - 1 && x < B[2] + 1 && z > B[1] - 1 && z < B[3] + 1 && a.y + (b.y - a.y) * k < h) return false; } } return true; }
function cn1Debut() { scnCss(); CN1.raw = camera.position.clone(); CN1.k = 0; CN1.out = 0; CN1.fp = G.fpv && !G.onFoot; const d = CINE.ui; if (d) { d.classList.add("scn"); d.querySelector(".cskip").remove(); const p = document.createElement("div"); p.className = "scP"; p.textContent = "Passer ›"; d.appendChild(p); d.addEventListener("pointerdown", e => { e.preventDefault(); e.stopPropagation(); cn1Passer(); }); } addEventListener("keydown", cn1Touche, true); }
/* hors du siège, rien de ce qui est accroché à la caméra (tableau de bord, écran de la clim) ne doit rester à l'image */
function camVide() { CN1.cache = camera.children.filter(o => o.visible); CN1.cache.forEach(o => { o.visible = false; }); }
function camRemet() { if (CN1.cache) { CN1.cache.forEach(o => { o.visible = true; }); CN1.cache = null; } }
function cn1Touche(e) { if (!ITV.on || !/^(Enter|Escape|Space)$/.test(e.code)) return; e.preventDefault(); e.stopPropagation(); if (!e.repeat) cn1Passer(); }
function cn1Passer() { if (!ITV.on || ITV.t < 0.35) return; stat("interview-passee"); CN1.OD = 0.8; itvEnd(); }
/* la conduite est rendue tout de suite, l'image finit de revenir · l'écran géant reprend son affiche une fois la vue revenue */
function cn1Fin() { removeEventListener("keydown", cn1Touche, true); { const f = CN1.fp && CINE.ui && CINE.ui.querySelector(".cfade"); if (f) { f.style.opacity = 1; f.style.transition = "opacity .4s"; requestAnimationFrame(() => { f.style.opacity = 0; }); } } CN1.k0 = CN1.k; CN1.out = CN1.fp ? 0 : CN1.OD; if (!CN1.out) cn1Rendre(); }
function cn1Rendre() { const S = ITV.S; CN1.out = 0; CN1.raw = null; CN1.OD = 1.1; if (S) { S.m.material.map = ITV.saved; S.m.material.needsUpdate = true; ITV.S = null; } }
function cn1Cam(dt) { CN1.raw.copy(camera.position); const S = ITV.S; if (!S) { CN1.raw = null; return; }
  if (ITV.on) { if (CN1.fp) { const D = ITV.dur || 4.7, f = CINE.ui && CINE.ui.querySelector(".cfade"); CN1.k = ITV.t < 0.4 ? 0 : 1; if (f) { f.style.transition = "opacity .35s"; f.style.opacity = ITV.t < 0.45 || ITV.t > D - 0.4 ? 1 : 0; } } else CN1.k = scnE(ITV.t / CN1.IN); }
  else { CN1.out -= dt; if (CN1.out <= 0 || (G.mode !== "play" && G.mode !== "cine")) { cn1Rendre(); return; } CN1.k = CN1.k0 * (1 - scnE(1 - CN1.out / CN1.OD)); }
  const k = CN1.k; if (ownMark) ownMark.visible = false; if (k <= 0) return; camVide(); const sp = S.m.position, o = CN1.o; o.position.copy(cn1But(S)); CN1.m.lookAt(o.position, sp, camera.up); o.quaternion.setFromRotationMatrix(CN1.m);
  camera.position.lerp(o.position, k); camera.quaternion.slerp(o.quaternion, k); sky.position.copy(camera.position); if (carMesh && !G.onFoot) carMesh.visible = true; }
'''
rep("function updateCamera(dt, follow) {", JS + "function updateCamera(dt, follow) { camRemet();")
rep("if (SCN.on) { scnCam(dt);", "if (SCN.on) { scnCam(dt); camVide();")
rep("if (SCN.out > 0 && SCN.raw) camera.position.copy(SCN.raw); updateCamera0(dt, follow); if (SCN.out > 0) scnSuit(dt);",
    "if (SCN.out > 0 && SCN.raw) camera.position.copy(SCN.raw); if (CN1.raw) camera.position.copy(CN1.raw); updateCamera0(dt, follow); if (SCN.out > 0) scnSuit(dt); if (CN1.raw) cn1Cam(dt);")

# --- la scène elle-même ---
rep("function itvStart(S) {\n  itvBuild();", "function itvStart(S) {\n  if (CN1.raw) cn1Rendre(); itvBuild();")
rep("if (G.car) G.car.v = 0; talkieCrackle(0.2);", "if (CN1.on) cn1Debut(); if (G.car) G.car.v = 0; talkieCrackle(0.2);")
rep("ITV.src = null; const S = ITV.S; if (S) { S.m.material.map = ITV.saved; S.m.material.needsUpdate = true; } cineUI(false); setMode(\"play\"); G.snapCam = true;",
    "ITV.src = null; const S = ITV.S; if (S && !CN1.raw) { S.m.material.map = ITV.saved; S.m.material.needsUpdate = true; } if (CN1.raw && CINE.ui) CINE.ui.querySelectorAll(\".cs,.scP\").forEach(e => { e.style.transition = \"opacity .2s\"; e.style.opacity = 0; }); if (CN1.raw) cn1Fin(); else G.snapCam = true; cineUI(false); setMode(\"play\");")
rep("camera.position.lerpVectors(ITV.from, goal, k); const lk = new THREE.Vector3().lerpVectors(new THREE.Vector3(G.me.x, 2, G.me.z), sp, Math.min(1, k * 1.15)); camera.lookAt(lk);",
    "if (!CN1.raw) { camera.position.lerpVectors(ITV.from, goal, k); const lk = new THREE.Vector3().lerpVectors(new THREE.Vector3(G.me.x, 2, G.me.z), sp, Math.min(1, k * 1.15)); camera.lookAt(lk); }")
rep("(P.itvDay === P.day && (P.itvN || 0) >= 3)) return;\n", "(P.itvDay === P.day && (P.itvN || 0) >= 3) || (CN1.on && !cn1Pret(dt))) return;\n")
rep("(dx * n.x + dz * n.z) / d > 0.6) { if (P.itvDay", "(dx * n.x + dz * n.z) / d > 0.6 && (!CN1.on || cn1Libre(S))) { if (P.itvDay")
open(f, "w", encoding="utf-8").write(s); print("posé")
