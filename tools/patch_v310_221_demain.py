# V310.221 · FILE DE L'EXPERT JEU 8/12 8h45, tâches 3 et 4 (refus CrazyGames : retour J1 2/5) · « UNE RAISON DE REVENIR DEMAIN »
# a) Carte « Demain » courte et non bloquante : case de l'Avent de demain (n° et montant), série de jours qui passe à N+1, compte à rebours jusqu'à minuit (heure du joueur), « Le 24 : un véhicule d'hiver »
#    · montrée après la 3e livraison, au clic sur GIVE UP ou EXIT, et après 6 min de jeu · une fois par raison et par session · stats demain-vu-<3e|exit|6min>
# b) Série de jours visible dès le Jour 2 : « 🔥 N » à côté de l'heure
# c) Tâche 4 : sur itch.io, Game Jolt, Newgrounds, Discord (lien autorisé), bouton « Reçois ta case chaque matin par e-mail » → garde de partie existante (portail-garde-demain)
#    · sur constancy.fr : « Reviens demain à partir de minuit. » (aucun envoi d'e-mail branché, donc aucune promesse) · jamais de lien sur cg, pg, pk, y8, gx
# d) Tests : ?jour=+N décale la date du jeu de N jours (tests/retour_j1.js)
import sys, json, os
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('<html lang="fr"><head><meta charset="utf-8">', '<html lang="fr"><head><meta charset="utf-8">\n<script>/* V310.221 : ?jour=+N décale la date (tests du retour du lendemain) */(function(){try{var m=/[?&]jour=([+-]?\\d+)/.exec(location.search);if(!m)return;var off=(+m[1])*864e5,RD=Date;function D(){var a=[].slice.call(arguments);if(!(this instanceof D))return new RD(RD.now()+off).toString();return a.length?new (Function.prototype.bind.apply(RD,[null].concat(a)))():new RD(RD.now()+off);}D.prototype=RD.prototype;D.now=function(){return RD.now()+off;};D.UTC=RD.UTC;D.parse=RD.parse;window.Date=D;window.__jourOff=+m[1];}catch(e){}})();</script>')
rep('" · JOUR " + P.day;', '" · JOUR " + P.day + ((P.streakDays || 1) >= 2 ? " · 🔥 " + P.streakDays : ""); /* V310.221b */')
rep('[/^portail-carte-(coupe|jeu|bilan)$/, "pcarte"], [/^portail-garde-(coupe|jeu|bilan|menu)$/, "pgarde"]', '[/^portail-carte-(coupe|jeu|bilan|demain)$/, "pcarte"], [/^portail-garde-(coupe|jeu|bilan|menu|demain)$/, "pgarde"]')
rep('$("quitBtn").addEventListener("click", () => { if (G.mode === "play" && G.mission) confirmQuit();', '$("quitBtn").addEventListener("click", () => { try { tmwWant("exit"); } catch (e) {} if (G.mode === "play" && G.mission) confirmQuit();')
rep('$("exitBtn").addEventListener("click", toggleCar);', '$("exitBtn").addEventListener("click", toggleCar); $("exitBtn").addEventListener("click", () => { try { tmwWant("exit"); } catch (e) {} });')
rep('function j1Rearm() {', r'''/* V310.221a · CARTE « DEMAIN » */ const TMW = { want: "", seen: {}, t0: 0, play: 0, lt: 0, el: null, iv: 0 };
function tmwWant(w) { if (!P || CREATOR || TMW.seen[w] || TMW.el) return; TMW.want = w; TMW.t0 = performance.now(); }
function tmwLeft() { const n = new Date(), m = new Date(n.getFullYear(), n.getMonth(), n.getDate() + 1, 0, 0, 0), s = Math.max(0, Math.floor((m - n) / 1000)); return [Math.floor(s / 3600), Math.floor(s / 60) % 60, s % 60].map(v => String(v).padStart(2, "0")).join(":"); }
function tmwShow(w) { TMW.seen[w] = 1; TMW.want = ""; const n = new Date(), dec = n.getMonth() === 11, tom = n.getDate() + 1, adv = dec && tom <= 24, sd = (P.streakDays || 1) + 1, link = ["itch", "gj", "ng", "dc"].includes(PORTAL);
  if (!document.getElementById("tmwCss")) { const st = document.createElement("style"); st.id = "tmwCss"; st.textContent = ".chestc.tmwc{top:auto;bottom:calc(205px + env(safe-area-inset-bottom,0px));z-index:58;cursor:default}.chestc.tmwc .btn{font-size:14px;padding:9px 12px;margin-top:8px!important;width:100%}.chestc.tmwc .ct{font-size:18px}"; document.head.appendChild(st); } const d = document.createElement("div"); d.className = "chestc chestt tmwc";
  d.innerHTML = `<div class="ck">Demain</div><div class="ct">${adv ? `Case de l'Avent n°${tom} · +${fmtSp(advGift(tom))} $` : `Prime de retour · +${fmtSp(Math.min(1000, 150 * sd))} $`}</div><div class="cx">🔥 Ta série passe à ${sd} jours</div><div class="cw">⏳ <span class="tmwT">${tmwLeft()}</span>${adv && tom < 24 ? `<span> · </span><span>Le 24 : un véhicule d'hiver</span>` : ""}</div>${link ? `<button class="btn alt" id="tmwMail" type="button" style="margin-top:10px">Reçois ta case chaque matin par e-mail</button>` : !PORTAL ? `<div class="cw" style="margin-top:6px">Reviens demain à partir de minuit.</div>` : ""}<button class="btn" id="tmwGo" type="button" style="margin-top:10px">Continuer à rouler</button>`;
  document.body.appendChild(d); TMW.el = d; requestAnimationFrame(() => d.classList.add("in")); stat("demain-vu-" + w); if (link) stat("portail-carte-demain");
  const close = () => { if (!TMW.el) return; clearInterval(TMW.iv); d.classList.remove("in"); setTimeout(() => { try { d.remove(); } catch (e) {} }, 700); TMW.el = null; };
  TMW.iv = setInterval(() => { try { const t = d.querySelector(".tmwT"); if (t) t.textContent = tmwLeft(); } catch (e) {} }, 1000);
  d.querySelector("#tmwGo").addEventListener("click", e => { e.stopPropagation(); stat("demain-ok"); close(); });
  const m = d.querySelector("#tmwMail"); if (m) m.addEventListener("click", e => { e.stopPropagation(); close(); try { portalKeep("demain"); } catch (er) {} });
  setTimeout(close, 9000); }
function tmwTick() { try { if (!P || CREATOR || P.dream) return; const now = performance.now(), dt = Math.min(1000, now - (TMW.lt || now)); TMW.lt = now; if (G.mode === "play" && G.started && !document.hidden) TMW.play += dt; if (G.mode === "play" && G.started && !TMW.pd) { TMW.pd = 1; const t = todayStr(); P.playDates = P.playDates || []; if (!P.playDates.includes(t)) { P.playDates.push(t); saveNow(); } } /* le 1er jour compte aussi : le lendemain, la carte du retour et la case de l'Avent arrivent */
    if (TMW.d0 == null && G.mode === "play" && G.started) TMW.d0 = P.deliveries || 0; if (TMW.d0 != null && (P.deliveries || 0) >= Math.max(3, TMW.d0 + 3) && !TMW.seen["3e"] && !TMW.want) tmwWant("3e"); /* 3 livraisons dans la session (la 3e du Jour 1) */
    if (TMW.play >= 360000 && !TMW.seen["6min"] && !TMW.want) tmwWant("6min");
    if (!TMW.want || TMW.el) return; if (now - TMW.t0 > 45000) { TMW.seen[TMW.want] = 1; TMW.want = ""; return; }
    const busy = G.mode !== "play" || !G.started || (typeof CINE !== "undefined" && CINE.on) || G.msgOn || G.lookWait || !!document.querySelector("#guide,#lookCard,.chestc,#plLoad,#pphone,.pkeep,#screen:not(.hidden) .card"); if (busy) return; tmwShow(TMW.want); } catch (e) {} }
setInterval(tmwTick, 500);
function j1Rearm() {''')
rep('const GAME_V = "310.220";', 'const GAME_V = "310.221";')
open(p, "w", encoding="utf-8").write(s)
d = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
EN = {"Demain": "Tomorrow", "Case de l'Avent n°#": "Advent box no. #", "Prime de retour": "Comeback bonus", "🔥 Ta série passe à # jours": "🔥 Your streak goes to # days", "Continuer à rouler": "Keep driving", "Reçois ta case chaque matin par e-mail": "Get your Advent box by e-mail every morning", "Reviens demain à partir de minuit.": "Come back tomorrow after midnight."}
TR = {"es": {"Tomorrow": "Mañana", "Advent box no. #": "Casilla de Adviento n.º #", "Comeback bonus": "Bono de regreso", "🔥 Your streak goes to # days": "🔥 Tu racha sube a # días", "Keep driving": "Seguir conduciendo", "Get your Advent box by e-mail every morning": "Recibe tu casilla cada mañana por e-mail", "Come back tomorrow after midnight.": "Vuelve mañana después de medianoche."},
      "pt": {"Tomorrow": "Amanhã", "Advent box no. #": "Caixa do Advento n.º #", "Comeback bonus": "Bônus de retorno", "🔥 Your streak goes to # days": "🔥 Sua sequência vai para # dias", "Keep driving": "Continuar dirigindo", "Get your Advent box by e-mail every morning": "Receba sua caixa toda manhã por e-mail", "Come back tomorrow after midnight.": "Volte amanhã depois da meia-noite."},
      "de": {"Tomorrow": "Morgen", "Advent box no. #": "Adventstürchen Nr. #", "Comeback bonus": "Rückkehrbonus", "🔥 Your streak goes to # days": "🔥 Deine Serie steigt auf # Tage", "Keep driving": "Weiterfahren", "Get your Advent box by e-mail every morning": "Dein Türchen jeden Morgen per E-Mail", "Come back tomorrow after midnight.": "Komm morgen nach Mitternacht wieder."},
      "ru": {"Tomorrow": "Завтра", "Advent box no. #": "Окошко адвента № #", "Comeback bonus": "Бонус за возвращение", "🔥 Your streak goes to # days": "🔥 Твоя серия — уже # дн.", "Keep driving": "Ехать дальше", "Get your Advent box by e-mail every morning": "Окошко каждое утро на e-mail", "Come back tomorrow after midnight.": "Возвращайся завтра после полуночи."}}
def upd(f, m):
    raw = open(f, encoding="utf-8").read(); j = json.loads(raw); n = 0; ind = 1 if raw.startswith("{\n") else None
    for k, v in m.items():
        if k not in j: j[k] = v; n += 1
    open(f, "w", encoding="utf-8").write(json.dumps(j, ensure_ascii=False, indent=ind) if ind else json.dumps(j, ensure_ascii=False, separators=(",", ":"))); return n
print("221 ok", upd(os.path.join(d, "en.json"), EN), *[(L, upd(os.path.join(d, L + ".json"), m)) for L, m in TR.items()])
