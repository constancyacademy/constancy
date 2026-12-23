#!/usr/bin/env python3
# • Développeur · Multijoueur · V310.323 · GIVRE DU PARE-BRISE (constats du • Réalisateur, 23.12.2026, partie en vertical)
# usage : python3 tools/patch_v310_323_givre.py index.html   (rejouable : « déjà posé »)   témoin : ?givre2=0
# 1. le givre passe derrière les boutons, la mini-carte et les textes : il est sur la vitre, pas sur l'interface
# 2. après la carte ou la pause, le givre ne revient pas et la clim reste allumée · il revient toujours quand on repasse en vue intérieure (V310.266)
# 3. pendant la descente depuis la carte, ni givre ni bouton A/C dans le ciel
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "const GIV2 = " in s: print("givre : déjà posé"); sys.exit(0)
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:110]); s = s.replace(a, b)

rep("const XWS = { g: null,", "const GIV2 = !/[?&]givre2=0\\b/.test(location.search); /* V310.323 : givre sous l'interface, clim qui reste allumée après la carte · ?givre2=0 remet l'ancien comportement */\nconst XWS = { g: null,")
rep("document.body.appendChild(fr); XWS.fr = fr;", "{ const hd = GIV2 && document.getElementById(\"glare\"); if (hd) { fr.style.zIndex = \"0\"; hd.parentNode.insertBefore(fr, hd); } else document.body.appendChild(fr); } XWS.fr = fr;")
rep("if (performance.now() - (XWS.last || 0) > 350) XWS.on = false;", "{ const gap = performance.now() - (XWS.last || 0); if (gap > 350) { if (GIV2 && XWS.on && !XWS.vu) XWS.f0 += gap; else XWS.on = false; } XWS.vu = false; }")
rep("function xwsOff() { ", "function xwsMasque() { if (ACB.g) ACB.g.visible = false; if (XWS.fr && XWS.fo) { XWS.fr.style.opacity = 0; XWS.fo = 0; } clearTimeout(XWS.to); }\nfunction xwsOff() { if (!XWS.hit && GIV2) { if (G.mode !== \"play\") { xwsMasque(); return; } XWS.vu = true; } ")
if s.count("if (!/[?&]descente=0/.test(location.search)) {"):
    rep("[cockpit, pCockpit, NCK].forEach(o => { if (o) o.visible = false; }); vinHide(); fpHands(false, dt);", "[cockpit, pCockpit, NCK].forEach(o => { if (o) o.visible = false; }); if (GIV2) xwsMasque(); vinHide(); fpHands(false, dt);")
open(p, "w", encoding="utf-8").write(s); print("givre : posé", len(s))
