#!/usr/bin/env python3
# • Graphiste · LR1 sur téléphone : les boutiques en relief (lot LR1) s'allument aussi sur téléphone (PHONE).
# Demande de Thomas du 23.12.2026 17h36, après son essai sur iPhone : « que ça ne soit pas de simples images PNG collées ».
# usage : python3 tools/patch_graphiste_lr1_tel.py index.html
# Témoin : ?lr1tel=0 remet l'ancien comportement (photo plate sur téléphone, rien de chargé). ?lr1=0 coupe LR1 partout, comme avant.
# Rien d'autre ne change : même shader, mêmes 5 textures de assets/lr1 (313 Ko, chargées après l'entrée en jeu), WebGL2 toujours exigé (lr1Tick), 0 dessin et 0 triangle en plus.
# Rejouable (« déjà posé »). Ancre cherchée dans le index.html de main-322.2 (4b1b7943). Ne touche ni à GAME_V ni à tools/build_all.sh.
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
OLD = '(function () { try { if (!/[?&]lr1=0(&|$)/.test(location.search) && !(typeof PHONE !== "undefined" && PHONE)) LR1.on = 1; } catch (e) {} })();'
NEW = '(function () { try { if (!/[?&]lr1=0(&|$)/.test(location.search) && !(typeof PHONE !== "undefined" && PHONE && /[?&]lr1tel=0(&|$)/.test(location.search))) LR1.on = 1; } catch (e) {} })(); /* LR1TEL : boutiques en relief aussi sur téléphone, ?lr1tel=0 remet la photo plate sur téléphone */'
if NEW in s:
    print("LR1 sur téléphone : déjà posé"); sys.exit(0)
assert s.count(OLD) == 1, "LR1 sur téléphone : ancre introuvable ou multiple (%d)" % s.count(OLD)
s = s.replace(OLD, NEW)
assert s.count(NEW) == 1
open(p, "w", encoding="utf-8").write(s)
print("LR1 sur téléphone : posé · témoin ?lr1tel=0")
