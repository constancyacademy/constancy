# V310.154 (expert jeu, 2/12 13h07) · LE TAXI TOUT DE SUITE, PUIS L'INCENDIE (tâche 6 du sprint · fuite n°3 : 5 min ou plus tombé à 10 % des arrivées CrazyGames)
# Plateformes seulement, Jour 1 seulement (coupeGoalOn) : juste après la 1re livraison, « Rattrape le taxi » (60 s, +500 $, raté +100 $) à la place
# de la livraison suivante · après la 3e livraison, l'incendie avec la citerne · puis la chaîne « Livraison suivante » reprend toute seule.
# Rien ne s'ouvre pendant une mission (j1Tick attend la fin du taxi ou du feu). Rien de neuf construit : missions existantes.
# Stats : j1-taxi, j1-feu (en plus de taxi-vu, taxi-reussi, taxi-rate, feu-vu, feu-mamie-sauvee, feu-abandon).
# Usage : python3 tools/patch_taxi_j1.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()

a = '((P.day || 1) >= 2 || (P.cars || []).includes("coupe") || G.crForce); }\nfunction txArm()'
b = '((P.day || 1) >= 2 || (P.cars || []).includes("coupe") || G.crForce || G.j1Sp); }\nfunction txArm()'
assert s.count(a) == 1, "site txEligible"; s = s.replace(a, b)

a = 'function j1Tick() { if (!G.j1Arm || G.mode !== "play" || G.mission || G.inside || CINE.on || performance.now() - G.j1Arm < 3500) return; if (!coupeGoalOn()) { G.j1Arm = 0; return; } G.j1Arm = 0; G.r3Goal = null;'
b = ('function j1Tick() { if (!G.j1Arm || G.mode !== "play" || G.mission || G.inside || CINE.on || performance.now() - G.j1Arm < 3500) return; if ((typeof TX !== "undefined" && TX.on) || (typeof FIRE !== "undefined" && FIRE.on && FIRE.st !== "done")) return; if (!coupeGoalOn()) { G.j1Arm = 0; return; } G.j1Arm = 0; G.r3Goal = null;'
     ' if (j1Spec()) return; /* V310.154 */')
assert s.count(a) == 1, "site j1Tick"; s = s.replace(a, b)

a = "function j1Tick() {"
f = ('/* V310.154 (expert jeu, 2/12, tâche 6 du sprint) : sur les plateformes, au Jour 1, le taxi juste après la 1re livraison, l\'incendie après la 3e · la chaîne reprend à la fin (j1Rearm) */\n'
     'function j1Spec() { if (!PORTAL || CREATOR || !P) return false; const n = G.j1N || 0;\n'
     '  if (n === 0 && !G.j1TxDone && !(P.tx && P.tx.day === P.day)) { if (!G.onFoot && carMesh) { G.j1Sp = 1; try { txStart(); } catch (e) {} G.j1Sp = 0; } if (TX.on) { G.j1TxDone = 1; stat("j1-taxi"); return true; } G.j1TxTry = (G.j1TxTry || 0) + 1; if (G.j1TxTry < 20) { G.j1Arm = performance.now() - 2000; return true; } G.j1TxDone = 1; stat("j1-taxi-impossible"); } /* après la cinématique, le joueur est à pied devant chez lui : on attend qu\'il remonte en voiture (30 s au plus), sinon la livraison suivante */\n'
     '  if (n === 2 && !G.j1FeuDone && !(P.fire && P.fire.day === P.day) && !(typeof CY !== "undefined" && CY.on)) { let ok = false; try { ok = fireStart(true); } catch (e) {} if (ok && FIRE.on) { G.j1FeuDone = 1; stat("j1-feu"); return true; } }\n'
     '  return false; }\n'
     'function j1Rearm() { try { if (PORTAL && coupeGoalOn()) G.j1Arm = performance.now(); } catch (e) {} }\n')
assert s.count(a) == 1, "site j1Tick def"; s = s.replace(a, f + a)

a = "P.lookCard = 1; saveNow(); let n = 0, free = 0;"
b = "P.lookCard = 1; saveNow(); G.lookWait = 1; /* V310.154 */ let n = 0, free = 0;"
assert s.count(a) == 1, "site lookCardArm"; s = s.replace(a, b)
a = "if (free >= 4) { lookCard(); return; } if (n < 240) setTimeout(go, 1000); }; setTimeout(go, 3000); }"
b = "if (free >= 4) { G.lookWait = 0; lookCard(); return; } if (n < 240) setTimeout(go, 1000); else G.lookWait = 0; }; setTimeout(go, 3000); }"
assert s.count(a) == 1, "site lookCardArm go"; s = s.replace(a, b)
a = "function j1Spec() { if (!PORTAL || CREATOR || !P) return false; const n = G.j1N || 0;"
b = a + " if (n === 0 && (G.lookWait || document.getElementById(\"lookCard\"))) { G.j1Arm = performance.now() - 2500; return true; }"
assert s.count(a) == 1, "site j1Spec look"; s = s.replace(a, b)

a = "function txEnd(ok) { const a = TX.a; TX.on = false;"
b = "function txEnd(ok) { const a = TX.a; TX.on = false; setTimeout(j1Rearm, 2500); /* V310.154 */"
assert s.count(a) == 1, "site txEnd"; s = s.replace(a, b)
a = 'G.mission || G.race || G.mode !== "play") { TX.on = false; if (TX.el) { TX.el.remove(); TX.el = null; }'
b = 'G.mission || G.race || G.mode !== "play") { TX.on = false; setTimeout(j1Rearm, 2500); /* V310.154 */ if (TX.el) { TX.el.remove(); TX.el = null; }'
assert s.count(a) == 1, "site tx annule"; s = s.replace(a, b)
a = 'function fireEnd(ok) { const sp = FIRE.sp; FIRE.st = "done";'
b = 'function fireEnd(ok) { const sp = FIRE.sp; FIRE.st = "done"; setTimeout(j1Rearm, 4000); /* V310.154 */'
assert s.count(a) == 1, "site fireEnd"; s = s.replace(a, b)

open(p, "w", encoding="utf-8").write(s); print("OK", p)

import json, os
ep = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n", "en.json")
d = json.load(open(ep, encoding="utf-8"))
d.update({
  "« Mon téléphone est resté dans le taxi, là ! »": "“I left my phone in that taxi!”",
  "« Mon téléphone est resté dans la voiture, là ! »": "“I left my phone in that car!”",
  "Rattrape-le": "Catch it", "Rattrape-la": "Catch it",
  "Au feu !": "Fire!",
  "Défi du jour : #/#.": "Today's challenge: #/#.",
  "« Mamie Josette est au #e ! » Suis la fumée noire, à # m.": "“Grandma Josette is on the #rd floor!” Follow the black smoke, # m away.",
  "et entre à pied. Mamie est au #e.": "and walk in. Grandma is on the #rd floor.",
  ": Mamie Josette sauvée par le livreur du quartier. Merci mon grand. ❤️": ": Grandma Josette saved by the neighborhood courier. Thank you, dear. ❤️",
  ": Je l'ai vu passer, il ne s'arrête jamais celui-là.": ": I saw him go by, that one never stops.",
})
json.dump(d, open(ep, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("OK", ep, len(d))
