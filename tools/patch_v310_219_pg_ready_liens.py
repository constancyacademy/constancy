# V310.219 (lot, boîte du 8/12 7h50 · Expert marketing)
# 219a · Playgama (tâche 1 b de l'Expert jeu, condition remplie : le robot s'arrête toujours à 83 %) : « game_ready » part à l'entrée en jeu (G.mode === "play", chemin existant),
#        plus au démarrage du pont ni à 99 % du chargement · filet : envoyé quand même 10 s après le pont si le joueur n'est pas encore en jeu (règle de certification V310.133, le robot regarde ~13 s) · stat pg-ready-filet
# 219b · constancy.fr : arrivée par lien (« arrivee-lien ») envoyée pour tout ?s= / utm_source, avec le code du lien (pas la 1re source du navigateur), une fois par code et par navigateur
#        → les liens des réels et des bios (tt, ig, fb, yt, x, th, ig1, ig2, pod, ytt, jvc, pseudos de créateurs) se voient même quand le navigateur est déjà venu
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('try { if (!window.__pgReady) { window.bridge.platform.sendMessage((window.bridge.PLATFORM_MESSAGE && window.bridge.PLATFORM_MESSAGE.GAME_READY) || "game_ready"); window.__pgReady = Date.now(); window.__pgReadyT = Math.round(performance.now()); } } catch (e) {}',
    'setTimeout(() => { try { if (!window.__pgReady) { window.bridge.platform.sendMessage((window.bridge.PLATFORM_MESSAGE && window.bridge.PLATFORM_MESSAGE.GAME_READY) || "game_ready"); window.__pgReady = Date.now(); window.__pgReadyT = Math.round(performance.now()); try { stat("pg-ready-filet"); } catch (e) {} } } catch (e) {} }, 10000); /* V310.219a : « game_ready » à l\'entrée en jeu, filet à 10 s */')
rep('if (real >= .99) { PSDK.pg.setGameLoadingProgress && PSDK.pg.setGameLoadingProgress(100); PSDK.pg.platform.sendMessage((PSDK.pg.PLATFORM_MESSAGE && PSDK.pg.PLATFORM_MESSAGE.GAME_READY) || "game_ready"); window.__pgReady = Date.now(); PSDK.ready = true; try { PSDK.cg && PSDK.cg.game.loadingStop(); } catch (e) {} }',
    'if (real >= .99) { PSDK.pg.setGameLoadingProgress && PSDK.pg.setGameLoadingProgress(100); } /* V310.219a : plus de « game_ready » à 99 %, il part à l\'entrée en jeu */')
rep('PSDK.pg.platform.sendMessage((PSDK.pg.PLATFORM_MESSAGE && PSDK.pg.PLATFORM_MESSAGE.GAME_READY) || "game_ready"); window.__pgReady = Date.now(); } } catch (e) {} }',
    'PSDK.pg.platform.sendMessage((PSDK.pg.PLATFORM_MESSAGE && PSDK.pg.PLATFORM_MESSAGE.GAME_READY) || "game_ready"); window.__pgReady = Date.now(); window.__pgReadyT = Math.round(performance.now()); } } catch (e) {} }')
rep('setTimeout(() => stat("arrivee"), 0);',
    'setTimeout(() => stat("arrivee"), 0);\n/* V310.219b : arrivée par lien, avec le code du lien lui-même (SRC garde la 1re source du navigateur) */ setTimeout(() => { try { if (PORTAL || !VERIFY_URL || NOSTAT || !onWeb || TESTACC()) return; const c = String(SRC_NOW || "").toLowerCase().replace(/[^a-z0-9]/g, "").slice(0, 24); if (!c) return; const k = "cst-fu-lien-" + c; if (localStorage.getItem(k)) return; localStorage.setItem(k, "1"); window.__stats.push("arrivee-lien-" + c); fetch(VERIFY_URL + "?action=ev&e=arrivee-lien&s=" + encodeURIComponent(c) + devQ(), { mode: "no-cors", keepalive: true, cache: "no-store" }).catch(() => {}); } catch (e) {} }, 0);')
rep('const GAME_V = "310.218";', 'const GAME_V = "310.219";')
open(p, "w", encoding="utf-8").write(s); print("219 OK")
