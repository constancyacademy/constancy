# V310.315 · lot G6 « Plus jamais de ralenti » (file du Planificateur, 22.12) · base main-315
#   · Avant : le temps d'une image était plafonné à 0,05 s, donc sous 20 i/s tout le jeu passait au ralenti (à 10 i/s, moitié de la vitesse).
#   · Maintenant : quand une image dure plus de 0,05 s, le jeu est calculé en 2 à 4 petits pas (0,2 s au plus), chacun de 0,05 s au plus. À 20 i/s et plus : un seul pas, mêmes appels, mêmes valeurs qu'avant.
#   · Petits pas : conduite, à pied, avion, bateau, missions, chronos, police, circulation, passants, caméra et le reste du corps de loop().
#   · Une seule fois par image, au dernier pas, avec le temps total : affichage (tableau de bord, mini-carte), squelettes et mixers d'animation, marche des passants, sons, ciel, tris de visibilité, compteurs d'images, files de construction,
#     phares de la circulation, flèches du GPS, neige au sol, feu d'artifice et vie d'ambiance (pigeons, oiseaux, cloche, avions, hélicoptère, oiseaux de plage, requins, dauphins, chiens, bateaux, joggeurs).
#   · Un petit pas en plus coûte ainsi 0,9 à 1 ms (serveur, sans rendu) contre 4,4 à 6,2 ms pour le pas complet.
#   · Garde-fou : un pas en plus n'est fait que s'il coûte moins de 30 % du temps de jeu qu'il rattrape (sinon moins de pas : le jeu ralentit un peu plutôt que de perdre des i/s). ?g6=0 coupe (témoin), ?g6=NN règle ce pourcentage pour les essais.
#     (La règle « n pas = 40 % de l'image au plus » de la conception ne protégeait pas le banc : processeur ×4 sans rendu, ville à l'arrêt, 20,4 i/s avant, 15,3 après, pour rattraper quelques millisecondes de jeu par image. Mesuré le 22.12.)
#   · Tolérance de 2 ms : une image de 50 ou 100 ms à 2 ms près (écran calé sur 20 ou 10 i/s) ne déclenche pas un pas de plus.
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# 1 · état + mesure
rep("function loop(now) {\n  requestAnimationFrame(loop);",
    "/* V310.315 · G6 (Producteur 22.12 : médiane des joueurs à 15 i/s, le jeu y tournait au ralenti) : n = pas de l'image en cours, L = dernier pas, k = nombre de pas à rattraper par ce qui ne tourne qu'une fois, c = coût d'un pas en plus (ms), p = ce qu'un pas en plus peut coûter, en part du temps de jeu qu'il rattrape, an = moyenne de pas par image, cut = images où le garde-fou a retiré des pas · ?g6=0 coupe, ?g6=NN (2 à 100) règle p en pour cent */\n"
    "const G6 = { on: true, p: 0.3, n: 1, L: true, k: 1, c: 0, an: 1, fn: 0, sn: 0, cut: 0, pt: 0 }; { const m6 = /[?&]g6=(\\d+)/.exec(location.search); if (m6) { G6.on = +m6[1] > 0; if (+m6[1] > 1) G6.p = Math.min(100, +m6[1]) / 100; } }\n"
    "function loop(now) {\n  requestAnimationFrame(loop);")

# 2 · durée réelle de l'image, pas encore plafonnée
rep("  const dt = Math.min(0.05, (now - last) / 1000 || 0); last = now;\n  if (!renderer) return;\n",
    "  const el6 = (now - last) / 1000 || 0; let dt = Math.min(0.05, el6); last = now;\n  if (!renderer) return;\n")

# 3 · nombre de pas, garde-fou, début de la boucle des petits pas
rep('  const playing = G.mode === "play";\n  if (playing) {\n    P.dayT += dt; const h = hourNow();\n',
    "  let n6 = 1; if (el6 > 0.05 && G6.on) { const tot6 = Math.min(0.2, el6); let w6 = Math.min(4, Math.ceil(tot6 / 0.05 - 0.04)); /* 0,04 : à 2 ms près, une image de 50 ou 100 ms ne déclenche pas un pas de plus (écran calé sur 20 ou 10 i/s) · garde-fou : un pas en plus n'est fait que s'il coûte moins de G6.p (30 %) du temps de jeu qu'il rattrape (50 ms, ou le reste de l'image pour le dernier) · quand il ne reste qu'un pas, un 2e pas d'essai chaque seconde garde la mesure à jour */ if (w6 > 1 && G6.c > 0) { let mx6 = 1; while (mx6 < w6 && G6.c <= Math.min(50, tot6 * 1000 - mx6 * 50) * G6.p) mx6++; if (w6 > mx6) { G6.cut++; if (mx6 < 2 && now - G6.pt > 1000) { G6.pt = now; w6 = 2; } else w6 = mx6; } } n6 = w6; dt = Math.min(0.05, tot6 / n6); }\n"
    "  G6.n = n6; G6.fn++; G6.sn += n6; G6.an += (n6 - G6.an) * 0.05; FPSL.pas = G6.an;\n"
    "  for (let i6 = 1; i6 <= n6; i6++) { const L6 = i6 === n6, dT6 = L6 ? dt * n6 : dt, t6 = L6 ? 0 : performance.now(); G6.L = L6; G6.k = L6 ? n6 : 0; /* L6 : dernier pas (le seul à 20 i/s et plus) · dT6 : temps total de l'image pour ce qui ne tourne qu'une fois */\n"
    '  const playing = G.mode === "play";\n  if (playing) {\n    P.dayT += dt; const h = hourNow();\n')

# 4 · une seule fois par image (dernier pas)
rep("  try { psdkTick(); } catch (e) {}\n", "  if (L6) try { psdkTick(); } catch (e) {}\n")
rep("  if (G.started && P) { applySky(hourNow()); updateHud(dt); drawMinimap(); updateCamera(dt, true); }\n  else { applySky(22.6); updateCamera(dt, false); }",
    "  if (G.started && P) { if (L6) { applySky(hourNow()); updateHud(dT6); drawMinimap(); } updateCamera(dt, true); }\n  else { if (L6) applySky(22.6); updateCamera(dt, false); }")
rep("  updateSound();\n  for (let i = 0; i < ANIMATED.length; i++) {", "  if (L6) updateSound();\n  if (L6) for (let i = 0; i < ANIMATED.length; i++) {")
rep("g.userData.mixer.update(dt); if (g.userData.feet) g.userData.feet(); } }", "g.userData.mixer.update(dT6); if (g.userData.feet) g.userData.feet(); } }")
rep("try { rmTick(); } catch (e) {}", "if (L6) try { rmTick(); } catch (e) {}")
rep("if ((loop.cf = (loop.cf || 0) + 1) % 15 === 0 || (CSM.cam && Math.abs(camera.position.x - CSM.cam.x) + Math.abs(camera.position.y - CSM.cam.y) + Math.abs(camera.position.z - CSM.cam.z) > 60)) cullChunks();",
    "if (L6 && ((loop.cf = (loop.cf || 0) + 1) % 15 === 0 || (CSM.cam && Math.abs(camera.position.x - CSM.cam.x) + Math.abs(camera.position.y - CSM.cam.y) + Math.abs(camera.position.z - CSM.cam.z) > 60))) cullChunks();")
rep("syncAllRigs(dt); if (MIR.on && MIR.ik && MIR.me) {", "if (L6) syncAllRigs(dT6); if (L6 && MIR.on && MIR.ik && MIR.me) {")
rep("if (G.para && meMesh && paraMesh && paraMesh.userData.riser) {", "if (L6 && G.para && meMesh && paraMesh && paraMesh.userData.riser) {")
rep("fpsTick(dt); try { distCull(dt); rgnFrustum(); } catch (e) {}", "if (L6) fpsTick(dT6); if (L6) try { distCull(dT6); rgnFrustum(); } catch (e) {}")
rep("envUpdate(); try { janTick(); } catch (e) {}", "if (L6) envUpdate(); if (L6) try { janTick(); } catch (e) {}")

# 5 · fin de la boucle des petits pas (coût mesuré sur les pas en plus), puis une seule image
rep(" renderFrame();\n}\n\n/* ============ Commandes ============ */",
    " if (t6) { const m6 = performance.now() - t6; G6.c = G6.c ? G6.c + (m6 - G6.c) * (m6 < G6.c ? 0.5 : 0.1) : m6; /* descend vite, monte lentement : un à-coup isolé ne retire pas de pas */ } }\n  G6.L = true; G6.k = 1; /* hors de la boucle des petits pas : valeurs neutres */\n  renderFrame();\n}\n\n/* ============ Commandes ============ */")

# 6 · dans la vie de la ville (qui reste en petits pas : circulation, passants, chocs avec les voitures, les piliers, les passants), l'affichage pur ne tourne qu'au dernier pas, avec le temps total
#     G6.L = dernier pas, G6.k = nombre de pas de l'image (1 à 20 i/s et plus : mêmes appels, mêmes valeurs qu'avant)
rep(" updateCarLights(); updateTrafficLights();", " if (G6.L) updateCarLights(); updateTrafficLights();")  # points lumineux et faisceaux des phares
rep("if (p.photo > 0 && !p.photoDone) { animHuman(p.mesh, 0, dt); return; }", "if (p.photo > 0 && !p.photoDone) { if (G6.L) animHuman(p.mesh, 0, dt * G6.k); return; }")
rep("const ks = Math.min(2.9, Math.abs(p.speed) / 0.62); animHuman(p.mesh, ks, dt); lodSync(p.mesh, d, ks, dt); return; }",
    "const ks = Math.min(2.9, Math.abs(p.speed) / 0.62); if (G6.L) { animHuman(p.mesh, ks, dt * G6.k); lodSync(p.mesh, d, ks, dt * G6.k); } return; }")
rep("    animHuman(p.mesh, Math.abs(p.speed), dt); lodSync(p.mesh, d, Math.abs(p.speed), dt);\n  });",
    "    if (G6.L) { animHuman(p.mesh, Math.abs(p.speed), dt * G6.k); lodSync(p.mesh, d, Math.abs(p.speed), dt * G6.k); } /* V310.315 · G6 : la marche des jambes une fois par image, la position à chaque pas */\n  });")
# la vie d'ambiance (pigeons, oiseaux, cloche, avions, hélicoptère, oiseaux de plage, requins, dauphins, éclaboussures, chiens, bateaux, joggeurs) : une fois par image avec le temps total (mouvements linéaires ou bornés, aucun choc)
# ce qui porte des chocs (échangeur, poteaux, garage, dégâts…) est dans updateGuing, qui reste à chaque petit pas
rep("function updateLife(dt) {\n  if (G.mode === \"play\") { updatePigeons(dt); updateBirds(dt); }\n  updateGuing(dt); updateBell(dt);",
    "function updateLife(dt) {\n  if (!G6.L) { updateGuing(dt); return; } /* V310.315 · G6 : aux petits pas en plus, seulement ce qui porte des chocs */ const dtp6 = dt; dt *= G6.k; /* l'ambiance : une fois par image, avec le temps total */\n  if (G.mode === \"play\") { updatePigeons(dt); updateBirds(dt); }\n  updateGuing(dtp6); updateBell(dt);")
rep(" updateWeather(dt); updateFireworks(dt); try { updateHype(dt); }", " updateWeather(dt); if (L6) updateFireworks(dT6); try { updateHype(dt); }")  # étincelles du feu d'artifice : affichage
rep("updateEggs(dt); updateGpsTrail(dt); updateGarage(dt);", "updateEggs(dt); if (G6.L) updateGpsTrail(dt * G6.k); /* flèches du GPS au sol : affichage */ updateGarage(dt);")
rep("try { snowTick(dt); } catch (e) {}", "if (G6.L) try { snowTick(dt * G6.k); } catch (e) {}", 2)  # teinte et réglages de la neige (matériaux) : affichage
open(p, "w", encoding="utf-8").write(s); print("ok")
