# V310.242b · THOMAS (MODIFICATION, en gras, 10/12) : « C'est assez flouté… un peu pixelisé… pas très beau sur ordinateur · il faut vraiment pas perdre en qualité »
# Cause : sur ordinateur, sous 52 i/s, la qualité automatique coupait l'étalonnage (image plus terne), la lueur, puis descendait la définition jusqu'à 1,0
# (sur l'iMac Retina : moitié de la définition de l'écran). Sur une machine limitée par le processeur (iMac ~25 i/s), ça ne fait pas gagner d'images : on perdait la netteté pour rien.
# Correctif (ordinateur seulement, téléphones inchangés) : chaque cran retiré est un ESSAI. 2 s plus tard, s'il n'a pas fait gagner au moins 8 % d'images,
# tout revient comme avant (définition, étalonnage, lueur, distance de vue) et la qualité n'est plus jamais baissée pendant la partie. Stat qualite-pc-garde ou qualite-pc-baisse.
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

a = 'PF.bad = fps < 52 ? (PF.bad || 0) + 1 : 0;'
b = a + (' /* V310.242b */ const DESK = PF.fine == null ? (PF.fine = !!(window.matchMedia && matchMedia("(pointer:fine)").matches)) : PF.fine;'
         ' if (DESK && PF.trial) { const T0 = PF.trial; PF.trial = null; if (fps < T0.f * 1.08) { const S0 = T0.s; PF.pr = S0.pr; PF.cap = Math.max(PF.cap || 0, S0.pr); renderer.setPixelRatio(S0.pr); fxSize(); cv.classList.toggle("nograde", S0.ng); if (S0.fx && !FXR.fail) { FXR.on = true; FXR.auto = false; } G.viewK = S0.vk; PF.vkCap = Math.max(PF.vkCap || 0, S0.vk); PF.up = null; PF.deskLock = 1; try { stat("qualite-pc-garde"); } catch (e) {} } else { try { stat("qualite-pc-baisse"); } catch (e) {} } }'
         ' if (DESK && PF.deskLock) PF.bad = 0; const SNAP0 = DESK && !PF.deskLock ? { pr: renderer.getPixelRatio(), ng: cv.classList.contains("nograde"), fx: !!FXR.on, vk: G.viewK || 1 } : null;')
rep(a, b)
a = '\n      PF.t = 0; PF.n = 0; } }'
b = ('\n      if (SNAP0 && !PF.trial && (renderer.getPixelRatio() < SNAP0.pr - 0.01 || (!SNAP0.ng && cv.classList.contains("nograde")) || (SNAP0.fx && !FXR.on) || (G.viewK || 1) < SNAP0.vk - 0.01)) PF.trial = { f: fps, s: SNAP0 }; /* V310.242b : un cran retiré sur ordinateur est un essai */'
     + a)
rep(a, b)
open(p, "w", encoding="utf-8").write(s); print("242b ok")
