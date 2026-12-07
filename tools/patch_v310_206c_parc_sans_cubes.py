# V310.206c (Thomas 7/12 9h54 : « aucun personnage en cube… dans le parc de Dino… gens sur les allées… les gens ne bougent pas ») :
# la foule figée du Constancy Park (230 silhouettes instanciées, « stand ») est remplacée par de vrais promeneurs animés (makeHuman, jambes qui marchent),
# autour de la place des visiteurs et sur les deux trottoirs de l'Allée des Géants (28 sur ordinateur, 14 sur téléphone), mis à jour à moins de 350 m comme les autres promeneurs.
# Si les personnages 3D ne sont pas encore chargés, on réessaie toutes les 2 s (60 s au plus) · jamais de silhouette en cube à la place.
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
a = '  if (plaza.length) crowdGroup("stand", plaza, { amp: 0.04, speed: 1.4, far: 420 }); if (allee.length) crowdGroup("stand", allee, { amp: 0.05, speed: 1.6, far: 420 }); window.__parcFoule = plaza.length + allee.length; }'
b = ('  /* V310.206c : vrais promeneurs au lieu de la foule figée */ const PH = typeof PHONE !== "undefined" && PHONE, ring = []; for (let k = 0; k <= 28; k++) { const a = k / 28 * Math.PI * 2; ring.push([hx + Math.cos(a) * 32, hz + Math.sin(a) * 32]); } const side = sd => { const pts = []; if (!E) return pts; const dx = E[0] - G0[0], dz = E[1] - G0[1], L = Math.hypot(dx, dz), ux = dx / L, uz = dz / L; for (let d = 12; d <= L - 10; d += 12) pts.push([G0[0] + ux * d - uz * sd, G0[1] + uz * d + ux * sd]); return pts; };'
     ' let tries = 0; const go = () => { if (!HQ.ready) { if (++tries < 30) setTimeout(go, 2000); return; } const rw = mulberry(4243); try { addWalkers(ring, PH ? 6 : 12, rw, { w: 5 }); const L1 = side(4.8), L2 = side(-4.8); if (L1.length > 1) addWalkers(L1, PH ? 4 : 8, rw, { w: 1.6 }); if (L2.length > 1) addWalkers(L2, PH ? 4 : 8, rw, { w: 1.6 }); window.__parcFoule = (PH ? 14 : 28); } catch (e) { console.warn("promeneurs du parc", e); } }; go(); }')
assert s.count(a) == 1, s.count(a); s = s.replace(a, b)
open(p, "w", encoding="utf-8").write(s); print("206c OK")
# Parkings du parc : toutes les places en vraies voitures 3D (plus de silhouettes en cube vues de la place ou du ciel)
s = open(p, encoding="utf-8").read()
a = 'const P3 = PARK3D.G.parc; if (P3) { P3.grp = "std"; buildParkGrp(P3); }'
b = 'const P3 = PARK3D.G.parc; if (P3) { P3.grp = "std"; P3.all = true; buildParkGrp(P3); }'
assert s.count(a) == 1, s.count(a); s = s.replace(a, b)
a = '  P3.NT = NT; P3.sets = []; parkSets(P3); P3.t = 0; }'
b = '  P3.NT = P3.all ? Math.max(NT, n) : NT; /* V310.206c : parc des dinosaures tout en vraies voitures */ P3.sets = []; parkSets(P3); P3.t = 0; }'
assert s.count(a) == 1, s.count(a); s = s.replace(a, b)
open(p, "w", encoding="utf-8").write(s); print("206c parkings OK")
