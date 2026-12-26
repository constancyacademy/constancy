#!/usr/bin/env python3
# PR1 · Score de dérapage (lot LP) : points, multiplicateur et record pendant un dérapage seulement. Un choc fait perdre les points en cours.
#   Aucun argent, aucun dessin 3D. Attend la fin de l'écran allégé (PR18) et du convoyage (PR11). ?pr1=0 = coupé.
# usage : python3 tools/patch_missions_pr1.py index.html assets/i18n
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "missions"))
from commun import poser

poser("PR1", "const DFT =", [], js="pr1.js", tics="try { dftTick(dt); } catch (e) {}", cles={
    "Dérapage": ("Drift", "Drift", "Derrape", "Drift", "Дрифт"),
    "Record de dérapage": ("Drift record", "Drift-Rekord", "Récord de derrape", "Recorde de drift", "Рекорд дрифта"),
})
