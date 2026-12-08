# V310.232c (Directeur 8/12 16h30-16h50, comptes créés par Thomas) : 3 nouvelles portes + pub de départ Playgama
# · gm = GameMonetize : SDK officiel (html5.api.gamemonetize.com/sdk.js, posé par tools/mkportail.py), pub au démarrage et après une livraison (au plus 1 toutes les 2 min), jeu en pause et son coupé pendant la pub (SDK_GAME_PAUSE / SDK_GAME_START)
# · idev = iDev.Games, armor = Armor Games : sans SDK, porte « first » comme itch, zéro paiement (tools/mkportail.py), stats séparées (s=idev, s=armor)
# · pg (Playgama, 0,00 pub par partie sur la console) : une pub interstitielle au départ de la partie (1,5 s après l'entrée en jeu, comme Y8), puis celles après les livraisons
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "gmInter" not in s
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
rep('gs: { door: "nomail", s: "gs", n: "GameSnacks" } /* V310.223b */ };',
    'gs: { door: "nomail", s: "gs", n: "GameSnacks" } /* V310.223b */, gm: { door: "nomail", s: "gm", n: "GameMonetize" }, idev: { door: "first", s: "idev", n: "iDev.Games" }, armor: { door: "first", s: "armor", n: "Armor Games" } /* V310.232c */ };')
rep('function pgInter() { if (PORTAL === "gp") return gpInter(); if (PORTAL === "gs") return gsInter();',
    '''/* V310.232c · GameMonetize : pub par sdk.showBanner(), pause et son coupé jusqu'à SDK_GAME_START */
function gmInter() { try { const S = window.sdk; if (PORTAL !== "gm" || CREATOR || !S || typeof S.showBanner !== "function" || pgInter.busy) return; pgInter.busy = 1; pgInter.t = Date.now(); let fin = 0, open = 0; stat("pub-gm-demande");
  const end = ok => { if (fin) return; fin = 1; pgInter.busy = 0; pgInter.t = Date.now(); window.__gmEv = null; try { const c = SND.ctx; if (gmInter.mute && c) { gmInter.mute = 0; c.resume(); } } catch (e) {} if (open) adUnpause(); stat("pub-gm-" + (ok ? "ok" : "vide")); };
  window.__gmEv = n => { try { if (n === "SDK_GAME_PAUSE") { if (!open) { open = 1; stat("pub-gm-vue"); adPause(); const c = SND.ctx; if (c && c.state === "running") { c.suspend(); gmInter.mute = 1; } } } else if (n === "SDK_GAME_START") end(open); } catch (e) {} };
  S.showBanner(); setTimeout(() => { if (!open) end(0); }, 10000); setTimeout(() => { if (open) end(1); }, 60000); } catch (e) { pgInter.busy = 0; } }
function pgInter() { if (PORTAL === "gp") return gpInter(); if (PORTAL === "gs") return gsInter(); if (PORTAL === "gm") return gmInter();''')
rep('if (!w || (PORTAL !== "pg" && PORTAL !== "gp" && PORTAL !== "gs")) return;', 'if (!w || (PORTAL !== "pg" && PORTAL !== "gp" && PORTAL !== "gs" && PORTAL !== "gm")) return;')
rep('if (PORTAL === "y8" && !y8Ad.started) { y8Ad.started = 1; setTimeout(() => { try { y8Ad("start", "game-start"); } catch (e) {} }, 1500); }',
    'if (PORTAL === "y8" && !y8Ad.started) { y8Ad.started = 1; setTimeout(() => { try { y8Ad("start", "game-start"); } catch (e) {} }, 1500); } if ((PORTAL === "pg" || PORTAL === "gm") && !pgInter.started) { pgInter.started = 1; setTimeout(() => { try { pgInter(); stat("pub-depart-" + PORTAL); } catch (e) {} }, 1500); } /* V310.232c : pub au départ (Playgama 0,00 pub par partie, GameMonetize) */')
open(p, "w", encoding="utf-8").write(s); print("232c ok")
