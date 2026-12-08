# V310.223b (Réserve 1 de l'Expert jeu) : porte GameSnacks (code gs) côté jeu
# SDK window.GameSnacks : ready() à l'entrée en jeu, onPause/onResume, audio.isEnabled + subscribe, ad.break({type:"next"}) aux pauses naturelles (après une livraison), au plus une fois par minute
# (stockage, réseau, liens, mots « buy », game.json : dans la porte de tools/mkportail.py)
import sys, re
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "gsInter" not in s
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:60], s.count(a)); s = s.replace(a, b)
# 1) pubs : même file que Playgama et GamePush
rep('(PORTAL === "pg" || PORTAL === "gp")', '(PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs")', s.count('(PORTAL === "pg" || PORTAL === "gp")'))
rep('(PORTAL !== "pg" && PORTAL !== "gp")', '(PORTAL !== "pg" && PORTAL !== "gp" && PORTAL !== "gs")', s.count('(PORTAL !== "pg" && PORTAL !== "gp")'))
rep('Date.now() - (pgInter.t || 0) < 180000', 'Date.now() - (pgInter.t || 0) < (PORTAL === "gs" ? 60000 : 180000)')
rep('function adPause() { if (PORTAL !== "pg" && PORTAL !== "y8" && PORTAL !== "gp") return;', 'function adPause() { if (PORTAL !== "pg" && PORTAL !== "y8" && PORTAL !== "gp" && PORTAL !== "gs") return;')
rep('function pgInter() { if (PORTAL === "gp") return gpInter();', 'function pgInter() { if (PORTAL === "gp") return gpInter(); if (PORTAL === "gs") return gsInter();')
GS = r'''/* V310.223b · GameSnacks : pub « next » à une pause naturelle (après une livraison), le jeu en pause et le son coupé pendant la pub */
function gsInter() { const g = window.GameSnacks; if (!g || !g.ad || !g.ad.break || CREATOR || pgInter.busy) return; pgInter.busy = 1; pgInter.t = Date.now(); stat("pub-gs-demande"); let open = 0;
  const end = () => { if (!pgInter.busy) return; pgInter.busy = 0; pgInter.t = Date.now(); if (open) { adUnpause(); try { if (!window.__gsMute) sndShow(); } catch (e) {} } stat("pub-gs-" + (open ? "vue" : "vide")); };
  try { g.ad.break({ type: "next", name: "delivery-done", beforeAd: () => { open = 1; adPause(); try { sndHide(); } catch (e) {} }, afterAd: () => {}, adBreakDone: () => end() }); } catch (e) { end(); } setTimeout(() => { if (pgInter.busy && !open) end(); }, 8000); }
if (PORTAL === "gs") { try { const g = window.GameSnacks; if (g) { g.game.onPause(() => { try { stat("gs-pause"); sndHide(); if (G.mode === "play") { saveNow(); openMenu(); } } catch (e) {} }); g.game.onResume(() => { try { if (!window.__gsMute) sndShow(); } catch (e) {} });
      const au = on => { window.__gsMute = !on; try { if (on) sndShow(); else sndHide(); } catch (e) {} }; try { au(!!g.audio.isEnabled); g.audio.subscribe(au); } catch (e) {} } } catch (e) {} }
'''
rep('function gpInter() {', GS + 'function gpInter() {')
# 2) cycle : ready() à l'entrée en jeu
rep('try { PSDK.cg && PSDK.cg.game.loadingStop(); } catch (e) {}', 'try { PSDK.cg && PSDK.cg.game.loadingStop(); } catch (e) {} try { if (PORTAL === "gs" && window.GameSnacks && !window.__gsReady) { window.__gsReady = 1; window.GameSnacks.game.ready(); stat("gs-ready"); } } catch (e) {}')
# 3) le son coupé par la plateforme ne revient pas tout seul · la pause vient de la plateforme (onPause), pas de l'onglet caché
rep('function sndShow() { try {', 'function sndShow() { if (window.__gsMute) return; try {')
rep('if (document.hidden && G.mode === "play") { saveNow(); openMenu(); }', 'if (document.hidden && G.mode === "play" && PORTAL !== "gs") { saveNow(); openMenu(); }')
# 4) porte connue, sans mail ni lien · aucune statistique envoyée (aucun appel réseau permis)
rep('kg: { door: "nomail", s: "kg", n: "Kongregate" } /* V310.216b */ };', 'kg: { door: "nomail", s: "kg", n: "Kongregate" } /* V310.216b */, gs: { door: "nomail", s: "gs", n: "GameSnacks" } /* V310.223b */ };')
rep('return localStorage.getItem("skipgc") === "t"; } catch', 'return localStorage.getItem("skipgc") === "t" || window.CONSTANCY_PORTAIL === "gs"; } catch')
open(p, "w", encoding="utf-8").write(s)
print("223b ok")
