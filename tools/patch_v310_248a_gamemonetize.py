# V310.248a · GAMEMONETIZE (demande du Directeur, 11/12 10h30) : nouveau portail « gm »
# SDK GameMonetize (window.sdk, posé par mkportail.py gm) : pub au démarrage (1,5 s après l'entrée en jeu, jamais pendant le chargement)
# et entre les livraisons, à la même cadence que Playgama (pgInter.want, 3 min mini entre deux pubs) · jeu en pause et son coupé pendant la pub
# (SDK_GAME_PAUSE → adPause + sndHide, SDK_GAME_START → reprise) · aucune pub à récompense (bouton du menu réservé à pg/gp/gs) · rien ne change pour les autres portails
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
# 0) le portail existe (porte sans e-mail ni lien, comme Playgama) · pause des pubs comme Playgama
rep(', gs: { door: "nomail", s: "gs", n: "GameSnacks" } /* V310.223b */ };', ', gs: { door: "nomail", s: "gs", n: "GameSnacks" } /* V310.223b */, gm: { door: "nomail", s: "gm", n: "GameMonetize" } /* V310.248a */ };')
rep('function adPause() { if (PORTAL !== "pg" && PORTAL !== "y8" && PORTAL !== "gp" && PORTAL !== "gs") return;', 'function adPause() { if (PORTAL !== "pg" && PORTAL !== "y8" && PORTAL !== "gp" && PORTAL !== "gs" && PORTAL !== "gm") return;')
# 1) les mêmes moments de pub que Playgama (après la 1re livraison, fin du message, livraisons suivantes)
rep('if (CINE.bravo && (PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs") && !CREATOR) pgInter.want', 'if (CINE.bravo && (PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs" || PORTAL === "gm") && !CREATOR) pgInter.want')
rep('stat("prologue-fin"); if ((PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs") && !CREATOR) pgInter.want', 'stat("prologue-fin"); if ((PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs" || PORTAL === "gm") && !CREATOR) pgInter.want')
rep('try { stat("msg-roule-retire"); } catch (e) {} if ((PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs") && !CREATOR) pgInter.want', 'try { stat("msg-roule-retire"); } catch (e) {} if ((PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs" || PORTAL === "gm") && !CREATOR) pgInter.want')
rep('if (ok && (PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs") && !CREATOR) { pgInter.want', 'if (ok && (PORTAL === "pg" || PORTAL === "gp" || PORTAL === "gs" || PORTAL === "gm") && !CREATOR) { pgInter.want')
rep('if (!w || (PORTAL !== "pg" && PORTAL !== "gp" && PORTAL !== "gs")) return;', 'if (!w || (PORTAL !== "pg" && PORTAL !== "gp" && PORTAL !== "gs" && PORTAL !== "gm")) return;')
# 2) la pub GameMonetize
rep('function pgInter() { if (PORTAL === "gp") return gpInter();', '''/* V310.248a · GameMonetize : sdk.showBanner() à une pause naturelle, pause et son coupé pendant la pub */
function gmInter(why) { const k = window.sdk; if (PORTAL !== "gm" || CREATOR || !k || typeof k.showBanner !== "function" || pgInter.busy) return; pgInter.busy = 1; pgInter.t = Date.now(); let open = 0, fin = 0; stat("pub-gm-demande" + (why ? "-" + why : ""));
  const end = () => { if (fin) return; fin = 1; window.__gmEv = null; pgInter.busy = 0; pgInter.t = Date.now(); if (open) { adUnpause(); try { sndShow(); } catch (e) {} } stat("pub-gm-" + (open ? "vue" : "vide")); };
  window.__gmPaused = 0; window.__gmEv = n => { if (n === "SDK_GAME_PAUSE" && !fin) { window.__gmPaused = 1; if (!open) { open = 1; adPause(); try { sndHide(); } catch (e) {} } } else if (n === "SDK_GAME_START" && open) end(); };
  if (why === "depart") { open = 1; adPause(); try { sndHide(); } catch (e) {} } /* pub de départ : le jeu attend la pub avant de rendre la main (jamais 1 s de conduite puis une coupure) */
  try { k.showBanner(); } catch (e) { end(); return; } setTimeout(() => { if (!window.__gmPaused) end(); }, why === "depart" ? 3000 : 6000); setTimeout(end, 90000); }
function pgInter() { if (PORTAL === "gm") return gmInter(); if (PORTAL === "gp") return gpInter();''')
# 3) pub de départ, comme Y8 : 1,5 s après l'entrée en jeu (le chargement est fini)
rep('if (PORTAL === "y8" && !y8Ad.started) { y8Ad.started = 1;', 'if (PORTAL === "gm" && !gmInter.started && !CREATOR) { gmInter.started = 1; setTimeout(() => { try { gmInter("depart"); } catch (e) {} }, 300); } /* V310.248a : pub de départ à l entrée en jeu, chargement fini */ if (PORTAL === "y8" && !y8Ad.started) { y8Ad.started = 1;')
open(p, "w", encoding="utf-8").write(s); print("248a ok")
