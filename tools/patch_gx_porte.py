# Porte GamePix (gx) appliquée sur la porte principale (depuis V310.206, qui contient la porte GamePush gp) · reprend le delta de gamepix-205
# Usage : python3 tools/patch_gx_porte.py index.html sortie.html   (la sortie sert seulement à mkportail gx, jamais à constancy.fr)
import sys
src, dst = sys.argv[1], sys.argv[2]; s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a)); s = s.replace(a, b)
# V310.249 : la sortie gx ne sert qu'au zip GamePix · on retire d'abord les ajouts GameMonetize (248a) aux mêmes lignes, sans effet sur GamePix
s = s.replace(' || PORTAL === "gd")', ')').replace(' && PORTAL !== "gd")', ')').replace('if (PORTAL === "gm" || PORTAL === "gd") return gmInter();', 'if (PORTAL === "gm") return gmInter();')  # V310.292 : ajouts GameDistribution retirés d'abord
s = s.replace(' || PORTAL === "gm")', ')').replace(' && PORTAL !== "gm")', ')').replace('function pgInter() { if (PORTAL === "gm") return gmInter(); if (PORTAL === "gp")', 'function pgInter() { if (PORTAL === "gp")')
rep('if(!/^(itch|ng|gj|y8|cg|pk|pg|dc|kg)$/.test(q))return;', 'if(!/^(itch|ng|gj|y8|cg|pk|pg|dc|kg|gx)$/.test(q))return;')
rep('gp: { door: "nomail", s: "gp", n: "GamePush" } /* V310.206i */, ', 'gp: { door: "nomail", s: "gp", n: "GamePush" } /* V310.206i */, gx: { door: "nomail", s: "gx", n: "GamePix" } /* GamePix (4/12) */, ')
rep('gamepush: "gp", ', 'gamepush: "gp", gamepix: "gx", ')
rep('const LANG = ((PORTAL && !/[?&]lang=fr\\b/.test(location.search))', 'const GX_FR = (() => { try { return PORTAL === "gx" && !/[?&]lang=en\\b/.test(location.search) && ((window.GamePix && GamePix.lang && GamePix.lang()) || String(navigator.language || "")).slice(0, 2).toLowerCase() === "fr"; } catch (e) { return false; } })(); /* GamePix : langue du joueur */\nconst LANG = ((PORTAL && !GX_FR && !/[?&]lang=fr\\b/.test(location.search))')
rep('if (CINE.bravo && (PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs") && !CREATOR) pgInter.want', 'if (CINE.bravo && (PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs" || PORTAL === "gx") && !CREATOR) pgInter.want')
rep('if (ok && (PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs") && !CREATOR) { pgInter.want', 'if (ok && PORTAL === "gx" && window.__gxLoaded) { try { GamePix.happyMoment("mission_complete"); } catch (e) {} } if (ok && (PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs" || PORTAL === "gx") && !CREATOR) { pgInter.want')
rep('function adPause() { if (PORTAL !== "pg" && PORTAL !== "y8" && PORTAL !== "gp" && PORTAL !== "gs") return;', 'function adPause() { if (PORTAL !== "pg" && PORTAL !== "y8" && PORTAL !== "gp" && PORTAL !== "gs" && PORTAL !== "gx") return;')
GX = '''/* GamePix (gx) : cycle manuel (loading → loaded → gameStart), pubs par leur SDK seulement
   V310.323.2 (GamePix, refus du 15.12 : « The game's music or sounds are audible while ads are playing ») : tout le son se coupe et le jeu s'arrête DÈS la demande de pub, sur « pause » et sur « soundOff », et ne revient qu'à la fin (window.__gxSon, posé avant leur SDK par mkportail) */
function gxSon(k, v) { try { if (window.__gxSon) window.__gxSon.met(k, v); } catch (e) {} }
function gxPause() { gxSon("pause", 1); if (gxPause.on) return; gxPause.on = 1; gxPause.t = performance.now(); try { if (G.mode === "play") { adPause(); adRewarded.t0 = 0; } } catch (e) {} }
function gxResume() { gxSon("pause", 0); if (!gxPause.on) return; gxPause.on = 0; if (!pgInter.busy) try { adUnpause(); } catch (e) {} }
function gxPub(type) { const gp = window.GamePix; pgInter.busy = 1; pgInter.t = Date.now(); gxSon("pub", 1); try { adPause(); adRewarded.t0 = 0; /* pas de reprise à 20 s : la pub peut durer plus */ } catch (e) {} let fin = 0;
  return new Promise(res => { const end = r => { if (fin) return; fin = 1; clearInterval(vif); pgInter.busy = 0; pgInter.t = Date.now(); setTimeout(() => { gxPause.on = 0; gxSon("pause", 0); gxSon("pub", 0); try { adUnpause(); } catch (e) {} }, 300); res(r); }, t0 = Date.now(), vif = setInterval(() => { pgInter.t = Date.now(); if (Date.now() - t0 > 120000) end(null); }, 5000); /* la pub dure : le filet général (40 s) ne libère rien avant la fin */
    try { Promise.resolve(gp.ads[type]()).then(end, () => end(null)); } catch (e) { end(null); } }); }
function gxInter() { const gp = window.GamePix; if (PORTAL !== "gx" || CREATOR || !gp || !gp.ads || !window.__gxLoaded || pgInter.busy) return; stat("pub-gx-inter-demande"); gxPub("interstitial").then(r => stat("pub-gx-inter-" + (r && r.success ? "ok" : "vide"))); }
if (PORTAL === "gx") (function gxInit() { const gp = window.GamePix; if (!gp || !gp.lifecycle) { stat("gx-sdk-absent"); return; } PSDK.gx = gp;
  const EV = { pause: gxPause, resume: gxResume, soundOff: () => gxSon("son", 1), soundOn: () => gxSon("son", 0) }; Object.keys(EV).forEach(k => { try { gp.events.on(k, EV[k]); } catch (e) {} });
  /* V310.239a : « au téléphone, touchers et glissés sans effet » : une « pause » de leur lecteur sans pub demandée par nous ne fige jamais le jeu, le premier toucher ou la première touche relance la conduite (le son, lui, attend « resume ») */
  ["pointerdown", "touchstart", "keydown"].forEach(t => addEventListener(t, () => { try { if (gxPause.on && !pgInter.busy && performance.now() - gxPause.t > 1200) { adUnpause(); if (performance.now() - gxPause.t > 90000) gxResume(); } } catch (e) {} }, { capture: true, passive: true }));
  let last = -1; const iv = setInterval(() => { try { const done = (window.__stats || []).includes("partie-lancee"), p = Math.max(0, Math.min(99, Math.floor(window.__plPct || 0)));
    /* V310.239a (GamePix renvoyé : « pas jouable au téléphone ») : leur écran de chargement couvre le jeu jusqu'à loaded() · on l'appelait après l'entrée en jeu, qui demande un toucher SOUS cet écran (au clavier ça passait) · loaded() part maintenant dès que la ville est prête (« Touchez pour entrer »), gameStart() à l'entrée en jeu */
    const rdy = !!window.__bootRdy || done;
    if (!rdy && p > last) { last = p; gp.lifecycle.loading(p); }
    if (rdy && !gxInit.ld) { gxInit.ld = 1; gp.lifecycle.loading(100); Promise.resolve(gp.lifecycle.loaded()).then(() => { window.__gxLoaded = 1; stat("gx-loaded"); }).catch(() => { window.__gxLoaded = 1; }); }
    if (done && window.__gxLoaded && !gxInit.st) { gxInit.st = 1; clearInterval(iv); try { gp.lifecycle.gameStart(); window.__gxStarted = 1; stat("gx-game-start"); } catch (e) { window.__gxStarted = 1; } } } catch (e) {} }, 250); })();
function pgInter() { if (PORTAL === "gp") return gpInter(); if (PORTAL === "gs") return gsInter(); if (PORTAL === "gx") return gxInter(); try {'''
rep('built.then(() => { bootReady = true;', 'built.then(() => { bootReady = true; window.__bootRdy = 1;')
rep('function pgInter() { if (PORTAL === "gp") return gpInter(); if (PORTAL === "gs") return gsInter(); try {', GX)
rep('if (!w || (PORTAL !== "pg" && PORTAL !== "gp" && PORTAL !== "gs")) return;', 'if (!w || (PORTAL !== "pg" && PORTAL !== "gp" && PORTAL !== "gs" && PORTAL !== "gx")) return;')
open(dst, "w", encoding="utf-8").write(s); print("porte gx OK →", dst)
