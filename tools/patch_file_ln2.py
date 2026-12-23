#!/usr/bin/env python3
# FILE · LN2 · Zoom et dézoom en avion, molette qui change de vue sur ordinateur
# Usage : python3 tools/patch_file_ln2.py index.html
# Demande : Thomas, Gameplay · Jour 2 (10:29 « les vues qui bug un peu, j'ai l'impression qu'on ne peut pas changer »,
# 13:14 « un gros problème au niveau de la vue, on peut pas la changer »), redite le 23.12. Fiche S1 du Réalisateur.
# Avant : En avion, la caméra extérieure ignorait la vue choisie (proche, moyenne et lointaine donnaient la même image).
# Après : Recul, hauteur et retard du suivi × 0,65 (proche), × 1 (moyenne, l'image d'avant), × 1,7 (lointaine). La caméra
# glisse d'une vue à l'autre (suivi déjà amorti). Sur ordinateur, la molette change de vue pour tous les véhicules et à pied.
# Témoin : ?ln2=0 remet l'ancienne caméra et retire la molette. 0 dessin de plus, 0 texte neuf.
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "FILE · LN2" in s:
    print("LN2 : déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# 1. Le témoin, juste après isPlane (défini bien avant la caméra et les gestes)
rep('const isPlane = k => !!(RIDES[k] && RIDES[k].plane);',
    'const isPlane = k => !!(RIDES[k] && RIDES[k].plane);\n'
    r'const LN2 = !/[?&]ln2=0\b/.test(location.search), LN2_K = [0.65, 1, 1.7]; /* FILE · LN2 (Thomas, Gameplay · Jour 2 : « un gros problème au niveau de la vue, on peut pas la changer ») : en avion, l' + "'" + r'œil, la touche V, le pincement et la molette changent vraiment de vue · recul et hauteur × 0,65 (proche), × 1 (moyenne, comme avant), × 1,7 (lointaine) · ?ln2=0 remet l' + "'" + r'ancienne caméra */')

# 2. La caméra extérieure de l'avion lit la vue choisie
rep('const c = G.car, big = RIDES[G.ride.kind].big, back = (big ? 78 : 22) + c.v * 0.12, up = (big ? 22 : 6) + Math.max(0, -c.pitch) * 6, lY = G.lookYaw || 0,',
    'const c = G.car, big = RIDES[G.ride.kind].big, zk = LN2 ? LN2_K[Math.min(G.camView || 0, 2)] : 1, back = ((big ? 78 : 22) + c.v * 0.12) * zk, up = ((big ? 22 : 6) + Math.max(0, -c.pitch) * 6) * zk, lY = G.lookYaw || 0,')

# 2 bis. Le suivi garde la même proportion dans les 3 vues (sans ça, à pleine vitesse, le retard de la caméra écrase l'écart entre les vues)
rep('comme en voiture */\n    const k = G.snapCam ? 1 : 1 - Math.exp(-dt * 3.5); G.snapCam = false;',
    'comme en voiture */\n    const k = G.snapCam ? 1 : 1 - Math.exp(-dt * 3.5 / zk); G.snapCam = false;')

# 3. La molette, dans le bloc du pincement (même ordre : intérieure, proche, moyenne, lointaine)
rep('  window.addEventListener("touchend", e => { if (e.touches.length < 2) pz = null; }, { passive: true }); }',
    '  window.addEventListener("touchend", e => { if (e.touches.length < 2) pz = null; }, { passive: true });\n'
    '  /* FILE · LN2 : sur ordinateur, la molette change de vue (vers l\'avant = plus près, vers l\'arrière = plus loin), pour tous les véhicules et à pied, un cran par geste · jamais dans un menu, sur la carte ni en mode photo */\n'
    '  if (LN2) { let wa = 0, wl = 0, wk = 0; window.addEventListener("wheel", e => { if (G.mode !== "play" || !G.started || G.map3d || e.ctrlKey || !screen.classList.contains("hidden") || document.body.classList.contains("photo") || (typeof CINE !== "undefined" && CINE.on)) return; const tg = e.target; if (tg && tg.closest && tg.closest("input, textarea, select, [data-out], .phone")) return; e.preventDefault(); const nw = performance.now(); if (nw < wk) { wa = 0; return; } if (nw - wl > 250) wa = 0; wl = nw; wa += e.deltaY * (e.deltaMode === 1 ? 33 : e.deltaMode === 2 ? 300 : 1); if (Math.abs(wa) < 50) return; const i = ORDER.indexOf(G.camView || 0), j = Math.max(0, Math.min(3, i + (wa > 0 ? 1 : -1))); wa = 0; wk = nw + 300; if (j !== i) setV(ORDER[j]); }, { passive: false }); } }')

open(p, "w", encoding="utf-8").write(s)
print("LN2 : posé (4 remplacements) · témoin ?ln2=0")
