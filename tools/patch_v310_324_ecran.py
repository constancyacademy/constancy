#!/usr/bin/env python3
"""V310.324 · Écran d'e-mail, téléphone et menus ouverts en roulant : 23 à 33 i/s sur l'iMac (• Testeur, 23.12.2026)
Avant : sous un panneau, toute l'image 3D est redessinée à chaque image, puis floutée en plein écran par le navigateur (fond flouté de #screen).
Après : l'aspect ne change pas (même flou, même voile), mais la ville floutée derrière est redessinée 10 fois par seconde au lieu de 60.
Aussi : le temps passé dans un menu, ou onglet caché, ne compte plus comme une lenteur (au retour, la vue, le halo et la définition baissaient pour rien).
Témoin : ?voile=0. Usage : python3 tools/patch_v310_324_ecran.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const VOILE = {" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:120])
    s = s.replace(a, b)

rep("function renderFrame0x() { if (window.__norender) return; ", """/* V310.324 : ville floutée derrière un panneau (e-mail, téléphone, menus) · 10 images par seconde suffisent sous le flou et le voile · jamais si la 3D se voit nettement (carte, miroir, gym, accueil) · témoin ?voile=0 */
const VOILE = { on: !/[?&]voile=0/.test(location.search), k: "", ok: false, t: 0, n: 0, sk: 0, ct: 0 };
function voileSaute() { if (!VOILE.on || !G.started || G.map3d || !(G.mode === "email" || G.mode === "menu" || G.mode === "card") || screen.classList.contains("hidden") || (typeof MIR !== "undefined" && MIR.on) || (typeof CINE !== "undefined" && CINE.on) || (DREAM && DREAM.on)) { VOILE.k = ""; VOILE.ok = false; return false; }
  const now = performance.now(), k = screen.className + "|" + document.body.className; if (k !== VOILE.k || now - VOILE.ct > 500) { VOILE.ct = now; if (k !== VOILE.k) { VOILE.k = k; VOILE.n = 0; } const c = getComputedStyle(screen), q = c.backdropFilter || c.webkitBackdropFilter || ""; VOILE.ok = /blur\\((?:[6-9]|\\d\\d)/.test(q); }
  if (!VOILE.ok || VOILE.n++ < 3) { VOILE.t = now; return false; } if (now - VOILE.t < 95) { VOILE.sk++; return true; } VOILE.t = now; return false; }
function renderFrame0x() { if (window.__norender) return; if (voileSaute()) return; """)
rep("""  if ((G.mode === "play" || G.mode === "title") && !window.__virtOn) { const PF = loop.pf""", """  if (VOILE.on && loop.pf && !(G.mode === "play" || G.mode === "title")) { loop.pf.last = now; loop.pf.t = 0; loop.pf.n = -1; loop.pf.sl = 0; } /* V310.324 : un menu ouvert n'est pas une lenteur */
  if (VOILE.on && loop.pf && document.hidden) loop.pf.cache = 1; else if (loop.pf && loop.pf.cache) { loop.pf.cache = 0; loop.pf.last = now; loop.pf.t = 0; loop.pf.n = -1; loop.pf.sl = 0; }
  if ((G.mode === "play" || G.mode === "title") && !window.__virtOn) { const PF = loop.pf""")
open(f, "w", encoding="utf-8").write(s)
print("posé")
