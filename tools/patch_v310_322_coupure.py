# V310.322 · Version de secours : un ou plusieurs lots du nouveau rendu coupés PAR DÉFAUT, chacun avec son témoin pour le rallumer
#   Règle du • Planificateur pour la publication du 23.12.2026 : « Chaque lot posé garde son témoin. S'il coûte des i/s à la mesure, on le coupe par défaut
#   plutôt que de retarder la candidate. » Demande du • Testeur du 23.12 à 14h59 : version prête au cas où l'iMac ne peut pas être mesuré à temps.
#   Rien n'est retiré du jeu : le code et les fichiers du lot restent, seul son réglage par défaut change.
#   Lots : lg1 (étalonnage dans les matériaux) · lg3 (route détaillée) · lg5 (profondeur de l'air) · gfx (les trois) · lg6 (stores et enseignes de l'avenue) · lr1 (vitrines en relief)
#   Témoins pour rallumer : ?gfx=1 (les trois) ou ?lg1=1 ?lg3=1 ?lg5=1 · ?lg6=1 · ?lr1=1. Les témoins pour couper (?gfx=0, ?lg1=0, ...) restent valables.
#   LG1 coupé : la couleur revient à la dernière passe du rendu, comme dans la V310.321 (raccord de tools/patch_v310_322_rendu.py, classe « gfxg » absente).
# usage : python3 tools/patch_v310_322_coupure.py index.html lot [lot ...]   · à jouer en dernier, après les scripts du • Graphiste et le raccord
import sys
p = sys.argv[1]; lots = set(sys.argv[2:]); s = open(p, encoding="utf-8").read()
assert lots and lots <= {"lg1", "lg3", "lg5", "gfx", "lg6", "lr1"}, lots
if "gfx" in lots: lots |= {"lg1", "lg3", "lg5"}
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
# le témoin ?gfx=1 rallume les trois lots du rendu d'un coup
rep('if (has("gfx", 0) || has(k, 0)) GFX.on[k] = 0; else if (has(k, 1)) GFX.on[k] = 1; }',
    'if (has("gfx", 0) || has(k, 0)) GFX.on[k] = 0; else if (has("gfx", 1) || has(k, 1)) GFX.on[k] = 1; } /* V310.322 : ?gfx=1 rallume les trois */')
g = {k: (0 if k in lots else 1) for k in ("lg1", "lg3", "lg5")}
if 0 in g.values():
    rep('GFX = { on: { lg1: 1, lg3: 1, lg5: 1 },',
        'GFX = { on: { lg1: %d, lg3: %d, lg5: %d }, /* V310.322 (version de secours) : 0 = coupé par défaut, témoin ?%s=1 ou ?gfx=1 pour rallumer */' % (g["lg1"], g["lg3"], g["lg5"], "=1 ?".join(k for k in ("lg1", "lg3", "lg5") if not g[k])))
for k, K in (("lg6", "LG6"), ("lr1", "LR1")):
    if k in lots:
        rep('if (!/[?&]%s=0(&|$)/.test(location.search) && !(typeof PHONE !== "undefined" && PHONE)) %s.on = 1;' % (k, K),
            'if (/[?&]%s=1(&|$)/.test(location.search) && !(typeof PHONE !== "undefined" && PHONE)) %s.on = 1; /* V310.322 (version de secours) : coupé par défaut, témoin ?%s=1 pour rallumer */' % (k, K, k))
open(p, "w", encoding="utf-8").write(s)
print("coupés par défaut : " + " ".join(sorted(lots - {"gfx"})))
