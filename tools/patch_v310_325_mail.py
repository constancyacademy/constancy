#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · MAIL1 et MAIL2 : l'adresse demandée au bon moment sur constancy.fr (fiche 7 du • Planificateur, 27.12 à 17h27).
· Premier moment : au moins 1 billet ramassé, 60 s de jeu, et 3 s d'arrêt choisi par le joueur. Titre : « Garde tes billets et tes +5 000 $ ».
· Il ne s'arrête jamais : après la 1re livraison payée, au premier arrêt. Jamais en roulant (avant : au bout de 14 s même en roulant).
· « Plus tard » : plus rien avant la 3e livraison ou le lendemain. Le retour au bout de 5 minutes (après la case ou le coffre du même jour) disparaît. Deux demandes par jour au plus.
· Jamais pendant une scène, la soucoupe, un saut, une poursuite. constancy.fr seulement, plateformes inchangées, écran, cadeau et textes légaux inchangés.
· Téléphone couché : « Plus tard » toujours visible en haut à droite, clavier ouvert compris (avant : sous le bas de l'écran).
· Au tableau : ecran-email-<moment>, email-plus-tard-<moment>, email-ok-<moment> (billet, livraison1, livraison3, coffre).
?mail2=0 pour revenir. Usage : python3 tools/patch_v310_325_mail.py index.html · rejouable."""
MARQUE = "const ML2 = "
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("function emailMoment(dt) { if (PORTAL) { portalMoment(dt); return; }", r"""/* V310.325 (MAIL1, MAIL2) · ?mail2=0 */
const ML2 = !/[?&]mail2=0\b/.test(location.search);
function mailPeut() { return (P.emJour === todayStr() ? P.emJourN || 0 : 0) < 2; }
function mailNote() { if (P.emJour !== todayStr()) { P.emJour = todayStr(); P.emJourN = 0; } P.emJourN++; }
function mailTick(dt) {
  if (P.email || P.dream || DREAM.on || CREATOR || G.emailGate || G.mode !== "play" || G.entering || G.inside || G.race || G.ufoRide || G.para || G.saut || G.stars || (CINE && CINE.on) || document.getElementById("guide")) { G.emT = 0; return; }
  P.playS = (P.playS || 0) + dt; const d = P.deliveries || 0, dit = P.emLaterJ === todayStr();
  const w = !P.emA1 && d < 1 && (P.billetsN || 0) >= 1 && P.playS >= 60 ? "billet" : !P.emA1 && d >= 1 ? "livraison1" : d >= 3 && !P.emA3 && P.emailLater ? "livraison3" : "";
  const v = G.onFoot ? Math.abs(G.me.speed || G.me.v || 0) : Math.abs((G.car && G.car.v) || 0); if (!w || v > (G.onFoot ? 0.6 : 1) || !mailPeut()) { G.emT = 0; return; }
  if (!G.emT) G.emT = performance.now(); if (performance.now() - G.emT < (w === "billet" ? 3000 : 4500)) return; G.emT = 0; if (w === "livraison3") P.emA3 = 1; else P.emA1 = 1; mailNote(); saveNow(); openEmailGate(null, 0, w); }
function emailMoment(dt) { if (PORTAL) { portalMoment(dt); return; } if (ML2) { mailTick(dt); return; }""")
rep("|| !P.emailLater || G.emailGate || P.emReDay === todayStr()) return;", "|| !P.emailLater || G.emailGate || P.emReDay === todayStr() || (ML2 && (P.emLaterJ === todayStr() || !mailPeut()))) return;")
rep("P.emReDay = todayStr(); saveNow();", "P.emReDay = todayStr(); if (ML2) mailNote(); saveNow();")
rep('on("emLater", () => { P.emailLater = (P.emailLater || 0) + 1;', 'on("emLater", () => { P.emailLater = (P.emailLater || 0) + 1; P.emLaterJ = todayStr();')
rep("RBILL.n++; addCash(50);", "RBILL.n++; P.billetsN = (P.billetsN || 0) + 1; addCash(50);")
rep('saveNow(); stat("email-ok");', 'saveNow(); stat("email-ok"); if (G.emCtx) stat("email-ok-" + G.emCtx);')
rep(''': shT("Garde ta <em style=\\"color:#ff6fbf;font-style:normal\\">partie</em> et tes''', ''': ctx === "billet" ? shT("Garde tes <em style=\\"color:#ff6fbf;font-style:normal\\">billets</em> et tes +5\\u202f000\\u202f$", "Keep your <em style=\\"color:#ff6fbf;font-style:normal\\">cash</em> and your +$5,000") : shT("Garde ta <em style=\\"color:#ff6fbf;font-style:normal\\">partie</em> et tes''')
rep('${ctx ? `<style>#screen .eg .egh{display:none}</style>', '${ctx ? `<style>#screen .eg .egh{display:none}${ML2 ? "@media (orientation:landscape) and (max-height:560px){#screen #emLater{position:fixed;z-index:5;top:calc(10px + env(safe-area-inset-top,0px));right:max(14px,env(safe-area-inset-right,0px));margin:0!important;padding:11px 18px!important;border-radius:999px;background:rgba(20,10,34,.86)!important;border:1px solid rgba(255,255,255,.28)!important;text-decoration:none!important;opacity:1!important}}" : ""}</style>')
open(f, "w", encoding="utf-8").write(s); print("posé")
