#!/usr/bin/env python3
# • Graphiste · Modèles 3D · LP1 mobilier de rue [Trottoirs de la ville]
# 9 modèles posés sur les trottoirs : poubelle, parcmètre, boîte aux lettres, cabine téléphonique, distributeurs de journaux, jardinière, range-vélos, barrières de chantier, benne.
# Actif par défaut sur ordinateur, ?lp1=0 pour couper le lot, ?m3d=0 pour couper tous les lots de modèles. Sur téléphone, rien n'est chargé ni créé.
#
#   python3 tools/patch_graphiste_m3d_lp1.py index.html
#
# Fichiers à fournir avec la version : assets/3d/lp1_*.glb (9 fichiers, 673 Ko, chargés un par un après l'entrée en jeu, seulement près du joueur).
# Rejoué, le script ne change rien (« déjà posé »).
import os, sys
sys.dont_write_bytecode = True   # aucun dossier __pycache__ laissé dans tools/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graphiste_m3d_pose import pose

if len(sys.argv) < 2:
    sys.exit("usage : patch_graphiste_m3d_lp1.py index.html")
NOMS = ["poubelle", "parcmetre", "boite", "cabine", "journaux", "jardiniere", "velos", "barrieres", "benne"]
pose(sys.argv[1], "LP1", "graphiste_m3d_lp1.js", ["assets/3d/lp1_%s.glb" % n for n in NOMS])
