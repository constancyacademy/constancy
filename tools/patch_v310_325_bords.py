#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · BORDS1 : bords noirs après une rotation, vus par Thomas sur constancy.fr (27.12, capture [2] : application installée, bande de 62 points).
· C'est un défaut d'iOS connu et ouvert chez Apple (WebKit 313800 et 336512, iOS 26 et 27) : après une rotation, la page de l'application installée est plus courte que l'écran.
  Aucun correctif publié ne marche à coup sûr. Ici, trois gestes sans risque, sur iPhone seulement :
  1. après chaque rotation ou retour dans le jeu, on compare la page à l'écran, et s'il manque un bord on redemande le plein écran (balise viewport), trois fois au plus,
  2. on vérifie que l'image 3D a bien la taille de la page (relevé parfois trop tôt),
  3. s'il reste une bande, elle prend la couleur de la nuit du jeu au lieu du noir.
· Une étape au tableau dit s'il reste une bande, avec sa taille.
?bords=0 pour couper. Usage : python3 tools/patch_v310_325_bords.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const BRD = {" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("""clearTimeout(RSZ); RSZ = setTimeout(rszUtile, 420); });
""", r"""clearTimeout(RSZ); RSZ = setTimeout(rszUtile, 420); });
/* V310.325 (BORDS1) · iPhone : après une rotation, la page peut rester plus petite que l'écran (défaut d'iOS, WebKit 313800 et 336512) · on redemande le plein écran, et la bande qui reste n'est plus noire · ?bords=0 */
const BRD = { on: !/[?&]bords=0\b/.test(location.search) && /iPhone/.test(navigator.userAgent), app: !!navigator.standalone, t: 0, n: 0, dit: false };
function brdManque() { const L = Math.max(window.screen.width, window.screen.height), S = Math.min(window.screen.width, window.screen.height), w = window.innerWidth, h = window.innerHeight, d = w > h, ok = v => v > 20 && v < 160 ? Math.round(v) : 0; return { w: ok((d ? L : S) - w), h: BRD.app ? ok((d ? S : L) - h) : 0 }; }   /* dans un onglet Safari, la hauteur est prise par ses barres : rien à corriger */
function brdVoir() { BRD.t = 0; const a = document.activeElement; if (ZPG.z || (a && /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName))) return;   /* clavier ouvert ou page zoomée : pas maintenant */
  if (renderer && camera && Math.abs(camera.aspect - window.innerWidth / window.innerHeight) > 0.004) resize();
  const g = brdManque(), m = document.querySelector('meta[name="viewport"]'); document.documentElement.classList.toggle("bande", !!(g.w || g.h)); if (!g.w && !g.h) return;
  if (m && BRD.n < 3) { BRD.n++; const c = m.content; m.content = c.replace("viewport-fit=cover", "viewport-fit=auto"); requestAnimationFrame(() => { m.content = c; brdDans(500); }); return; }
  if (!BRD.dit) { BRD.dit = true; try { stat("bande-" + (BRD.app ? "app" : "web") + "-" + g.w + "x" + g.h); } catch (e) {} } }
function brdDans(ms) { clearTimeout(BRD.t); BRD.t = setTimeout(brdVoir, ms); }
if (BRD.on) { const st = document.createElement("style"); st.textContent = "html.bande,html.bande body{background:#1a0b36}"; document.head.appendChild(st);
  const re = () => { BRD.n = 0; brdDans(900); }; window.addEventListener("orientationchange", re); window.addEventListener("pageshow", re); document.addEventListener("visibilitychange", () => { if (!document.hidden) re(); }); re(); }
""")
open(f, "w", encoding="utf-8").write(s); print("posé")
