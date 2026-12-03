# V310.171 · BUSINESS 3/12 15h, priorité 2 : la barre de chargement bloquée à 91-99 % (11 % des arrivées CrazyGames, attente médiane 36 s en V310.161 contre 11 s avant)
# Cause probable trouvée dans le code : depuis la ville découpée (V310.158), la construction rend la main plusieurs dizaines de fois avec setTimeout(0).
# Si le joueur passe sur un autre onglet ou une autre appli pendant le chargement (fréquent quand ça dure), le navigateur ralentit ces minuteries à 1 par seconde,
# puis 1 par minute : la ville met des minutes à finir et le joueur revient sur une barre à 9x %.
# 1) Page cachée : la construction continue par message (MessageChannel, pas ralenti comme les minuteries) · page visible : inchangé
# 2) Mesure, pour prouver par appareil et version (demande 4) : le tableau reçoit &v= (version du jeu), &ph= (où en est la construction : b = ville, c = shaders faits,
#    nombre de pauses, h = pauses faites page cachée) et &hid= (combien de fois la page a été cachée avant d'entrer en jeu) · rien ne change à l'image
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('const bwYield = () => new Promise(ok => setTimeout(() => { BWS.t = performance.now(); BWS.n++; ok(); }, 0));',
    'const bwYield = () => new Promise(ok => { const go = () => { BWS.t = performance.now(); BWS.n++; window.__bwN = BWS.n; window.__bwH = BWS.h || 0; ok(); }; if (document.hidden && typeof MessageChannel === "function") { const ch = new MessageChannel(); ch.port1.onmessage = () => { ch.port1.close(); go(); }; ch.port2.postMessage(0); BWS.h = (BWS.h || 0) + 1; } else setTimeout(go, 0); }); /* V310.171 : page cachée → la construction continue sans le ralentissement des minuteries */')
NEW = '''const GAME_V = "310.171"; /* V310.171 : version envoyée au tableau (demande 4 de l'expert) */
document.addEventListener("visibilitychange", () => { try { let inPlay = false; try { inPlay = G.mode === "play"; } catch (e2) {} if (document.hidden && !inPlay) window.__hidN = (window.__hidN || 0) + 1; } catch (e) {} });
function devPh() { try { if (G.mode === "play") return ""; } catch (e) {} return "&ph=" + (window.__compileSliced ? "c" : "b") + (window.__bwN || 0) + (window.__bwH ? "h" + window.__bwH : "") + "&hid=" + (window.__hidN || 0); } /* V310.171 : où en est la construction quand le joueur part */
function devQ() { try { return "&dv=" + DEV.dv + "&os=" + DEV.os + (DEV.bot ? "&bot=1" : "") + "&v=" + GAME_V + devPh();'''
rep('function devQ() { try { return "&dv=" + DEV.dv + "&os=" + DEV.os + (DEV.bot ? "&bot=1" : "");', NEW)
open(p, "w", encoding="utf-8").write(s); print("OK chargement page cachée + mesure", p)
