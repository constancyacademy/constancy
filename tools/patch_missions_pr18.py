#!/usr/bin/env python3
# PR18 · Écran allégé au début (oui de Thomas du 23.12.2026 à 10h04) : Au Jour 1, tant que 2 livraisons ne sont pas faites, il reste
#   la flèche, la somme, la mini-carte, le menu et la conduite. Le reste revient un élément à la fois après la 2e paie. ?pr18=0 = tout affiché, comme avant.
# usage : python3 tools/patch_missions_pr18.py index.html
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "missions"))
from commun import poser

poser("PR18", "const M18 =", [], js="pr18.js", tics="try { m18Tick(dt); } catch (e) {}")
