# V310.203 · PORTIQUE « BIENVENUE À CONSTANCY » EN ANGLAIS SUR LES PLATEFORMES (règle « 0 texte français », plan d'ouverture de la nouvelle vidéo avant de jouer)
# Les textes peints sur le portique (canvas) ne passent pas par les dictionnaires : choix direct selon LANG · constancy.fr (fr) ne change pas
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ancre (%d) : %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('function buildGantry(zc) {\n', 'function buildGantry(zc) { const gT = (fr, en) => (typeof LANG !== "undefined" && LANG === "en" ? en : fr); /* V310.203 : portique en anglais sur les plateformes */\n')
rep('g.fillText("LES TERRES · 1,5 KM", w / 2, 78);', 'g.fillText(gT("LES TERRES · 1,5 KM", "THE LANDS · 1.5 KM"), w / 2, 78);')
rep('g.fillText("Un pas après l\'autre.", w / 2, 252);', 'g.fillText(gT("Un pas après l\'autre.", "One step at a time."), w / 2, 252);')
rep('g.fillText("BIENVENUE À", w / 2, 82);', 'g.fillText(gT("BIENVENUE À", "WELCOME TO"), w / 2, 82);')
rep('g.fillText("La ville de ceux qui reviennent.", w / 2, 256);', 'g.fillText(gT("La ville de ceux qui reviennent.", "The city of those who come back."), w / 2, 256);')
open(P, 'w', encoding='utf-8').write(s); print('V310.203c appliqué')
