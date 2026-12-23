#!/usr/bin/env python3
# • Graphiste · Modèles 3D · PD1 bâtiments et attractions du parc des dinosaures [Constancy Park]
# 5 modèles : hôtel du parc et 3 voitures de visiteurs, guichet, manège qui tourne, montagnes russes. À poser après le parc agrandi (PK2) : sans lui, seuls le guichet et le manège sont posés.
# Actif par défaut sur ordinateur, ?pd1=0 pour couper le lot, ?m3d=0 pour couper tous les lots de modèles. Sur téléphone, rien n'est chargé ni créé.
#
#   python3 tools/patch_graphiste_m3d_pd1.py index.html
#
# Fichiers à fournir avec la version : assets/3d/pd1_{hotel,visiteurs,guichet,manege,russes}.glb (5 fichiers, 1 330 Ko, chargés un par un après l'entrée en jeu, seulement près du joueur).
# Rejoué, le script ne change rien (« déjà posé »).
import os, sys
sys.dont_write_bytecode = True   # aucun dossier __pycache__ laissé dans tools/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graphiste_m3d_pose import pose

if len(sys.argv) < 2:
    sys.exit("usage : patch_graphiste_m3d_pd1.py index.html")
NOMS = ["hotel", "visiteurs", "guichet", "manege", "russes"]
pose(sys.argv[1], "PD1", "graphiste_m3d_pd1.js", ["assets/3d/pd1_%s.glb" % n for n in NOMS])
