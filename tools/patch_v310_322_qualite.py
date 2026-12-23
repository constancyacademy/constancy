# V310.322 · L0d · qualité automatique sur ordinateur : elle vise 60 i/s sans toucher à ce qui se voit
#   Mesures du • Testeur sur l'iMac (V310.321, 23.12.2026 12h50 et 13h00) : en conduite, la qualité automatique retirait tour à tour la vue, la couleur
#   et le halo, « qui se voient tout de suite et ne rapportent presque rien », et gardait les 4,2 Mpx. En dessous de 4,2 Mpx, nettement moins d'images ratées.
#   Sa demande : « Définition par petits pas jusqu'à 1,4 d'abord, couleur jamais retirée, halo en dernier. »
#   Sur ordinateur (pointeur fin) seulement. Téléphones : rien ne change.
#     1. Ordre de baisse : définition par pas de 0,125 jusqu'à 1,4 (sans essai : sur un écran Retina la différence ne se voit pas, et seulement quand
#        ce n'est pas le calcul qui freine) · distance de vue · définition jusqu'à 1,0 puis jusqu'au plancher · halo en tout dernier.
#     2. La couleur n'est plus jamais retirée (elle se calcule dans le rendu depuis la 321 et ne coûte presque rien).
#     3. Déclenchement : comme avant sous 52 i/s, et aussi sous 57 i/s quand plus de 8 % des images dépassent 19 ms (images ratées régulières,
#        soit environ 55 i/s tenus) · un à-coup isolé (entrée dans un quartier) ne compte plus comme une lenteur.
#     4. Un cran essayé est gardé s'il rapporte 8 % (comme avant) ou si les 60 i/s sont atteints.
#     5. Ordre de remontée (6 s stables) : halo, définition jusqu'à 1,4, vue, définition complète, par pas de 0,125.
#        Annuler un cran remonté n'est plus compté comme un essai (il était rétabli si la fluidité ne remontait pas aussitôt : 3 changements en 4 s).
#     6. Un cran remonté qui fait retomber la fluidité est annulé et devient le plafond (comme avant) : sa mise à l'épreuve de 15 s ne compte
#        que le temps passé à rouler (à l'arrêt tout est fluide : la qualité remontait puis retombait à chaque départ).
#     7. Un à-coup de chargement (image de plus de 250 ms : nouveau jour, entrée dans un quartier) n'est plus compté comme une lenteur :
#        la mesure repart 2,5 s après, 3 fois de suite au plus (au-delà, c'est la machine qui est lente, la mesure reprend).
#     8. Le halo annulé pendant sa mise à l'épreuve n'est plus coupé pour toute la partie : il est réessayé après 30 s, 1 min, 2 min puis 4 min
#        de jeu fluide, et ne reste coupé qu'au 5e échec (demande du • Testeur, 23.12 13h59).
#   Compteur ?fps=1 : inchangé. Statistique ajoutée : « qualite-pc-def » (un pas de définition sur ordinateur).
# usage : python3 tools/patch_v310_322_qualite.py index.html (base : V310.321)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# images lentes de la fenêtre de mesure (plus de 19 ms)
rep('PF.t += (now - (PF.last || now)) / 1000; PF.last = now; PF.n++;',
    '{ const e_ = now - (PF.last || now), D_ = PF.fine == null ? (PF.fine = !!(window.matchMedia && matchMedia("(pointer:fine)").matches)) : PF.fine; if (D_ && e_ > 250 && (PF.hitN || 0) < 3) { PF.hitN = (PF.hitN || 0) + 1; PF.hold = now + 2500; } /* V310.322 (L0d · • Testeur, 23.12 13h59 : « un à-coup de chargement (nouveau jour) ne doit pas couper le halo pour toute la partie ») : sur ordinateur, une image de plus de 250 ms est un chargement, pas une lenteur · la mesure repart 2,5 s après, 3 fois de suite au plus */ if (D_ && now < (PF.hold || 0)) { PF.t = 0; PF.n = -1; PF.sl = 0; } else { PF.t += e_ / 1000; if (e_ > 19) PF.sl = (PF.sl || 0) + 1; } } PF.last = now; PF.n++;')
rep('PF.bad = fps < (TEL_ ? (PF.c30 ? 25 : 40) : 52) ? (PF.bad || 0) + 1 : 0;',
    'PF.bad = (TEL_ ? fps < (PF.c30 ? 25 : 40) : fps < 52 || (fps < 57 && (PF.sl || 0) > PF.n * 0.08)) ? (PF.bad || 0) + 1 : 0; /* V310.322 (L0d) : sur ordinateur, lent aussi sous 57 i/s quand plus de 8 % des images dépassent 19 ms (images ratées régulières, pas un à-coup isolé) */ if (!PF.bad) PF.hitN = 0;')
rep('if (fps < T0.f * 1.08) {', 'if (fps < T0.f * 1.08 && fps <= 58.5) { /* V310.322 : un cran qui amène à 60 i/s est gardé */')
rep('if (PF.skip.vk && PF.skip.ng && PF.skip.fx && PF.skip.pr) PF.deskLock = 1;', 'if (PF.skip.vk && PF.skip.fx && PF.skip.pr) PF.deskLock = 1;')
rep('if (DESK && PF.deskLock) PF.bad = 0;',
    'if (DESK && PF.up && G.started && !G.onFoot && G.car && Math.abs(G.car.v) > 8) PF.up.d = (PF.up.d || 0) + PF.t; /* V310.322 : la mise à l\'épreuve d\'un cran remonté ne compte que le temps passé à rouler */ if (DESK && PF.deskLock) PF.bad = 0;')
rep('if (PF.up && now - PF.up.t < 15000) { const u = PF.up; PF.up = null; if (u.vk) { G.viewK = u.vk; PF.vkCap = u.vk; } else if (u.grade) { cv.classList.add("nograde"); PF.gradeLock = 1; }',
    'if (PF.up && (DESK ? (PF.up.d || 0) < 15 : now - PF.up.t < 15000)) { const u = PF.up; PF.up = null; if (DESK) PF.noTrial = 1; /* V310.322 : annuler un cran remonté n\'est pas un essai (il redevenait le cran d\'avant si la fluidité ne remontait pas aussitôt) */ if (u.vk) { G.viewK = u.vk; PF.vkCap = u.vk; } else if (u.grade) { if (!DESK) { cv.classList.add("nograde"); PF.gradeLock = 1; } }')
rep('else if ((G.viewK || 1) > 0.56 && !SK("vk")) {',
    'else if (DESK && PF.pr > Math.max(lo, 1.4) + 0.01 && (loop.cpu || 0) < 12.5) { PF.pr = Math.max(lo, 1.4, PF.pr - 0.125); renderer.setPixelRatio(PF.pr); fxSize(); PF.noTrial = 1; try { stat("qualite-pc-def"); } catch (e) {} } /* V310.322 (L0d · mesure du • Testeur sur l\'iMac, 23.12 13h00 : sous 4,2 Mpx, nettement moins d\'images ratées · la vue, la couleur et le halo se voyaient tout de suite et ne rapportaient presque rien) : sur ordinateur, la définition d\'abord, par petits pas jusqu\'à 1,4, et seulement quand ce n\'est pas le calcul qui freine */\n        else if ((G.viewK || 1) > 0.56 && !SK("vk")) {')
rep('else if ((PF.fine == null ? (PF.fine = !!(window.matchMedia && matchMedia("(pointer:fine)").matches)) : PF.fine) && !cv.classList.contains("nograde") && !SK("ng")) cv.classList.add("nograde"); /* V310.114 : sur ordinateur, le filtre CSS plein écran part en premier */',
    '/* V310.322 (L0d) : sur ordinateur, la couleur n\'est plus jamais retirée (elle se calcule dans le rendu depuis la 321) */')
rep('else if (FXR.on && PF.pr <= 1.5 + 0.01 && !SK("fx")) { FXR.on = false; FXR.auto = true; }',
    'else if (!DESK && FXR.on && PF.pr <= 1.5 + 0.01 && !SK("fx")) { FXR.on = false; FXR.auto = true; }')
rep('else if (FXR.on && !SK("fx")) { FXR.on = false; FXR.auto = true; }\n        else if (PF.pr > lo + 0.01 && !SK("pr")) {',
    'else if (DESK && PF.pr > lo + 0.01 && !SK("pr")) { PF.pr = Math.max(lo, PF.pr - 0.125); renderer.setPixelRatio(PF.pr); fxSize(); } /* V310.322 : sur ordinateur, le halo part en tout dernier */\n        else if (FXR.on && !SK("fx")) { FXR.on = false; FXR.auto = true; }\n        else if (PF.pr > lo + 0.01 && !SK("pr")) {')
rep('else if (fps < 36 && !cv.classList.contains("nograde")) cv.classList.add("nograde"); }',
    'else if (!DESK && fps < 36 && !cv.classList.contains("nograde")) cv.classList.add("nograde"); }')
rep('if (cv.classList.contains("nograde") && !PF.gradeLock) { cv.classList.remove("nograde"); PF.up = { t: now, grade: 1 }; } else if (PF.pr < Math.min(1.0, PF.cap || 9) - 0.01) {',
    'if (cv.classList.contains("nograde") && !PF.gradeLock) { cv.classList.remove("nograde"); PF.up = { t: now, grade: 1 }; } else if (DESK) { /* V310.322 (L0d) : remontée dans l\'ordre inverse de la baisse, par petits pas */ const up = v => { PF.up = { t: now, pr: PF.pr }; PF.pr = v; renderer.setPixelRatio(PF.pr); fxSize(); }, c9 = PF.cap || 9;\n          if (FXR.fail && FXR.auto && !FXR.on && PF.fxN && PF.fxN <= 4 && !GR.fail && now - PF.fxT > 30000 * Math.pow(2, PF.fxN - 1)) FXR.fail = false; /* V310.322 : un halo annulé est réessayé après 30 s, 1 min, 2 min puis 4 min, quand le jeu est fluide · au 5e échec seulement il reste coupé pour la partie */ if (FXR.auto && !FXR.on && !FXR.fail) { PF.up = { t: now, fx: 1 }; FXR.on = true; FXR.auto = false; } else if (PF.pr < Math.min(1.4, hi, c9) - 0.01) up(Math.min(1.4, hi, c9, PF.pr + 0.125)); else if ((G.viewK || 1) < Math.min(1, PF.vkCap || 1) - 0.01) { PF.up = { t: now, vk: G.viewK }; G.viewK = Math.min(1, PF.vkCap || 1, G.viewK + 0.15); } else if (PF.pr < Math.min(hi, c9) - 0.01) up(Math.min(hi, c9, PF.pr + 0.125)); }\n        else if (PF.pr < Math.min(1.0, PF.cap || 9) - 0.01) {')
rep('else if (u.fx) { FXR.on = false; FXR.auto = true; FXR.fail = true; }',
    'else if (u.fx) { FXR.on = false; FXR.auto = true; FXR.fail = true; if (DESK) { PF.fxN = (PF.fxN || 0) + 1; PF.fxT = now; } /* V310.322 : sur ordinateur, ce verrou du halo n\'est plus définitif dès le 1er échec (voir la remontée) */ }')
rep('if (SNAP0 && !PF.trial && (renderer.getPixelRatio() < SNAP0.pr - 0.01 ||',
    'if (SNAP0 && !PF.trial && !PF.noTrial && (renderer.getPixelRatio() < SNAP0.pr - 0.01 ||')
rep('PF.t = 0; PF.n = 0; } }', 'PF.t = 0; PF.n = 0; PF.sl = 0; PF.noTrial = 0; } }')
open(p, "w", encoding="utf-8").write(s)
print("ok")
