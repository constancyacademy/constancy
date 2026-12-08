# V310.215a · Playgama, tâche 1 c de l'Expert : mesurer ce que fait leur plateforme au lancement
# pause_state_changed (la plateforme met le jeu en pause, par exemple pour sa pub) → stat pg-pause-<oui|non>-<chargement|jeu> (une fois par cas)
# moment où game_ready est parti → stat pg-ready-<secondes depuis l'ouverture> (une fois)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = "window.__pgAdStart = pgAdStart;"
assert s.count(a) == 1
s = s.replace(a, """if (PORTAL === "pg") { const pgM = { k: {} }, once = n => { if (!pgM.k[n]) { pgM.k[n] = 1; try { stat(n); } catch (e) {} } }; const iv_ = setInterval(() => { try { if (window.__pgReady && !pgM.r) { pgM.r = 1; once("pg-ready-" + Math.round((window.__pgReadyT || performance.now()) / 1000)); } const br = PSDK.pg; if (br && !pgM.on && typeof br.on === "function") { pgM.on = 1; br.on("pause_state_changed", v => once("pg-pause-" + (v ? "oui" : "non") + "-" + (typeof G !== "undefined" && G.mode === "play" ? "jeu" : "chargement"))); } if (pgM.on && pgM.r) clearInterval(iv_); } catch (e) {} }, 500); } /* V310.215a : mesure Playgama */
""" + a)
open(p, "w", encoding="utf-8").write(s); print("215a ok")
