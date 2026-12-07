#!/usr/bin/env python3
"""V310.205a (expert jeu, 7/12) · L'identifiant du joueur survit quand la plateforme rend la partie sans le localStorage.
Usage : python3 tools/patch_v310_205a_id_survit.py index.html
4 remplacements exacts sur le source de V310.204 (56e587b). S'arrête sans rien écrire si un morceau manque."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
R = [
 # 1. Script de démarrage : si le localStorage a perdu l'identifiant mais garde la partie, reprendre P.pid de la partie · noter l'identifiant créé à l'instant (provisoire)
 ('var id=localStorage.getItem("cst-pl-id");if(!id){id=Math.random().toString(36).slice(2,10)+Math.random().toString(36).slice(2,6);localStorage.setItem("cst-pl-id",id);}',
  'var id=localStorage.getItem("cst-pl-id");if(!id){try{var sv=JSON.parse(localStorage.getItem("constancy-beta-v1")||"null");if(sv&&sv.pid&&/^[a-z0-9]{6,14}$/.test(sv.pid))id=sv.pid;}catch(e){}}if(!id){id=Math.random().toString(36).slice(2,10)+Math.random().toString(36).slice(2,6);try{sessionStorage.setItem("cst-pl-tmp",id);}catch(e){}}localStorage.setItem("cst-pl-id",id);/* V310.205a (expert) : identifiant repris de la partie */'),
 # 2. plId : localStorage, sinon P.pid · si l'identifiant du localStorage vient d'être créé au démarrage et que la partie (rendue ensuite par la plateforme) porte un autre P.pid, on reprend P.pid
 ('function plId() { try { let id = localStorage.getItem("cst-pl-id"); if (!id) {',
  'function plId() { try { let id = localStorage.getItem("cst-pl-id"); const pp = (typeof P !== "undefined" && P && P.pid && /^[a-z0-9]{6,14}$/.test(P.pid)) ? P.pid : ""; let tmp = ""; try { tmp = sessionStorage.getItem("cst-pl-tmp") || ""; } catch (e) {} if (pp && pp !== id && (!id || id === tmp)) { id = pp; localStorage.setItem("cst-pl-id", id); try { sessionStorage.removeItem("cst-pl-tmp"); } catch (e) {} window.__plIdRepris = 1; } /* V310.205a (expert) : la partie garde l\'identifiant */ if (!id) {'),
 # 3. plSend : rang et étape repris de la partie quand le localStorage est vide · &rv=1 pour un joueur arrivé un autre jour réel
 ('if (!PL.rank) { const r = +(localStorage.getItem("cst-pl-rank") || 0); if (r) { PL.rank = r; PL.step = localStorage.getItem("cst-pl-step") || ""; } }',
  'if (!PL.rank) { const r = +(localStorage.getItem("cst-pl-rank") || 0); if (r) { PL.rank = r; PL.step = localStorage.getItem("cst-pl-step") || ""; } else if (P && P.plRank) { PL.rank = P.plRank; PL.step = P.plStep || ""; localStorage.setItem("cst-pl-rank", String(P.plRank)); if (P.plStep) localStorage.setItem("cst-pl-step", P.plStep); } } /* V310.205a (expert) : l\'étape revient avec la partie */'),
 ('"&nl=" + (PL.nl || 1) +',
  '"&nl=" + (PL.nl || 1) + (P && P.firstD != null && Math.floor((Date.now() - new Date().getTimezoneOffset() * 60000) / 864e5) > P.firstD ? "&rv=1" : "") /* V310.205a (expert) : joueur qui revient un autre jour réel */ +'),
 # 4. plHit : l'étape la plus loin est aussi écrite dans la partie
 ('localStorage.setItem("cst-pl-rank", String(st[0])); localStorage.setItem("cst-pl-step", st[1]); } plSend();',
  'localStorage.setItem("cst-pl-rank", String(st[0])); localStorage.setItem("cst-pl-step", st[1]); if (P) { P.plRank = st[0]; P.plStep = st[1]; } } plSend();'),
]
for a, b in R:
    n = s.count(a)
    if n != 1:
        sys.exit("ARRÊT : morceau trouvé %d fois (attendu 1) : %s" % (n, a[:90]))
for a, b in R:
    s = s.replace(a, b)
open(f, "w", encoding="utf-8").write(s)
print("OK · V310.205a appliqué (%d remplacements)" % len(R))
