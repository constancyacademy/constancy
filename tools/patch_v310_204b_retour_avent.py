# V310.204 · LOT B · FAIRE REVENIR (file de l'Expert jeu, tâche 7 : 0 retour sur les 262 arrivées CrazyGames du 5/12 après 15h07, environ 2 % avant)
# Depuis V310.191, sur les plateformes, le joueur qui revient n'avait plus rien de spécial à voir (l'écran de retour est sauté, le coffre n'arrivait qu'en carte au bout d'une livraison).
# · 1,5 s après le départ au volant d'un AUTRE jour réel : une carte en haut, un toucher : « Jour N · Ton coffre » (15 000 $ + scooter doré) si le coffre est dû, sinon « Jour N · Ta série continue »
# · puis la case du jour du CALENDRIER DE L'AVENT (1er au 24 décembre) : cadeau qui monte chaque jour (500 $ + 250 $ par jour), case du 24 annoncée (un véhicule d'hiver) · jamais d'achat
# · la ligne sous l'objectif donne rendez-vous : « Demain : ta case du N décembre. » (après le coffre) · la carte de fin du Jour 1 annonce aussi la case et reste 3 s de plus
# · stats : jour2-carte, jour2, coffre-j2-ouvert (déjà là), avent-ouvert, avent-annonce
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ancre (%d) : %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('setInterval(() => { try { chestToast(); } catch (e) {} }, 2500);',
'''setInterval(() => { try { chestToast(); } catch (e) {} }, 2500);
/* V310.204 · LOT B : le joueur qui revient un autre jour réel (carte du jour puis case de l'Avent, un toucher, jamais d'achat) */
const RET = { t0: 0 };
function advDay() { const d = new Date(); return d.getMonth() === 11 && d.getDate() <= 24 ? d.getDate() : 0; }
function advGift(n) { return 500 + n * 250; }
function retBack() { try { const t = todayStr(); return (P.playDates || []).some(x => x && x < t) || !!(P.chestDay && P.chestDay !== t) || !!(P.chestPromise && P.chestPromise !== t); } catch (e) { return false; } }
function retTick() { if (!P || CREATOR || P.dream || P.retDay === todayStr() || !retBack()) return;
  if (G.mode !== "play" || !G.started || G.inside || (typeof CINE !== "undefined" && CINE.on) || document.querySelector("#guide,#lookCard,.chestc,#plLoad,#pkTitle")) { RET.t0 = 0; return; }
  const n = performance.now(); if (!RET.t0) RET.t0 = n; if (n - RET.t0 < 1500) return; P.retDay = todayStr(); saveNow(); retCard(); }
function retCard() { const day = Math.max(2, P.day || 2), due = chestDue(), adv = advDay() && !(P.advent || {})[advDay()]; stat("jour2-carte"); if (day === 2) stat("jour2"); G.chestTT = performance.now();
  const d = document.createElement("div"); d.className = "chestc chestt retc";
  d.innerHTML = due ? `<div class="ck">Jour ${day} · Ton coffre</div><div class="ct">Ton coffre t'attend</div><button class="btn" id="retGo" type="button">Ouvrir · +${fmtSp(CHEST_J2)} $ + scooter</button>` : `<div class="ck">Jour ${day}</div><div class="ct">Ta série continue</div><button class="btn" id="retGo" type="button">${adv ? "Ouvrir la case du jour" : "Continuer"}</button>`;
  document.body.appendChild(d); requestAnimationFrame(() => d.classList.add("in"));
  let gone = 0; const close = () => { if (gone) return; gone = 1; d.classList.remove("in"); setTimeout(() => d.remove(), 700); setTimeout(() => { try { advCard(); } catch (e) {} }, 900); };
  const b = d.querySelector("#retGo"); b.addEventListener("click", e => { e.stopPropagation(); if (due) { chestOpen(); b.textContent = `✓ +${fmtSp(CHEST_J2)} $ + scooter`; b.disabled = true; setTimeout(close, 1400); } else close(); });
  setTimeout(() => { if (!gone && document.body.contains(d)) { if (due && !P.chestOpen) { d.classList.remove("in"); setTimeout(() => d.remove(), 700); gone = 1; } else close(); } }, 12000); } /* coffre pas ouvert : il reviendra en carte (chestToast), la case de l'Avent attend */
function advCard() { const n = advDay(); if (!n || !P || (P.advent || {})[n] || document.querySelector(".advc")) return;
  const d = document.createElement("div"); d.className = "chestc chestt advc";
  d.innerHTML = `<div class="ck">Calendrier de l'Avent · ${n} décembre</div><div class="ct">Ta case du jour</div><button class="btn" id="advGo" type="button">Ouvrir · +${fmtSp(advGift(n))} $</button><div class="cw">${n < 24 ? "Le 24 : un véhicule d'hiver" : "Joyeux Noël !"}</div>`;
  document.body.appendChild(d); requestAnimationFrame(() => d.classList.add("in")); stat("avent-vu");
  let gone = 0; const close = () => { if (gone) return; gone = 1; d.classList.remove("in"); setTimeout(() => d.remove(), 700); };
  const b = d.querySelector("#advGo"); b.addEventListener("click", e => { e.stopPropagation(); if ((P.advent || {})[n]) return; P.advent = P.advent || {}; P.advent[n] = 1; addCash(advGift(n), true); saveNow(); stat("avent-ouvert"); b.textContent = `✓ +${fmtSp(advGift(n))} $`; b.disabled = true; try { navigator.vibrate && navigator.vibrate([20, 50, 40]); } catch (e) {} try { sfx.win && sfx.win(); } catch (e) {} setTimeout(close, 1600); });
  setTimeout(close, 12000); }
setInterval(() => { try { retTick(); } catch (e) {} }, 500);''')
# rendez-vous sous l'objectif : après le coffre, la case de demain
rep('''  if (el.__t !== t) { el.__t = t; el.textContent = t; el.classList.toggle("on", !!t); }''',
'''  if (!t && !CREATOR && P && !P.dream && P.chestOpen && advDay() && advDay() < 24) { t = `Demain : ta case du ${advDay() + 1} décembre.`; if (!G.advAn) { G.advAn = 1; stat("avent-annonce"); } } /* V310.204 : rendez-vous du lendemain */
  if (el.__t !== t) { el.__t = t; el.textContent = t; el.classList.toggle("on", !!t); }''')
# fin du Jour 1 : la carte annonce aussi la case de l'Avent et reste 3 s de plus
rep('''class="ck">Jour 1 ✓</div><div class="ct">Demain : <b>Jour 2 et ton coffre</b></div><div class="cr">+${fmtSp(CHEST_J2)} $ + ton premier scooter</div>${cal7(1)}''',
'''class="ck">Jour 1 ✓</div><div class="ct">Demain : <b>Jour 2 et ton coffre</b></div><div class="cr">+${fmtSp(CHEST_J2)} $ + ton premier scooter</div>${advDay() && advDay() < 24 ? `<div class="cw">+ ta case du calendrier de l'Avent</div>` : ""}${cal7(1)}''')
rep('''d.addEventListener("click", () => d.classList.remove("in")); setTimeout(() => { d.classList.remove("in"); setTimeout(() => d.remove(), 700); }, 6500); }''',
'''d.addEventListener("click", () => d.classList.remove("in")); if (advDay() && advDay() < 24) stat("avent-annonce"); setTimeout(() => { d.classList.remove("in"); setTimeout(() => d.remove(), 700); }, 9500); } /* V310.204 : 3 s de plus */''')
rep('function chestToast() { if (!chestDue() ||', 'function chestToast() { if (!chestDue() || (P.retDay !== todayStr() && retBack()) /* V310.204 : la carte du retour passe d\'abord */ ||')
open(P, 'w', encoding='utf-8').write(s); print('V310.204b appliqué')
