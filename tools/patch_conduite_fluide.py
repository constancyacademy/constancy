# Correctif « conduite fluide » (expert jeu, 6/12 17h45) · après V310.199 (branche wip-189-fin-chargement 7c28c40)
# Le joueur roule ou marche → 4 ms de travail au plus PAR IMAGE, puis on attend l'image suivante (requestAnimationFrame)
# Le joueur est arrêté, sur un écran (G.mode différent de "play") ou la page cachée → chemin d'avant (morceaux de BWS.lim = 30 ms)
# Même tirage au sort, mêmes objets, même ordre : même ville. Seule la vitesse de construction change.
# Usage : python3 tools/patch_conduite_fluide.py index.html
import sys
src = sys.argv[1]; s = open(src, encoding="utf-8").read()
a = 'const bwSlice = (ms = 120) => (performance.now() - BWS.t > (BWS.lim || ms) ? bwYield() : null); /* V310.195 : en jeu, morceaux de 30 ms */'
b = ('const bwMoving = () => { try { if (typeof G === "undefined" || G.mode !== "play" || document.hidden) return false; return G.onFoot ? (!!G.joy && Math.hypot(G.joy.x, G.joy.y) > 0.15) || Math.abs(G.me.v || 0) > 0.6 : Math.abs(G.car.v || 0) > 1.5; } catch (e) { return false; } };\n'
     'const bwYieldFrame = () => new Promise(ok => requestAnimationFrame(() => setTimeout(() => { BWS.t = performance.now(); BWS.n++; BWS.fr = (BWS.fr || 0) + 1; window.__bwN = BWS.n; window.__bwFr = BWS.fr; ok(); }, 0)));\n'
     'const bwSlice = (ms = 120) => { if (!BWS.lim) return performance.now() - BWS.t > ms ? bwYield() : null; const mv = bwMoving(), d = performance.now() - BWS.t; return d > (mv ? 4 : BWS.lim) ? (mv ? bwYieldFrame() : bwYield()) : null; }; /* conduite fluide (expert, 6/12) : en jeu, 4 ms par image quand le joueur bouge, 30 ms à l\'arrêt ou sur un écran */')
assert s.count(a) == 1, "bwSlice introuvable (version différente de V310.199 ?)"
s = s.replace(a, b)
a2 = 'catch (er) {} if ((i & 15) === 15) await bwSlice(); }'
assert s.count(a2) == 1, "detailsLater introuvable"
s = s.replace(a2, 'catch (er) {} if ((i & 3) === 3) await bwSlice(); }')
open(src, "w", encoding="utf-8").write(s); print("OK conduite fluide : 4 ms par image en roulant, 30 ms à l'arrêt")
