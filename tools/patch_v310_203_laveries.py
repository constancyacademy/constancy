# V310.203 · LISTE DU SALON (a14, Thomas : « Moins de laveries, 3 maximum ») · les boutiques tirées « laverie » au-delà de la 3e deviennent une
# boulangerie, un fleuriste ou une pizzeria (choisi d'après le même tirage : aucun tirage en plus, même ville par ailleurs ; jamais un café, pour ne
# rien changer aux terrasses) · stat laveries-N au chargement
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
a = 'function shopPick(u) { let t = u * SHOP_WT; for (let k = 0; k < SHOP_W.length; k++) { t -= SHOP_W[k]; if (t < 0) return k; } return 0; }'
assert s.count(a) == 1, 'ancre shopPick'
s = s.replace(a, 'function shopPick(u) { let t = u * SHOP_WT; for (let k = 0; k < SHOP_W.length; k++) { t -= SHOP_W[k]; if (t < 0) { if (k === 5 && (shopPick.lav = (shopPick.lav || 0) + 1) > 3) return [2, 6, 7][Math.floor(u * 997) % 3]; return k; } } return 0; } /* V310.203 : 3 laveries au plus */')
s = s.replace('const GAME_V = "310.202";', 'const GAME_V = "310.203";')
open(P, 'w', encoding='utf-8').write(s); print('V310.203 appliqué')
