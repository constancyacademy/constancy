# V310.157 (sprint 2/12, coffre J2) · RÉTENTION J1 : UNE VRAIE RAISON DE REVENIR DEMAIN
# Plateformes seulement (PORTAL défini, hors mode créateur) · constancy.fr ne change pas.
# 1. Jour 1 : le coffre du Jour 2 ne part plus 2,6 à 4,2 s après la 1re livraison (en même temps que la cinématique, « Make it yours » et le taxi).
#    La promesse est gardée tout de suite dans la sauvegarde (P.chestPromise, le coffre sera bien là demain même si le joueur part avant),
#    la carte attend la FIN DE L'INCENDIE (FIRE.st « done », ou un incendie déjà fini plus tôt dans la journée), puis l'écran libre 2,5 s
#    (aucune mission, cinématique, taxi, feu, Rex, cyclone, carte, guide, bandeau, bulle, titre de zone), et s'affiche SEULE 6,5 s
#    (la livraison suivante et l'éclair attendent, les bulles sont mises en file, le titre de zone est masqué) avec ce que le Jour 2 apporte
#    de vrai : le coffre +3 000 $ et le Rex qui s'échappe du parc. Filet : sans fin d'incendie, après 6 min de jeu actif, jamais pendant une mission.
# 2. Jour 2 réel : l'écran de retour n'est plus passé tout seul derrière l'écran de chargement quand un coffre attend : il s'ouvre sur le coffre
#    (en haut, en grand), un toucher l'ouvre (+3 000 $, stat coffre-j2-ouvert) et lance la partie 1,8 s plus tard (un seul geste).
# 3. Le Rex s'échappe dès le Jour 2 réel sur les plateformes (avant : jour de jeu 2, soit 24 min de jeu), pour que la carte dise vrai.
# Stats : coffre-j2-vu (existante) + coffre-j2-vu-feu / coffre-j2-vu-6min / coffre-j2-vu-avant (raison), coffre-j2-ecran (écran de retour sur le coffre).
# Usage : python3 tools/patch_coffre_j2.py index.html [assets/i18n]
import sys, os, json
p = sys.argv[1]; s = open(p, encoding="utf-8").read()

# 1. bloc du coffre des plateformes, juste avant chestCard, et report de la carte sur les plateformes
a = 'function chestCard() { if (!P || P.chestDay || G.mode !== "play") return; P.chestDay = todayStr();'
blk = r'''/* V310.157 (sprint 2/12, coffre J2) : sur les plateformes, la carte « Demain : Jour 2 et ton coffre » partait avec la cinématique, « Make it yours » et le taxi, personne ne la lisait · la promesse est gardée dès la 1re livraison, la carte attend la fin de l'incendie (filet : 6 min de jeu), puis un écran libre, et passe seule 6,5 s, la suite du Jour 1 attend · au retour du lendemain, l'écran de retour s'ouvre sur le coffre, ouvert en un toucher */
const CJ2 = { go: 0, arm: 0, ready: 0, why: "", free: 0, play: 0, lt: 0, on: 0, done: 0, q: 0 };
function cj2Arm() { if (!P) return; if (!CJ2.arm) CJ2.arm = performance.now(); if (!P.chestDay && !P.chestPromise) { P.chestPromise = todayStr(); saveNow(); } }
function cj2Hold() { const n = performance.now(); if (G.j1Arm) G.j1Arm = n; if (G.eclairArm) G.eclairArm = n; }
function cj2Busy(relax) { if (G.mode !== "play" || !G.started || G.mission || G.inside || G.entering || G.map3d || G.race || CINE.on || G.lookWait) return true;
  if ((typeof TX !== "undefined" && TX.on) || (typeof FIRE !== "undefined" && FIRE.on && FIRE.st !== "done") || (typeof REXE !== "undefined" && REXE.on) || (typeof CY !== "undefined" && CY.on) || (G.quiet && performance.now() < G.quiet)) return true;
  if (document.querySelector("#guide,#lookCard,.chestc,#pkTitle,#plLoad,#r3Ban,#txBar,#rexGauge,#cyGauge,#ctBar,#notes .note-bar") || (ZT.el && +ZT.el.style.opacity > 0.05)) return true; if (relax) return false;
  const h = $("help"); return !!(h && h.classList.contains("on")); }
function cj2Tick() { if (!PORTAL || CREATOR || !P || P.dream) return; const now = performance.now(), dt = Math.min(1000, now - (CJ2.lt || now)); CJ2.lt = now; if (G.mode === "play" && G.started && !document.hidden) CJ2.play += dt;
  if (CJ2.on) { cj2Hold(); try { if (ZT.el) ZT.t = 0; } catch (e) {} if (!document.querySelector(".chestc.cj2d")) { CJ2.on = 0; CJ2.done = 1; try { if (ZT.el) ZT.el.style.visibility = ""; } catch (e) {} if (CJ2.q) { if (G.quiet === CJ2.q) { try { endQuiet(); } catch (e) {} } CJ2.q = 0; } } return; }
  if (CJ2.done || P.chestDay || P.chestOpen) return; if (!CJ2.arm) { if ((P.deliveries || 0) >= 1 && !chestDue()) cj2Arm(); else return; }
  if (!CJ2.ready) { const fd = typeof FIRE !== "undefined" && ((FIRE.st === "done") || (!FIRE.on && P.fire && P.fire.day === P.day)); if (fd || CJ2.play >= 360000) { CJ2.ready = now; CJ2.why = fd ? (FIRE.st === "done" ? "feu" : "avant") : "6min"; } else return; }
  const w = now - CJ2.ready; if (w < 90000) cj2Hold(); /* la livraison suivante attend la carte (90 s au plus) */
  if (cj2Busy(w > 40000)) { CJ2.free = 0; return; } CJ2.free += dt; if (CJ2.free < 2500) return; cj2Show(); }
function cj2Show() { CJ2.go = 1; try { chestCard(); } catch (e) {} CJ2.go = 0; if (!P.chestDay) return; stat("coffre-j2-vu-" + CJ2.why); const d = [...document.querySelectorAll(".chestc")].pop(); if (!d) { CJ2.done = 1; return; }
  try { const h = $("help"); if (h && !G.mission) { h.classList.remove("on"); G.helpTimer = 0; } if (ZT.el) { ZT.el.style.opacity = 0; ZT.t = 0; ZT.el.style.visibility = "hidden"; } } catch (e) {} /* plus rien d'autre à l'écran : le message d'aide d'avant (aucune mission en cours) et le titre de zone s'effacent */
  d.classList.add("cj2d"); const x = document.createElement("div"); x.className = "cx"; x.textContent = "🦖 Demain aussi : le Rex s'échappe du parc."; const cw = d.querySelector(".cw"); d.insertBefore(x, cw || null);
  d.style.pointerEvents = "none"; setTimeout(() => { d.style.pointerEvents = ""; }, 2500); /* pas de fermeture par un toucher de conduite */ CJ2.on = 1; if (!(G.quiet && performance.now() < G.quiet)) { G.quiet = CJ2.q = performance.now() + 7600; } }
setInterval(() => { try { cj2Tick(); } catch (e) {} }, 250);
function cj2Back() { if (!PORTAL || CREATOR || !chestDue()) return; const pn = screen.querySelector(".panel"), cw = pn && pn.querySelector(".chestw"), go = $("chestGo"), w = $("wgo"); if (!cw || !go) return;
  pn.insertBefore(cw, pn.firstChild); cw.classList.add("cj2b"); { const t = document.createElement("div"); t.className = "ct"; t.textContent = "Ton coffre t'attend"; cw.insertBefore(t, go); const r = document.createElement("div"); r.className = "cx"; r.textContent = "🦖 Aujourd'hui : le Rex s'échappe du parc."; cw.appendChild(r); }
  if (w) { w.__plc = 1; w.classList.add("alt"); w.addEventListener("click", () => { window.__pkWait = 0; }); } window.__pkWait = 1; /* l'écran de chargement ne passe plus cet écran tout seul */ stat("coffre-j2-ecran");
  const ov = document.getElementById("plLoad"); if (ov) { ov.style.transition = "opacity .5s"; ov.style.opacity = "0"; setTimeout(() => ov.remove(), 600); }
  go.addEventListener("click", () => { cw.classList.add("open"); setTimeout(() => { const b = $("wgo"); if (b && b.isConnected && G.mode !== "play") b.click(); }, 1800); }); }
'''
b = blk + 'function chestCard() { if (!P || P.chestDay || G.mode !== "play") return; if (PORTAL && !CREATOR && !CJ2.go) { cj2Arm(); return; } /* V310.157 */ P.chestDay = todayStr();'
assert s.count(a) == 1, "site chestCard"; s = s.replace(a, b)

# 2. écran de retour : le coffre en premier, ouvert en un toucher
a = 'on("chestGo", chestOpen);'
b = 'on("chestGo", chestOpen); cj2Back(); /* V310.157 */'
assert s.count(a) == 1, "site welcomeBack"; s = s.replace(a, b)

# 3. le Rex s'échappe dès le Jour 2 réel sur les plateformes
a = '(P.day || 1) >= 2 && !(P.rexE && P.rexE.d === todayStr())'
b = '((P.day || 1) >= 2 || (PORTAL && (P.playDates || []).length >= 2) /* V310.157 (sprint 2/12, coffre J2) : promis sur la carte du coffre */) && !(P.rexE && P.rexE.d === todayStr())'
assert s.count(a) == 1, "site rexEscEligible"; s = s.replace(a, b)

a = 'if (Math.hypot(o.x - gx, o.z - gz) < 1500) rexEscStart();'
b = 'if (Math.hypot(o.x - gx, o.z - gz) < ((PORTAL && !P.rexE && (P.playDates || []).length >= 2) ? 4000 : 1500)) rexEscStart(); /* V310.157 (sprint 2/12, coffre J2) : la 1re évasion du Rex au Jour 2 réel part de toute la ville (maison à 2,9 km du portail) */'
assert s.count(a) == 1, "site rex rayon"; s = s.replace(a, b)

# 4. styles
a = '.chestt .btn{margin-top:10px;width:100%}'
b = (a + '\n/* V310.157 (sprint 2/12, coffre J2) */ .chestc .cx,.chestw .cx{font:700 12px Inter,sans-serif;color:#ffd27a;margin:2px 0 8px}'
     '.chestw.cj2b{margin:0 0 14px;padding:16px 14px 12px;text-align:center;background:linear-gradient(160deg,rgba(94,240,160,.16),rgba(255,45,149,.12));box-shadow:inset 0 0 0 1.5px rgba(94,240,160,.55),0 0 26px rgba(94,240,160,.25)}'
     '.chestw.cj2b .ct{font:400 26px/1.15 "EB Garamond",Georgia,serif;margin:6px 0 2px;color:#fff}.chestw.cj2b .cx{margin:10px 0 0}'
     '.chestw.cj2b .btn{width:100%;font-size:17px;padding:16px;animation:cj2p 1.6s ease-in-out infinite}.chestw.cj2b.open .btn{animation:none}'
     '@keyframes cj2p{0%,100%{box-shadow:0 0 0 0 rgba(94,240,160,.0)}50%{box-shadow:0 0 0 6px rgba(94,240,160,.28)}}')
assert s.count(a) == 1, "site css"; s = s.replace(a, b)

open(p, "w", encoding="utf-8").write(s)

# 5. textes : clés françaises → anglais (assets/i18n/en.json), puis anglais → es, pt, de
d = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
EN = {"🦖 Demain aussi : le Rex s'échappe du parc.": "🦖 Also tomorrow: the Rex breaks out of the park.",
      "🦖 Aujourd'hui : le Rex s'échappe du parc.": "🦖 Today: the Rex breaks out of the park."}
X = {"es": {"🦖 Also tomorrow: the Rex breaks out of the park.": "🦖 Mañana también: el Rex se escapa del parque.", "🦖 Today: the Rex breaks out of the park.": "🦖 Hoy: el Rex se escapa del parque."},
     "pt": {"🦖 Also tomorrow: the Rex breaks out of the park.": "🦖 Amanhã também: o Rex foge do parque.", "🦖 Today: the Rex breaks out of the park.": "🦖 Hoje: o Rex foge do parque."},
     "de": {"🦖 Also tomorrow: the Rex breaks out of the park.": "🦖 Auch morgen: Der Rex bricht aus dem Park aus.", "🦖 Today: the Rex breaks out of the park.": "🦖 Heute: Der Rex bricht aus dem Park aus."}}
n = 0
for lang, add in [("en", EN)] + list(X.items()):
    f = os.path.join(d, lang + ".json")
    if not os.path.exists(f): continue
    j = json.load(open(f, encoding="utf-8"))
    for k, v in add.items():
        if k not in j: j[k] = v; n += 1
    json.dump(j, open(f, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("OK V310.157 coffre J2 · carte après l'incendie (plateformes), écran de retour sur le coffre, Rex au Jour 2 réel ·", n, "textes ajoutés")
