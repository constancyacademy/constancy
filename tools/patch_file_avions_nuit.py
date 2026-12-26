#!/usr/bin/env python3
# FILE · L4a · Les avions peints (rouge, bleu, jaune) gardent leur couleur la nuit
# Usage : python3 tools/patch_file_avions_nuit.py index.html
# Défaut relevé par le Testeur le 17.12 : Les 3 avions du Mont paraissent rose pâle la nuit au lieu de rouge, bleu, jaune.
# Avant (322.2) : Le rouge et le bleu se lisent, le jaune vire au rouge orangé sous la lumière violette de la nuit.
# Après : La carrosserie peinte émet un peu de sa propre couleur (30 %), le jaune reste ambre, le rouge et le bleu sont plus vifs.
# Témoin : ?l4a=0 remet l'ancien rendu. 0 dessin de plus (même matériau, déjà cloné par avion), 0 texte.
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "FILE · L4a" in s:
    print("L4a : déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

rep('best.material = best.material.clone(); best.material.color.setHex(col); return true; }',
    r'best.material = best.material.clone(); best.material.color.setHex(col); if (best.material.emissive && !/[?&]l4a=0\b/.test(location.search)) { best.material.emissive.setHex(col); best.material.emissiveIntensity = 0.3; } /* FILE · L4a (Testeur, 17.12 : les avions du Mont rose pâle la nuit) : la peinture émet 30 % de sa couleur, elle se lit sous la lumière violette · ?l4a=0 remet l' + "'" + r'ancien rendu */ return true; }')

open(p, "w", encoding="utf-8").write(s)
print("L4a : posé (1 remplacement) · témoin ?l4a=0")
