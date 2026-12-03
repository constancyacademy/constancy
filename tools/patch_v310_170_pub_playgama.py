# V310.170 · pub Playgama (BUSINESS 3/12 2h30 et 15h : la qualification Playgama exige 0,30 pub affichée par partie, on est à 0,00) · porte pg SEULEMENT
# Une interstitielle Playgama (bridge.advertisement.showInterstitial) à la fin d'une mission réussie, dès que l'écran est libre : jamais pendant la conduite d'une mission,
# jamais pendant une cinématique (message de Thomas), le feu, le taxi, une carte ou l'invitation · la mission suivante du Jour 1 attend la fin de la pub (90 s au plus, le temps du message de Thomas après la 1re livraison)
# Au plus une toutes les 3 min (règle de l expert jeu, 3/12 10h30 · Playgama impose aussi son propre délai) · jeu en pause et son coupé pendant la pub · stats pub-pg-inter-demande / -vue / -ok / -vide
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('if (ok && PORTAL === "y8") setTimeout(() => { try { y8Ad("next", "mission-complete"); } catch (e) {} }, 2500); /* V310.153 */',
    'if (ok && PORTAL === "y8") setTimeout(() => { try { y8Ad("next", "mission-complete"); } catch (e) {} }, 2500); /* V310.153 */ if (ok && PORTAL === "pg" && !CREATOR) { pgInter.want = { t: performance.now() }; } /* V310.170 : pub Playgama dès que l\'écran est libre */')
CODE = r'''/* V310.170 · pub interstitielle Playgama à la fin d'une mission réussie (qualification Playgama : 0,30 pub par partie) · porte pg seulement */
function pgInter() { try { const br = PSDK.pg || window.bridge; if (PORTAL !== "pg" || CREATOR || !br || !br.advertisement || pgInter.busy) return; pgInter.busy = 1; pgInter.t = Date.now(); let open = 0, fin = 0; stat("pub-pg-inter-demande");
  const end = ok => { if (fin) return; fin = 1; pgInter.busy = 0; pgInter.t = Date.now(); try { br.advertisement.off("interstitial_state_changed", h); } catch (e) {} try { const c = SND.ctx; if (pgInter.mute && c) { pgInter.mute = 0; c.resume(); } } catch (e) {} if (open) adUnpause(); stat("pub-pg-inter-" + (ok ? "ok" : "vide")); };
  const h = st => { try { if (st === "opened") { if (!open) { open = 1; stat("pub-pg-inter-vue"); adPause(); const c = SND.ctx; if (c && c.state === "running") { c.suspend(); pgInter.mute = 1; } } } else if (st === "closed") end(open); else if (st === "failed") end(0); } catch (e) {} };
  br.advertisement.on("interstitial_state_changed", h); br.advertisement.showInterstitial(); setTimeout(() => { if (!open) end(0); }, 12000); } catch (e) { pgInter.busy = 0; } }
setInterval(() => { try { const w = pgInter.want; if (!w || PORTAL !== "pg") return; const now = performance.now(); if (now - w.t > 90000) { pgInter.want = null; return; } if (pgInter.busy || Date.now() - (pgInter.t || 0) < 180000) { if (pgInter.busy) return; pgInter.want = null; return; }
  try { if (J1S.on && !J1S.cur) J1S.next = Math.max(J1S.next || 0, now + 1500); } catch (e) {} /* la mission suivante du Jour 1 attend la pub */
  const busy = G.mode !== "play" || G.mission || G.inside || CINE.on || (typeof TX !== "undefined" && TX.on) || (typeof FIRE !== "undefined" && FIRE.on && FIRE.st !== "done") || (typeof REXE !== "undefined" && REXE.on) || (typeof CY !== "undefined" && CY.on) || document.querySelector(".chestc") || document.getElementById("voteInv") || [...document.querySelectorAll(".panel")].some(e => e.getClientRects().length);
  if (busy || now - w.t < 1800) return; pgInter.want = null; pgInter(); } catch (e) {} }, 500);
'''
rep('function y8Ad(type, name) {', CODE + 'function y8Ad(type, name) {')
open(p, "w", encoding="utf-8").write(s); print("OK pub Playgama", p)
