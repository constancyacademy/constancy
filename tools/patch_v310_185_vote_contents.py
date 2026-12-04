# V310.185 · expert jeu (3/12 19h40, reporté sur main 9829e2e le 4/12) · ordre 3 de Thomas (note jamais sous 9, viser 9,5) : l'invitation à voter (V310.163) ne s'affiche plus qu'aux joueurs qui passent un bon moment.
# Conditions EN PLUS des anciennes : médiane des i/s de la partie 25 ou plus (au moins 20 secondes mesurées), aucun gel de plus de 2 s pendant la partie, une mission réussie dans les 2 dernières minutes.
# Sinon rien (on attend une meilleure occasion, un gel ferme l'invitation pour la partie). Stats : vote-invite-ok, vote-invite-saute-fps, vote-invite-saute-gel, vote-invite-attend-mission. CrazyGames seulement, rien ne change à l'image.
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('const VOTE = { cd: 0, free: 0, lt: 0, el: 0 };',
    'const VOTE = { cd: 0, free: 0, lt: 0, el: 0, fs: [], fn: 0, f0: 0, pf: 0, gel: 0, win: 0, sk: {} }; /* V310.185 (expert) : fs = i/s seconde par seconde (2 min), gel = dernier gel de plus de 2 s, win = dernière mission réussie */\n'
    'function voteFrame() { const n = performance.now(); if (document.hidden || G.mode !== "play") { VOTE.pf = 0; VOTE.f0 = 0; VOTE.fn = 0; return; } if (VOTE.pf && n - VOTE.pf > 2000) VOTE.gel = n; VOTE.pf = n; if (!VOTE.f0) { VOTE.f0 = n; VOTE.fn = 0; return; } VOTE.fn++; if (n - VOTE.f0 >= 1000) { VOTE.fs.push(VOTE.fn * 1000 / (n - VOTE.f0)); if (VOTE.fs.length > 120) VOTE.fs.shift(); VOTE.f0 = n; VOTE.fn = 0; } }\n'
    'function voteSkip(k) { if (VOTE.sk[k]) return; VOTE.sk[k] = 1; try { stat("vote-invite-" + k); } catch (e) {} }\n'
    'function voteGood(now) { const a = VOTE.fs.slice().sort((x, y) => x - y); if (a.length < 20 || a[a.length >> 1] < 25) { voteSkip("saute-fps"); return false; } if (VOTE.gel) { voteSkip("saute-gel"); return false; } if (!VOTE.win || now - VOTE.win > 120000) { voteSkip("attend-mission"); return false; } return true; } /* V310.185 (expert) : seulement les joueurs qui passent un bon moment */')
rep('VOTE.free += dt; if (VOTE.free < 1500) return; voteShow(); }',
    'VOTE.free += dt; if (VOTE.free < 1500) return; if (!voteGood(now)) { VOTE.free = 0; return; } try { stat("vote-invite-ok"); } catch (e) {} voteShow(); }')
rep('function fpsTick(dt) { try { fpsMeasure(dt); } catch (e) {}',
    'function fpsTick(dt) { try { fpsMeasure(dt); } catch (e) {} try { voteFrame(); } catch (e) {} /* V310.185 (expert) */')
rep('function endMission(ok) {\n  const M = G.mission; if (!M) return;',
    'function endMission(ok) {\n  const M = G.mission; if (!M) return; if (ok) try { VOTE.win = performance.now(); } catch (e) {} /* V310.185 (expert) : mission réussie, pour l\'invitation à voter */')
s, k = re.subn(r'const GAME_V = "310\.\d+";', 'const GAME_V = "310.185";', s); assert k == 1, 'GAME_V'
open(p, "w", encoding="utf-8").write(s); print("OK vote des contents", p)
