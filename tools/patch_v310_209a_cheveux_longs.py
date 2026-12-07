#!/usr/bin/env python3
"""V310.209a · CHEVEUX LONGS SANS CRÂNE CHAUVE (bug 8 du gameplay de Thomas, 7/12 16h49, 1:10 à 1:22)
La coiffure « long » n'a pas de mèches sur le dessus de la tête : une coupe courte (buzzed) de la même couleur est posée dessous.
CAUSE TROUVÉE : freeStatic libérait la copie en mémoire des modèles de plus de 2 500 sommets, dont la coupe « Longs » (3 080), partagée par tous les persos : positions vides, sphère NaN, coupe invisible. Les coiffures sont désormais gardées.
Usage : python3 tools/patch_v310_209a_cheveux_longs.py index.html
"""
import sys, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html"); s = p.read_text(encoding="utf-8")
old = 'addHair(style); if (o.beard) addHair("beard");'
new = 'addHair(style); if (style === "long") addHair("buzzed"); /* V310.209a (bug 8 de Thomas : les coiffures longues laissaient le haut du crâne chauve) : une coupe courte de la même couleur sous les cheveux longs */ if (o.beard) addHair("beard");'
assert s.count(old) == 1; s = s.replace(old, new); old3 = '  try { (SHOWROOM || []).forEach(o => o && o.traverse && o.traverse(c => { if (c.geometry) keep.add(c.geometry); })); } catch (e) {}'
new3 = '  try { (SHOWROOM || []).forEach(o => o && o.traverse && o.traverse(c => { if (c.geometry) keep.add(c.geometry); })); } catch (e) {} try { Object.values((typeof HQ !== "undefined" && HQ.hair) || {}).forEach(h => h && h.traverse(c => { if (c.geometry) keep.add(c.geometry); })); } catch (e) {} /* V310.209a : les coiffures sont partagées par tous les persos (miroir, vignettes) · la coupe « Longs » (3 080 sommets) perdait sa copie en mémoire et disparaissait */'
assert s.count(old3) == 1; s = s.replace(old3, new3); p.write_text(s, encoding="utf-8"); print("OK V310.209a")
