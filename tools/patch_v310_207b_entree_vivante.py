#!/usr/bin/env python3
"""V310.207b · CONSTANCY.FR · ENTRÉE VIVANTE DÈS LA 1RE SECONDE (tâche 4 de l'Expert jeu, 7/12 19h07)
L'écran « Constancy · Le jeu · La ville se construit » était NOIR 6 à 15 s pendant la construction de la ville.
Sur constancy.fr (pas sur les plateformes), il garde l'image de l'accueil (la tour de nuit, assets/load/l1.webp,
déjà chargée par l'écran immédiat), le titre, la phrase « Le jeu où ta régularité fait le score. » et sa barre fine.
Rien de plus lourd avant la 1re image (même fichier de 45 Ko, déjà en cache). Le mode histoire reste derrière, inchangé.
Usage : python3 tools/patch_v310_207b_entree_vivante.py index.html
"""
import sys, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html")
s = p.read_text(encoding="utf-8")
def rep(old, new, n=1):
    global s
    c = s.count(old); assert c == n, (c, old[:80]); s = s.replace(old, new)

rep('<p class="bootsub">${LANG === "en" ? "The game" : "Le jeu"}</p>',
    '<p class="bootsub">${LANG === "en" ? "The game" : "Le jeu"}</p>${PORTAL ? "" : \'<p class="bootph">Le jeu où ta régularité fait le score.</p>\'}')
rep('<div class="bgLine"></div></div>`);',
    '<div class="bgLine"></div></div>`, PORTAL ? "" : "siteboot"); /* V310.207b : sur constancy.fr, la tour de nuit reste derrière pendant la construction */')
CSS = '#screen.siteboot{background:linear-gradient(180deg,rgba(11,4,24,.15) 0%,rgba(11,4,24,.4) 45%,rgba(11,4,24,.9) 100%),url(assets/load/l1.webp) center/cover no-repeat,#0b0418!important}#screen.siteboot .bootlogo{text-shadow:0 4px 24px rgba(0,0,0,.6)}#screen.siteboot .bootlogo span,#screen.siteboot .bootsub{animation:none!important;opacity:1!important;transform:none!important}.bootph{margin:6px auto 0;max-width:min(320px,84vw);font:italic 400 18px/1.3 "EB Garamond",Georgia,serif;color:#f4f1ea;opacity:.9;text-shadow:0 2px 12px rgba(0,0,0,.7)}'
rep('.boot{background:none!important;', CSS + '.boot{background:none!important;')
p.write_text(s, encoding="utf-8")
print("OK V310.207b")
