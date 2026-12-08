# V310.214a · 🔴 Playgama (Directeur 8/12 2h55, Expert marketing 1h40) : barre figée vers 82 % tant que la pub de lancement de Playgama est ouverte
# Pendant une pub plein écran, la plateforme masque notre cadre : le navigateur ralentit alors ses minuteries (une par seconde) sans que la page soit « cachée »,
# et la construction de la ville (une tranche par setTimeout) n'avance presque plus. Correctif : si une tranche attend plus de 200 ms son tour, les 3 s suivantes
# passent par MessageChannel (jamais ralenti), comme quand la page est cachée · seulement avant l'entrée en jeu (en roulant, porte conduite : jamais) · la ville finit de se construire pendant la pub, le jeu est prêt à sa fermeture · stat construction-ralentie
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = """if (document.hidden && typeof MessageChannel === "function") { const ch = new MessageChannel(); ch.port1.onmessage = () => { ch.port1.close(); go(); }; ch.port2.postMessage(0); BWS.h = (BWS.h || 0) + 1; } else setTimeout(go, 0); });"""
assert s.count(a) == 1
s = s.replace(a, """if ((document.hidden || (performance.now() < (BWS.mc || 0) && G.mode !== "play")) && typeof MessageChannel === "function") { const ch = new MessageChannel(); ch.port1.onmessage = () => { ch.port1.close(); go(); }; ch.port2.postMessage(0); BWS.h = (BWS.h || 0) + 1; } else { const q = performance.now(); setTimeout(() => { if (performance.now() - q > 200 && G.mode !== "play") { BWS.mc = performance.now() + 3000; if (!BWS.ms) { BWS.ms = 1; try { stat("construction-ralentie"); } catch (e) {} } } go(); }, 0); } }); /* V310.214a : minuteries ralenties (cadre masqué par une pub) → MessageChannel 3 s */""")
open(p, "w", encoding="utf-8").write(s); print("214a ok")
