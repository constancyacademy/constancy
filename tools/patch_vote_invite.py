# INVITATION À VOTER (expert jeu, 2/12 21h · alerte de Thomas du 2/12 15h38 : « la note qu'il faut réélever, car on est descendu à 8,7 sur 10 »)
# Une seule invitation par partie, seulement sur CrazyGames, seulement chez un joueur qui a joué 5 min ou plus ET qui vient de réussir
# (au moins 60 s après la carte du coffre, donc après l'incendie) ou qui revient un autre jour.
# Jamais pendant une mission, une cinématique, le taxi, le feu, une carte ou un message d'aide. Aucune récompense, aucun lien, aucune flèche.
# Bandeau discret à la place du message d'aide (même position), qui se ferme seul après 6 s ou au toucher. Stat vote-invite-vue.
# Règles CrazyGames (docs.crazygames.com, Requirements, Gameplay, Quality, lues le 2/12) : Inviter à voter est permis, sans récompense ni promotion externe.
# Usage : python3 tools/patch_vote_invite.py index.html assets/i18n
import sys, json, os
src, idir = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
FR = "Tu aimes Constancy ? Un 👍 sur cette page nous aide à l'améliorer chaque jour."
EN = "Enjoying Constancy? A 👍 on this page helps us improve it every day."
a = 'setInterval(() => { try { cj2Tick(); } catch (e) {} }, 250);'
assert s.count(a) == 1, "cj2Tick"
b = a + '''
/* INVITATION À VOTER (expert jeu, 2/12 21h · note CrazyGames 8,7 → 9 et plus, alerte de Thomas du 2/12 15h38) : une seule par partie, porte cg seulement, joueur qui a joué 5 min ou plus et vient de réussir (60 s après la carte du coffre, donc après l'incendie) ou qui revient un autre jour · jamais pendant une mission, une cinématique ou une carte · aucune récompense, aucun lien · bandeau à la place du message d'aide, 6 s, se ferme seul */
const VOTE = { cd: 0, free: 0, lt: 0, el: 0 };
function voteHold(now) { cj2Hold(); try { if (J1S.on && !J1S.cur) J1S.next = Math.max(J1S.next || 0, now + 1500); } catch (e) {} } /* comme le coffre : la mission suivante du Jour 1 attend */
function voteTick() { const now = performance.now(); if (document.getElementById("voteInv")) { voteHold(now); return; } /* rien ne démarre pendant le bandeau */
  if (PORTAL !== "cg" || CREATOR || !P || P.dream || P.voteAsk) return; const dt = Math.min(1000, now - (VOTE.lt || now)); VOTE.lt = now;
  if (CJ2.done && !VOTE.cd) VOTE.cd = now; const back = !!(P.chestDay && P.chestDay !== todayStr()) || (P.playDates || []).length >= 2;
  if (document.hidden || CJ2.play < 300000 || !((VOTE.cd && now - VOTE.cd >= 60000) || back)) { VOTE.free = 0; VOTE.el = 0; return; }
  if (G.mission || G.mode !== "play" || CINE.on || (typeof TX !== "undefined" && TX.on) || (typeof FIRE !== "undefined" && FIRE.on && FIRE.st !== "done") || (typeof REXE !== "undefined" && REXE.on) || (typeof CY !== "undefined" && CY.on)) { VOTE.free = 0; VOTE.el = 0; return; } /* une mission, le taxi, le feu ou une cinématique : on attend la fin */
  if (!VOTE.el) VOTE.el = now; if (now - VOTE.el < 45000) voteHold(now); /* puis l'écran libre est gardé 45 s au plus : la mission suivante du Jour 1 attend */
  if (cj2Busy(now - VOTE.el > 8000) || (G.quiet && now < G.quiet) || document.querySelector(".chestc")) { VOTE.free = 0; return; } /* une carte, un titre de zone, le message « Livré. » (8 s au plus) finissent d'abord */
  VOTE.free += dt; if (VOTE.free < 1500) return; voteShow(); }
function voteShow() { P.voteAsk = todayStr(); saveNow(); stat("vote-invite-vue"); try { const h = $("help"); if (h && !G.mission) { h.classList.remove("on"); G.helpTimer = 0; } } catch (e) {} const d = document.createElement("div"); d.id = "voteInv"; d.className = "help"; d.textContent = "''' + FR + '''";
  d.style.pointerEvents = "auto"; const h = $("help"); if (h && h.parentNode) h.parentNode.insertBefore(d, h.nextSibling); else document.body.appendChild(d); /* à côté du message d'aide : même place à l'écran */ setTimeout(() => d.classList.add("on"), 400); /* le message d'aide d'avant finit de s'effacer (0,3 s) */
  const off = () => { d.classList.remove("on"); setTimeout(() => d.remove(), 400); }; d.addEventListener("click", off); setTimeout(off, 6400); }
setInterval(() => { try { voteTick(); } catch (e) {} }, 250);'''
s = s.replace(a, b)
open(src, "w", encoding="utf-8").write(s)
# dictionnaires : français → anglais (en.json), puis anglais → espagnol, portugais, allemand
T = {"en": (FR, EN), "es": (EN, "¿Te gusta Constancy? Un 👍 en esta página nos ayuda a mejorarlo cada día."),
     "pt": (EN, "Curtindo o Constancy? Um 👍 nesta página nos ajuda a melhorá-lo todos os dias."),
     "de": (EN, "Gefällt dir Constancy? Ein 👍 auf dieser Seite hilft uns, es jeden Tag zu verbessern.")}
for lg, (k, v) in T.items():
    p = os.path.join(idir, lg + ".json"); d = json.load(open(p, encoding="utf-8")); d[k] = v
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=None, separators=(",", ":"))
print("OK invitation à voter (cg) + 4 dictionnaires")
