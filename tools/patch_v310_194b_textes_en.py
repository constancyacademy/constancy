# V310.194 (suite) · 2e passage du test « 0 texte français » (porte CrazyGames) : 105 → 5 textes · les 5 derniers :
# l'écran de démarrage était écrit avant l'arrivée du dictionnaire (« La ville se construit », « Son conseillé ») → écrit directement en anglais sur les portails,
# « colle-le » (mission Mamie), « VILLA LA PALME », « CONSISTENCY CAFÉ » (traduction qui gardait l'accent) → dictionnaire
import sys, json
P = 'index.html'; s = open(P, encoding='utf-8').read()
a = '<b class="bgT">La ville se construit</b><span class="bgW"><em></em></span><small>Son conseillé</small>'
if s.count(a) != 1: sys.exit('ancre boot')
s = s.replace(a, '<b class="bgT">${LANG === "en" ? "Building the city" : "La ville se construit"}</b><span class="bgW"><em></em></span><small>${LANG === "en" ? "Sound recommended" : "Son conseillé"}</small>')
a = '<p class="bootsub">Le jeu</p>'
if s.count(a) != 1: sys.exit('ancre boot 2')
s = s.replace(a, '<p class="bootsub">${LANG === "en" ? "The game" : "Le jeu"}</p>')
open(P, 'w', encoding='utf-8').write(s)
p = 'assets/i18n/en.json'; d = json.load(open(p, encoding='utf-8'))
d.update({"colle-le": "catch him", "VILLA LA PALME": "PALM VILLA", "Villa La Palme": "Palm Villa", "CAFÉ DE LA CONSTANCE": "CONSISTENCY CAFE", "La ville se construit…": "Building the city…", "Café": "Cafe", "Léa": "Lea"})
for k, v in list(d.items()):
    if isinstance(v, str): d[k] = v.replace("Crêpe", "Crepe").replace("crêpe", "crepe").replace("coupé", "coupe").replace("Coupé", "Coupe")
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('V310.194b appliqué')
