#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · Téléphones à écran 120 Hz : le jeu reste à 60 images par seconde (?cad60=0 pour couper).
Sur ces écrans (Android), le navigateur demande jusqu'à 120 images par seconde : deux fois plus de travail et de chauffe pour rien. Une demande sur deux est laissée passer.
Écrans 60 et 90 Hz, iPhone (Safari est calé à 60) et ordinateurs : rien ne change.
Le bilan de fin de journée est flouté comme les menus : la ville derrière lui est dessinée 10 fois par seconde comme derrière eux, au lieu de 60 (?voile=0 pour couper, témoin déjà en place).
Définition du téléphone plafonnée à 1,3 au lieu de 1,6 (choix de Thomas, 27.12 à 16h25, après essai des deux sur son iPhone). ?def=1.6 pour la définition d'avant.
Usage : python3 tools/patch_v310_325_cadence.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "function cad60(" in s:
    print("déjà posé"); sys.exit(0)
a = "function loop(now) {\n  requestAnimationFrame(loop);"
assert s.count(a) == 1
s = s.replace(a, r'''/* V310.325 · écran 120 Hz : au moins 40 % des 90 dernières demandes arrivent à moins de 10,5 ms l'une de l'autre · une demande venue moins de 14 ms après la dernière image est alors laissée passer */
const CAD60 = { on: TOUCH_DEV() && !/[?&]cad60=0(&|$)/.test(location.search), l: 0, r: 0, n: 0, c: 0, vite: false, saut: 0 };
function cad60(now) { const C = CAD60; if (!C.on) return false; const d = now - C.l; C.l = now; if (d > 0 && d < 10.5) C.c++; if (++C.n >= 90) { C.vite = C.c >= 36; C.n = 0; C.c = 0; } if (C.vite && now - C.r < 14) { C.saut++; return true; } C.r = now; return false; }
function loop(now) {
  if (cad60(now)) { requestAnimationFrame(loop); loop.beat = performance.now(); return; }
  requestAnimationFrame(loop);''')
b = 'if (!VOILE.on || !G.started || G.map3d || !(G.mode === "email" || G.mode === "menu" || G.mode === "card")'
assert s.count(b) == 1
s = s.replace(b, b[:-1] + ' || G.mode === "bilan")')
c = 'fine ? 2 : LIGHT ? 1.2 : 1.6, window.devicePixelRatio || 1,'
assert s.count(c) == 1
s = s.replace(c, 'fine ? 2 : LIGHT ? 1.2 : DEFT || 1.3, window.devicePixelRatio || 1,').replace("function PR_MAX() {", """var DEFT = (m => m ? Math.min(1.6, Math.max(1, +m[1])) : 1.3)(/[?&]def=(1(?:\\.\\d+)?)(?:&|$)/.exec(location.search)); /* V310.325 (choix de Thomas, 27.12 à 16h25) : 1,3 sur téléphone · ?def=1.6 pour la définition d avant */
function PR_MAX() {""", 1)
open(f, "w", encoding="utf-8").write(s); print("posé")
