# V310.140 · FLUIDITÉ (Thomas 15h53/16h03 : « plus souvent du 20 i/s que du 60 », CrazyGames, Mac)
# Mesuré (zip cg, ville au départ, de nuit) : ~2 480 appels de dessin par image dont ~1 500 objets de premier niveau, 5,1 millions de triangles ;
# 479 objets entre 600 et 1 200 m (dans le brouillard de nuit, qui va 50 % plus loin que le jour). Sur une vraie carte graphique c'est le processeur
# (nombre d'appels) qui limite : baisser la définition (ce que faisait la résolution adaptative) n'y change rien.
# Correctif : la résolution adaptative peut maintenant rapprocher le brouillard (et donc tout ce qui est dessiné, déjà coupé au brouillard) par paliers
# de 15 %, jusqu'à 55 %, AVANT de toucher à la netteté ; elle le rend quand la fluidité revient (dernier cran remonté, annulé si ça retombe).
import os, re
R = os.getcwd(); p = os.path.join(R, "index.html"); s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    if s.count(a) != 1: raise SystemExit("REFUS : texte de départ trouvé %d fois : %s" % (s.count(a), a[:90]))
    s = s.replace(a, b); n += 1
rep('scene.fog.far = (Math.min(800 * fk, 1400) + vk * 3700) * nf; if (G.map3d) {',
    'scene.fog.far = (Math.min(800 * fk, 1400) + vk * 3700) * nf; { const vq = G.viewK || 1; scene.fog.near *= vq; scene.fog.far *= vq; } /* V310.140 : portée de vue adaptative */ if (G.map3d) {')
rep('if (PF.up && now - PF.up.t < 15000) { const u = PF.up; PF.up = null; if (u.grade) {',
    'if (PF.up && now - PF.up.t < 15000) { const u = PF.up; PF.up = null; if (u.vk) { G.viewK = u.vk; PF.vkCap = u.vk; } else if (u.grade) {')
rep('/* V310.107 : le cran qu\'on vient de monter fait retomber la fluidité → on l\'annule et il devient le plafond (fin du yo-yo 60/30 i/s) */\n        else if (',
    '/* V310.107 : le cran qu\'on vient de monter fait retomber la fluidité → on l\'annule et il devient le plafond (fin du yo-yo 60/30 i/s) */\n        else if ((G.viewK || 1) > 0.56) { G.viewK = Math.max(0.55, (G.viewK || 1) - 0.15); try { stat("vue-reduite-" + Math.round(G.viewK * 100)); } catch (e) {} } /* V310.140 : d\'abord moins loin (le nombre d\'objets dessinés, pas la netteté, fait tomber à 20 i/s) */\n        else if (')
rep('else if (PF.pr < Math.min(hi, PF.cap || 9) - 0.01) { PF.up = { t: now, pr: PF.pr }; PF.pr = Math.min(hi, PF.cap || 9, PF.pr + 0.25); renderer.setPixelRatio(PF.pr); fxSize(); } }',
    'else if (PF.pr < Math.min(hi, PF.cap || 9) - 0.01) { PF.up = { t: now, pr: PF.pr }; PF.pr = Math.min(hi, PF.cap || 9, PF.pr + 0.25); renderer.setPixelRatio(PF.pr); fxSize(); } else if ((G.viewK || 1) < Math.min(1, PF.vkCap || 1) - 0.01) { PF.up = { t: now, vk: G.viewK }; G.viewK = Math.min(1, PF.vkCap || 1, G.viewK + 0.15); } }')
open(p, "w", encoding="utf-8").write(s)
w = os.path.join(R, "sw.js"); ws = open(w, encoding="utf-8").read(); ws2 = re.sub(r"const V = 'constancy-\d+';", "const V = 'constancy-202611281720';", ws, count=1); assert ws2 != ws; open(w, "w", encoding="utf-8").write(ws2)
print("OK", n, "remplacements")
