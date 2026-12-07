# V310.206i · GamePush lot 1 (ordre de Thomas 7/12 17h18, file de l'Expert jeu, tâche 4 b) : porte « gp » (GamePush, plateformes Yandex Games, VK Play, OK…)
# SDK GamePush (posé par mkportail gp avant </body>, callback onGPInit) : gameStart à l'entrée en jeu, gameplayStart / Stop, son coupé sur pause,
# pub plein écran après une mission réussie (au plus une toutes les 3 min, même règle que Playgama), pub récompensée au choix du joueur (« Watch an ad · +$500 »),
# sauvegarde dans le nuage (partie copiée dans le joueur GamePush, reprise si l'appareil n'en a pas), score = jours d'affilée (classement « Jours d'affilée »).
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a)); s = s.replace(a, b)
rep('pg: { door: "nomail", s: "pg", n: "Playgama" }, ', 'pg: { door: "nomail", s: "pg", n: "Playgama" }, gp: { door: "nomail", s: "gp", n: "GamePush" } /* V310.206i */, ')
rep('playgama: "pg", ', 'playgama: "pg", gamepush: "gp", ')
rep('function psdkTick() { ', 'function psdkTick() { if (PORTAL === "gp" && window.__gp) { const g_ = window.__gp, on_ = G.mode === "play" && !document.hidden; if (on_ && !PSDK.gpS) { PSDK.gpS = 1; try { g_.gameStart(); } catch (e) {} } if (on_ !== PSDK.gpPlay) { PSDK.gpPlay = on_; try { on_ ? g_.gameplayStart() : g_.gameplayStop(); } catch (e) {} } } /* V310.206i */ ')
rep('if (PORTAL === "pg") PSDK.pgLast = js;', 'if (PORTAL === "pg") PSDK.pgLast = js; if (PORTAL === "gp") gpSave(js, d); /* V310.206i */')
rep('if (CINE.bravo && PORTAL === "pg" && !CREATOR) pgInter.want', 'if (CINE.bravo && (PORTAL === "pg" || PORTAL === "gp") && !CREATOR) pgInter.want')
rep('if (ok && PORTAL === "pg" && !CREATOR) { pgInter.want', 'if (ok && (PORTAL === "pg" || PORTAL === "gp") && !CREATOR) { pgInter.want')
rep('${PORTAL === "pg" && !CREATOR && adAvailable() ?', '${(PORTAL === "pg" || PORTAL === "gp") && !CREATOR && adAvailable() ?')
rep('if (!w || PORTAL !== "pg") return;', 'if (!w || (PORTAL !== "pg" && PORTAL !== "gp")) return;')
rep('const pgM = PORTAL === "pg";', 'const pgM = PORTAL === "pg" || PORTAL === "gp";')
rep('function pgInter() { try { const br = PSDK.pg || window.bridge;', 'function pgInter() { if (PORTAL === "gp") return gpInter(); try { const br = PSDK.pg || window.bridge;')
rep('function adPause() { if (PORTAL !== "pg" && PORTAL !== "y8") return;', 'function adPause() { if (PORTAL !== "pg" && PORTAL !== "y8" && PORTAL !== "gp") return;')
rep('if (PORTAL === "pk" && window.PokiSDK) return "pk";', 'if (PORTAL === "pk" && window.PokiSDK) return "pk"; if (PORTAL === "gp" && window.__gp && window.__gp.ads) return "gp";')
rep('function adAvailable() { return (ADS_ON || PORTAL === "pg") && !!adSdk() && !G.mission && (PORTAL === "pg" ||', 'function adAvailable() { return (ADS_ON || PORTAL === "pg" || PORTAL === "gp") && !!adSdk() && !G.mission && (PORTAL === "pg" || PORTAL === "gp" ||')
rep('else if (k === "pk") PokiSDK.rewardedBreak().then(w => (w ? ok() : ko()));', 'else if (k === "pk") PokiSDK.rewardedBreak().then(w => (w ? ok() : ko())); else if (k === "gp") { adPause(); try { const c = SND.ctx; if (c && c.state === "running") c.suspend(); } catch (e) {} window.__gp.ads.showRewardedVideo().then(w => (w ? ok() : ko())).catch(() => ko()); }')
GP = '''/* V310.206i · GamePush : pub plein écran (après une mission réussie, au plus une toutes les 3 min), son coupé sur pause, sauvegarde dans le nuage, score = jours d'affilée */
function gpInter() { const g = window.__gp; if (!g || !g.ads || CREATOR || pgInter.busy) return; pgInter.busy = 1; pgInter.t = Date.now(); stat("pub-gp-inter-demande"); adPause(); try { const c = SND.ctx; if (c && c.state === "running") c.suspend(); } catch (e) {}
  const end = ok => { pgInter.busy = 0; pgInter.t = Date.now(); adUnpause(); try { const c = SND.ctx; if (c && c.state === "suspended" && SND.on !== false) c.resume(); } catch (e) {} stat("pub-gp-inter-" + (ok ? "ok" : "vide")); };
  try { g.ads.showFullscreen().then(r => end(!!r)).catch(() => end(0)); } catch (e) { end(0); } }
const GPS = { t: 0, js: null };
function gpSave(js, d) { const g = window.__gp; if (!g || !g.player) return; GPS.js = js; try { g.player.set("score", Math.max(1, (d && d.streakDays) || 1)); } catch (e) {} if (Date.now() - GPS.t < 20000) return; GPS.t = Date.now(); try { g.player.set("save", js); g.player.sync(); } catch (e) {} }
window.__gpInit = g => { try { PSDK.gp = g; g.on("pause", () => { try { const c = SND.ctx; if (c && c.state === "running") { c.suspend(); GPS.mute = 1; } } catch (e) {} }); g.on("resume", () => { try { const c = SND.ctx; if (GPS.mute && c) { GPS.mute = 0; if (SND.on !== false) c.resume(); } } catch (e) {} });
  (g.player && g.player.ready ? g.player.ready : Promise.resolve()).then(() => { try { const v = g.player.get("save"); if (v && !localStorage.getItem(SAVE_KEY) && G.mode !== "play") { localStorage.setItem(SAVE_KEY, v); location.reload(); } } catch (e) {} }).catch(() => {});
  addEventListener("pagehide", () => { try { if (GPS.js) { g.player.set("save", GPS.js); g.player.sync(); } } catch (e) {} }); } catch (e) {} };
if (window.__gp) window.__gpInit(window.__gp);
function pgInter() {'''
rep('function pgInter() {', GP, 1)
open(p, "w", encoding="utf-8").write(s); print("206i OK")
