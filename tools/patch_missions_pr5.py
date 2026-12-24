#!/usr/bin/env python3
# PR5 · Les passants répondent au klaxon (oui de Thomas du 23.12.2026) : Ils se retournent, saluent de la main ou sursautent, puis repartent.
#   Klaxon spécial de la Boutique néon (bouton ou touche H) : inchangé, les passants y répondent. Sans lui, la touche H donne un klaxon simple sur ordinateur.
#   Se sert des gestes de la V310.322 (GST) : 0 modèle, 0 dessin en plus. ?pr5=0 = coupé.
# usage : python3 tools/patch_missions_pr5.py index.html assets/i18n
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "missions"))
from commun import poser

poser("PR5", "const HKP =", [
    ("if (u.gstH > 0) gstHead(g); ", "if (u.gstH > 0) gstHead(g); if (u.hkW > 0) hkPose(g); /* PR5 */ "),
    ("function hornNext() { ", "function hornNext() { hkPeds(); /* PR5 */ "),
    ("<kbd>J</kbd><span>Joker</span>", "<kbd>J</kbd><span>Joker</span>${HKP.off ? \"\" : `<kbd>H</kbd><span>${shT(\"Klaxonner\", \"Honk\")}</span>`}"),
], js="pr5.js", tics="try { hkTick(dt); } catch (e) {}", cles={
    "Klaxonner": ("Honk", "Hupen", "Tocar el claxon", "Buzinar", "Посигналить"),
})
