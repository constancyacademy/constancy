# Porte GamePix (gx) appliquée sur la porte principale (depuis V310.206, qui contient la porte GamePush gp) · reprend le delta de gamepix-205
# Usage : python3 tools/patch_gx_porte.py index.html sortie.html   (la sortie sert seulement à mkportail gx, jamais à constancy.fr)
import sys
src, dst = sys.argv[1], sys.argv[2]; s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a)); s = s.replace(a, b)
rep('if(!/^(itch|ng|gj|y8|cg|pk|pg|dc|kg)$/.test(q))return;', 'if(!/^(itch|ng|gj|y8|cg|pk|pg|dc|kg|gx)$/.test(q))return;')
rep('gp: { door: "nomail", s: "gp", n: "GamePush" } /* V310.206i */, ', 'gp: { door: "nomail", s: "gp", n: "GamePush" } /* V310.206i */, gx: { door: "nomail", s: "gx", n: "GamePix" } /* GamePix (4/12) */, ')
rep('gamepush: "gp", ', 'gamepush: "gp", gamepix: "gx", ')
rep('const LANG = ((PORTAL && !/[?&]lang=fr\\b/.test(location.search))', 'const GX_FR = (() => { try { return PORTAL === "gx" && !/[?&]lang=en\\b/.test(location.search) && ((window.GamePix && GamePix.lang && GamePix.lang()) || String(navigator.language || "")).slice(0, 2).toLowerCase() === "fr"; } catch (e) { return false; } })(); /* GamePix : langue du joueur */\nconst LANG = ((PORTAL && !GX_FR && !/[?&]lang=fr\\b/.test(location.search))')
rep('if (CINE.bravo && (PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs") && !CREATOR) pgInter.want', 'if (CINE.bravo && (PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs" || PORTAL === "gx") && !CREATOR) pgInter.want')
rep('if (ok && (PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs") && !CREATOR) { pgInter.want', 'if (ok && PORTAL === "gx" && window.__gxLoaded) { try { GamePix.happyMoment("mission_complete"); } catch (e) {} } if (ok && (PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs" || PORTAL === "gx") && !CREATOR) { pgInter.want')
rep('function adPause() { if (PORTAL !== "pg" && PORTAL !== "y8" && PORTAL !== "gp" && PORTAL !== "gs") return;', 'function adPause() { if (PORTAL !== "pg" && PORTAL !== "y8" && PORTAL !== "gp" && PORTAL !== "gs" && PORTAL !== "gx") return;')
GX = '''/* GamePix (gx) : cycle manuel (loading → loaded → gameStart), pause et reprise de leur lecteur (jeu arrêté, son coupé), pubs par leur SDK seulement */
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
function pgInter() { if (PORTAL === "gp") return gpInter(); if (PORTAL === "gs") return gsInter(); if (PORTAL === "gm") return gmInter(); if (PORTAL === "gx") return gxInter(); try {'''
rep('function pgInter() { if (PORTAL === "gp") return gpInter(); if (PORTAL === "gs") return gsInter(); if (PORTAL === "gm") return gmInter(); try {', GX)
rep('if (!w || (PORTAL !== "pg" && PORTAL !== "gp" && PORTAL !== "gs" && PORTAL !== "gm")) return;', 'if (!w || (PORTAL !== "pg" && PORTAL !== "gp" && PORTAL !== "gs" && PORTAL !== "gm" && PORTAL !== "gx")) return;')
open(dst, "w", encoding="utf-8").write(s); print("porte gx OK →", dst)
