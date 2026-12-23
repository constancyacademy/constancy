# V310.321 · LR1a (• Planificateur 23.12, priorité de Thomas du 23.12 à 09h24 : des boutiques vivantes) · base V310.320, GAME_V inchangé
#   Une partie neuve commence à 21 h de jeu, et toutes les boutiques baissent leur rideau de fer entre 20 h et 22 h (1 h de jeu = 1 minute) :
#   en une minute tout est fermé et rien ne rouvre avant une dizaine de minutes, presque aucun nouveau joueur ne voit les boutiques animées.
#   Ici : autour des deux départs (LR1A.R mètres : la voiture des plateformes en (0, 0), l'appartement du site) et le long de l'avenue des 3 premières
#   commandes (LR1A.A mètres de part et d'autre de x = 0, de z = 0 à 290), les cafés, les « TACOS 24/7 » et les pizzerias gardent leur rideau levé toute la nuit.
#   Relevé du 23.12 : aucune devanture en relief à moins de 147 m du départ des plateformes, les premières sont sur l'avenue à partir de z = 180. Rien d'autre ne change
#   (mêmes boutiques, mêmes personnages, mêmes heures partout ailleurs, aucun dessin de plus : les rideaux sont une seule série).
#   Témoin : ?lr1a=0 rend les heures d'avant.
# usage : python3 tools/patch_v310_321_boutiques.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

rep('SHUT.L.push({ x: px + nx * 0.0, z: pz, ry, L: len, y0: base + 0.27, cafe: SHOPS[k][0] === "CAFÉ", f: -1, ft: 0 });',
    'SHUT.L.push({ x: px + nx * 0.0, z: pz, ry, L: len, y0: base + 0.27, cafe: SHOPS[k][0] === "CAFÉ", f: -1, ft: 0, k /* V310.321 (LR1a) */ });')
rep('const SHUT = { L: [], im: null, t: 0, aF: null };',
    'const SHUT = { L: [], im: null, t: 0, aF: null };\n/* V310.321 (LR1a) : autour du départ, cafés, « TACOS 24/7 » et pizzerias restent ouverts toute la nuit (une partie neuve commence à 21 h : sans ça, le joueur ne voit que des rideaux baissés pendant ses 10 premières minutes) · ?lr1a=0 pour les heures d\'avant */\nconst LR1A = { on: !/[?&]lr1a=0\\b/.test(location.search), R: 200, A: 70, T: ["CAFÉ", "TACOS 24/7", "PIZZERIA"], near(x, z) { if (Math.hypot(x, z) < this.R || Math.hypot(x, z - Math.max(0, Math.min(290, z))) < this.A) return true; try { const hm = LM.home; return hm.x != null && Math.hypot(x - hm.x, z - hm.z) < this.R; } catch (e) { return false; } } }; /* R : autour des 2 départs (voiture des plateformes en (0, 0), appartement du site) · A : de part et d\'autre de l\'avenue des 3 premières commandes */')
rep('q.to = q.cafe ? 6.6 + h * 0.3 : 7 + h * 2; aV[i] = h < 0.3 ? 0 : 0.5; q.f = -1; });',
    'q.to = q.cafe ? 6.6 + h * 0.3 : 7 + h * 2; if (LR1A.on && q.k != null && LR1A.T.indexOf(SHOPS[q.k][0]) >= 0 && LR1A.near(q.x, q.z)) { q.tc = 99; q.to = -1; q.nuit = 1; } /* V310.321 (LR1a) */ aV[i] = h < 0.3 ? 0 : 0.5; q.f = -1; });')
open(p, "w", encoding="utf-8").write(s); print("ok")
