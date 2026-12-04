# Porte GamePix (gx) sur V310.188 · go écrit de Thomas du 4/12 15h56 relayé par la BUSINESS à 16h05 (exception à la pause)
# Règles GamePix (partners.gamepix.com › SDK Docs › JavaScript, et › Guidelines › Submission, lues le 4/12) :
#  SDK v3 integration.gamepix.com/sdk/v3/gamepix.sdk.js chargé avant le jeu, cycle manuel (loading 0-100, loaded, gameStart),
#  pause/resume obligatoires (jeu arrêté ET son coupé), pubs seulement par leur SDK entre deux missions (jamais pendant, jamais au minuteur),
#  aucune requête externe ni statistique externe, aucun lien externe, ressources en chemins relatifs (polices dans le zip), langue du joueur.
import sys
P = 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit('introuvable (%d) : %s' % (c, a[:90]))
    s = s.replace(a, b)

# 1 · la porte gx, sans mail ni lien
rep('pg: { door: "nomail", s: "pg", n: "Playgama" } };', 'pg: { door: "nomail", s: "pg", n: "Playgama" }, gx: { door: "nomail", s: "gx", n: "GamePix" } /* GamePix (4/12) */ };')
rep('const al = { crazygames: "cg", crazy: "cg", poki: "pk", playgama: "pg",', 'const al = { crazygames: "cg", crazy: "cg", poki: "pk", playgama: "pg", gamepix: "gx",')
# 2 · écran de démarrage des plateformes aussi sur gx, mais AUCUN envoi vers le tableau (statistiques externes interdites par GamePix)
rep('if(!/^(itch|ng|gj|y8|cg|pk|pg)$/.test(q))return;', 'if(!/^(itch|ng|gj|y8|cg|pk|pg|gx)$/.test(q))return;')
rep('if(/[?&]nostat=1/.test(location.search)||localStorage.getItem("skipgc")==="t"||', 'if(q==="gx"||/[?&]nostat=1/.test(location.search)||localStorage.getItem("skipgc")==="t"||')
rep('const NOSTAT = (() => { try {', 'const NOSTAT = (() => { try { if (window.CONSTANCY_PORTAIL === "gx") return true; /* GamePix : aucune statistique externe */')
# 3 · langue du joueur donnée par GamePix (fr pris en charge par le jeu, sinon anglais et es/pt/de comme les autres portes)
rep('const LANG = ((PORTAL && !/[?&]lang=fr\\b/.test(location.search))', 'const GX_FR = (() => { try { return PORTAL === "gx" && !/[?&]lang=en\\b/.test(location.search) && ((window.GamePix && GamePix.lang && GamePix.lang()) || String(navigator.language || "")).slice(0, 2).toLowerCase() === "fr"; } catch (e) { return false; } })(); /* GamePix : langue du joueur */\nconst LANG = ((PORTAL && !GX_FR && !/[?&]lang=fr\\b/.test(location.search))')
# 4 · pause et reprise demandées par GamePix (jeu arrêté, son coupé), pubs entre deux missions par leur SDK, cycle de chargement
rep('/* V310.132 : le jeu s\'arrête pendant la pub (mode menu, sans panneau) et repart à la fin */ function adPause() { if (PORTAL !== "pg" && PORTAL !== "y8") return;',
    '/* V310.132 : le jeu s\'arrête pendant la pub (mode menu, sans panneau) et repart à la fin */ function adPause() { if (PORTAL !== "pg" && PORTAL !== "y8" && PORTAL !== "gx") return;')
GX = r'''
/* GamePix (gx) : cycle manuel (loading → loaded → gameStart), pause et reprise de leur lecteur (jeu arrêté, son coupé), pubs par leur SDK seulement */
function gxPause() { if (gxPause.on) return; gxPause.on = 1; try { adPause(); const c = SND.ctx; if (c && c.state === "running") { c.suspend(); gxPause.mute = 1; } window.__gxPz = { mode: G.mode, son: c ? (gxPause.mute ? "coupé" : c.state) : "aucun" }; } catch (e) {} }
function gxResume() { if (!gxPause.on) return; gxPause.on = 0; try { const c = SND.ctx; if (gxPause.mute && c) { gxPause.mute = 0; if (SND.on !== false) c.resume(); } } catch (e) {} try { adUnpause(); } catch (e) {} }
function gxInter() { try { const gp = window.GamePix; if (PORTAL !== "gx" || CREATOR || !gp || !gp.ads || !window.__gxLoaded || pgInter.busy) return; pgInter.busy = 1; pgInter.t = Date.now(); stat("pub-gx-inter-demande"); let fin = 0;
  const end = ok => { if (fin) return; fin = 1; pgInter.busy = 0; pgInter.t = Date.now(); stat("pub-gx-inter-" + (ok ? "ok" : "vide")); setTimeout(gxResume, 300); };
  Promise.resolve(gp.ads.interstitial()).then(r => end(!!(r && r.success))).catch(() => end(0)); setTimeout(() => end(0), 90000); } catch (e) { pgInter.busy = 0; } }
if (PORTAL === "gx") (function gxInit() { const gp = window.GamePix; if (!gp || !gp.lifecycle) { stat("gx-sdk-absent"); return; } PSDK.gx = gp; try { gp.events.on("pause", gxPause); gp.events.on("resume", gxResume); } catch (e) {}
  document.addEventListener("visibilitychange", () => { try { if (document.hidden) { const c = SND.ctx; if (c && c.state === "running") c.suspend(); } } catch (e) {} });
  let last = -1; const iv = setInterval(() => { try { const done = (window.__stats || []).includes("partie-lancee"), p = Math.max(0, Math.min(99, Math.floor(window.__plPct || 0)));
    if (!done && p > last) { last = p; gp.lifecycle.loading(p); }
    if (done) { clearInterval(iv); gp.lifecycle.loading(100); Promise.resolve(gp.lifecycle.loaded()).then(() => { window.__gxLoaded = 1; try { gp.lifecycle.gameStart(); stat("gx-game-start"); } catch (e) {} }); } } catch (e) {} }, 250); })();
'''
a = s.index('\nfunction pgInter() {')
s = s[:a] + GX.rstrip('\n') + s[a:]
rep('function pgInter() { try { const br = PSDK.pg || window.bridge;', 'function pgInter() { if (PORTAL === "gx") return gxInter(); try { const br = PSDK.pg || window.bridge;')
rep('setInterval(() => { try { const w = pgInter.want; if (!w || PORTAL !== "pg") return;', 'setInterval(() => { try { const w = pgInter.want; if (!w || (PORTAL !== "pg" && PORTAL !== "gx")) return;')
rep('if (CINE.bravo && PORTAL === "pg" && !CREATOR) pgInter.want = { t: performance.now() };', 'if (CINE.bravo && (PORTAL === "pg" || PORTAL === "gx") && !CREATOR) pgInter.want = { t: performance.now() };')
rep('if (ok && PORTAL === "pg" && !CREATOR) { pgInter.want = { t: perfo', 'if (ok && PORTAL === "gx" && window.__gxLoaded) { try { GamePix.happyMoment("mission_complete"); } catch (e) {} } if (ok && (PORTAL === "pg" || PORTAL === "gx") && !CREATOR) { pgInter.want = { t: perfo')
open(P, 'w', encoding='utf-8').write(s)
print('porte GamePix appliquée')
