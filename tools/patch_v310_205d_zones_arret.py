#!/usr/bin/env python3
"""V310.205d · Plus aucun gel en roulant ni sur la carte (Expert jeu, 7/12 13h30).
Plateformes (PORTAL) seulement, constancy.fr inchangé.
1) runDeferred : plus de minuterie de 2 min 30. En jeu, une zone ne part qu'à l'arrêt depuis 1,5 s (une par arrêt),
   ou à l'approche d'une zone qui a une boîte · jamais pendant la cinématique (CINE.on), la carte « Make it yours »
   (#lookCard) ni une carte de coffre (.chestc) · sur un écran hors jeu, seulement s'il reste ouvert 4 s (une par écran)
   · filet : au-delà de 8 min de jeu, une zone toutes les 20 s si la voiture roule à moins de 6 m/s.
2) ZONE_BB : boîtes de « sud » et « residence » (REG[4]), seuil d'approche 250 m (la région commence à ~530 m du départ).
3) thomasPortrait : plus de sortie « 120 s même en roulant », seulement à l'arrêt depuis 1,5 s, jamais sous une carte.
Usage : python3 tools/patch_v310_205d_zones_arret.py index.html  (s'arrête sans rien écrire si un morceau manque)
"""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
R = []
# 1) porte des zones différées
R.append(('if (G.started && G.mode === "play" && !zoneNearMe() && performance.now() - (DEFER.mv0 || (DEFER.mv0 = performance.now())) < 150000) { setTimeout(step, 500); return; }',
          'if (PORTAL ? !deferGateOk() : (G.started && G.mode === "play" && !zoneNearMe() && performance.now() - (DEFER.mv0 || (DEFER.mv0 = performance.now())) < 150000)) { setTimeout(step, 500); return; } if (PORTAL && G.started) { DEFER.used = 1; DEFER.lastZ = performance.now(); } /* V310.205d : plateformes, plus de minuterie, une zone par arrêt (deferGateOk) */'))
# 2) boîtes de sud et residence + seuil par zone + aides
R.append(('campagne: () => [CS.cx - CS.rx * 1.15, CS.cx + CS.rx * 1.15, CS.cz - CS.rz * 1.15, CS.cz + CS.rz * 1.15] };',
          'campagne: () => [CS.cx - CS.rx * 1.15, CS.cx + CS.rx * 1.15, CS.cz - CS.rz * 1.15, CS.cz + CS.rz * 1.15], sud: () => { const R = REG[4]; return [R.cx - R.rx, R.cx + R.rx, R.cz - R.rz, R.cz + R.rz]; }, residence: () => { const R = REG[4]; return [R.cx - R.rx, R.cx + R.rx, R.cz - R.rz, R.cz + R.rz]; } }; /* V310.205d : sud et residence (REG[4]) */ const ZONE_NEAR = { sud: 250, residence: 250 };\n'
          'const STILL = { t: 0 }; function stillMs() { try { if (typeof G === "undefined") return 0; const n = performance.now(); if (G.mode !== "play" || CINE.on || document.getElementById("lookCard") || document.querySelector(".chestc") || bwMoving()) { STILL.t = 0; return 0; } if (!STILL.t) STILL.t = n; return n - STILL.t; } catch (e) { return 0; } } /* V310.205d : temps passé à l\'arrêt, sans carte ni cinématique */\n'
          'function deferGateOk() { try { if (!G.started) return true; const n = performance.now(); if (!DEFER.g0) DEFER.g0 = n; if (CINE.on || document.getElementById("lookCard") || document.querySelector(".chestc") || document.getElementById("plLoad")) { DEFER.sc0 = 0; return false; } if (G.mode !== "play") { if (!DEFER.sc0) { DEFER.sc0 = n; DEFER.used = 0; } return !DEFER.used && n - DEFER.sc0 >= 4000; } DEFER.sc0 = 0; const sp = G.onFoot ? (bwMoving() ? 3 : 0) : Math.abs((G.car && G.car.v) || 0); if (sp >= 3) DEFER.used = 0; if (zoneNearMe()) return true; if (stillMs() >= 1500 && !DEFER.used) return true; return n - DEFER.g0 > 480000 && sp < 6 && n - (DEFER.lastZ || 0) > 20000; } catch (e) { return true; } } /* V310.205d (data du 7/12 : les joueurs CrazyGames de 204 partaient entre 1 et 3 min) : une zone (1 à 3 s d\'un bloc sur téléphone) ne part plus sur la carte « Make it yours », pendant le message, ni au bout de 2 min 30 en roulant */'))
R.append(('return zoneDist(q[0], c.x, c.z) < 700; } catch (e) { return false; } }',
          'return zoneDist(q[0], c.x, c.z) < (ZONE_NEAR[q[0]] || 700); } catch (e) { return false; } }'))
# 3) portrait des grands écrans à l'arrêt seulement
R.append(('if (n - BIGS.thT < 8000 || (n - BIGS.thT < 120000 && typeof bwMoving === "function" && bwMoving())) return null; }',
          'if (n - BIGS.thT < 8000 || stillMs() < 1500) return null; } /* V310.205d : à l\'arrêt seulement (plus de sortie à 120 s en roulant) */'))
for a, b in R:
    c = s.count(a)
    if c != 1:
        print("STOP : morceau introuvable ou en double (%d) : %s" % (c, a[:90])); sys.exit(1)
for a, b in R:
    s = s.replace(a, b)
open(p, "w", encoding="utf-8").write(s)
print("OK V310.205d : %d remplacements" % len(R))
