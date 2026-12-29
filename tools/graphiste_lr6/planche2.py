# • Graphiste · LR7 · Range les rendus de luxe.py dans une planche de 1024 × 1664 (coins et tailles repris tels quels dans tools/patch_graphiste_lr7.py)
# usage : python planche2.py <dossier des rendus> <dossier de sortie> [dossier des vues de contrôle]
import os; _s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'planche.py'), encoding='utf-8').read(); exec(_s[:_s.index("C = Image.new(")]); exec(_s[_s.index("def ecrire("):_s.index("ecrire(C, 'cafe'")])
A = Image.new('RGBA', (1024, 1664), (0, 0, 0, 0))
P = [('varente_fond', 0, 0, 341, 341, 1), ('livoro_fond', 341, 0, 341, 341, 1), ('alterra_fond', 682, 0, 341, 341, 1), ('velox_fond', 0, 341, 341, 341, 1),
  ('varente_mur', 341, 341, 341, 237, 1), ('livoro_mur', 682, 341, 341, 237, 1), ('alterra_mur', 341, 578, 341, 237, 1), ('velox_mur', 682, 578, 341, 237, 1),
  ('varente_sol', 0, 682, 113, 133, 1), ('velox_sol', 113, 682, 113, 133, 1), ('varente_plafond', 226, 682, 113, 133, 1),
  ('varente_avant', 0, 1136, 232, 299), ('livoro_avant', 232, 1136, 225, 333), ('velox_avant', 457, 1136, 142, 397), ('alterra_panneau', 599, 1136, 100, 329), ('velox_palmier', 699, 1136, 144, 297), ('varente_vase', 843, 1136, 84, 180), ('varente_lustre', 843, 1316, 130, 159),
  ('alterra_avant', 0, 1436, 234, 205), ('livoro_comptoir', 599, 1476, 232, 163), ('alterra_comptoir', 234, 1476, 222, 156), ('velox_comptoir', 831, 1476, 190, 88)]
for n, x, y, w, h, *p in P: pose(A, n, x, y, w, h, bool(p))
for f in range(8): pose(A, f'varente_g{f}', f * 128, 816, 128, 160); pose(A, f'alterra_g{f}', f * 128, 976, 128, 160)
ecrire(A, 'luxe', (640, 1040))
