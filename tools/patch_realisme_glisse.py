#!/usr/bin/env python3
# V310.324 · GLI (• Développeur · Réalisme, ligne I6) · la glisse sur la neige dosée pour les voitures rapides, jamais retirée.
# Jusqu'à 40 m/s (la vitesse maximum de la citadine), rien ne change : c'est la conduite validée.
# Au-dessus, dès qu'on relâche ou qu'on contre-braque, la voiture se rattrape sur la même distance que la citadine à fond.
# Usage : python3 tools/patch_realisme_glisse.py index.html      (seul ou avec les autres lots, rejouable : « déjà posé »)
# Aucun fichier de plus, aucun dessin de plus. Témoin : ?glisse=0.
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "const GLI = {" in s:
    print("déjà posé")
    sys.exit(0)

ANCRE = "// ---------- papiers qui s'envolent au passage des voitures\n"
RATTRAPE = "c.vh += dd * Math.min(1, dt * (10 - 7.2 * snk));"
PLAFOND = "if (Math.abs(dd) > 0.55) c.vh = c.h - Math.sign(dd) * 0.55;"
for t in (ANCRE, RATTRAPE, PLAFOND):
    assert s.count(t) == 1, "attendu une seule fois : " + t.strip()

BLOC = r"""/* V310.324 · GLI (I6) · glisse dosée au-dessus de 40 m/s, identique en dessous. Témoin : ?glisse=0 */
const GLI = { on: !/[?&]glisse=0/.test(location.search), V0: 40,
  /* combien de fois plus vite la voiture reprend son cap : 1 tant que le volant tient le virage, sp / 40 dès qu'il relâche ou contre-braque */
  k(sp, side, dd) { if (!this.on || sp <= this.V0) return 1; const tient = Math.max(0, Math.min(1, -side * Math.sign(dd))); return 1 + (sp / this.V0 - 1) * (1 - 0.7 * tient); },
  /* angle de dérive le plus grand : 31 degrés jusqu'à 40 m/s, puis de moins en moins, jamais sous 17 degrés */
  max(sp) { return !this.on || sp <= this.V0 ? 0.55 : Math.max(0.3, 0.55 * Math.pow(this.V0 / sp, 0.6)); } };
"""
s = s.replace(RATTRAPE, "c.vh += dd * Math.min(1, dt * (10 - 7.2 * snk) * GLI.k(sp, inp.side, dd));")
s = s.replace(PLAFOND, "{ const gm = GLI.max(sp); if (Math.abs(dd) > gm) c.vh = c.h - Math.sign(dd) * gm; }")
s = s.replace(ANCRE, BLOC + ANCRE)
open(p, "w", encoding="utf-8").write(s)
print("GLI posé : glisse dosée au-dessus de 40 m/s (témoin ?glisse=0)")
