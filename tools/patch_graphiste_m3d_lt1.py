#!/usr/bin/env python3
# • Graphiste · Modèles 3D · LT1 toits des immeubles [Rues commerçantes et Dépôt]
# 6 modèles posés sur les toits plats : réservoir d'eau, cheminée en briques, tour de refroidissement, antennes et paraboles, pergola de toit-terrasse, bloc de climatisation.
# Actif par défaut sur ordinateur, ?lt1=0 pour couper le lot, ?m3d=0 pour couper tous les lots de modèles. Sur téléphone, rien n'est chargé ni créé.
#
#   python3 tools/patch_graphiste_m3d_lt1.py index.html
#
# Fichiers à fournir avec la version : assets/3d/lt1_*.glb (6 fichiers, chargés un par un après l'entrée en jeu, seulement près du joueur).
# Rejoué, le script ne change rien (« déjà posé »). Il se pose seul ou après patch_graphiste_m3d_lp1.py, dans n'importe quel ordre.
import os, sys
sys.dont_write_bytecode = True   # aucun dossier __pycache__ laissé dans tools/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graphiste_m3d_pose import pose

if len(sys.argv) < 2:
    sys.exit("usage : patch_graphiste_m3d_lt1.py index.html")
NOMS = ["reservoir", "antennes", "refroid", "pergola", "cheminee", "clim"]
pose(sys.argv[1], "LT1", "graphiste_m3d_lt1.js", ["assets/3d/lt1_%s.glb" % n for n in NOMS])
