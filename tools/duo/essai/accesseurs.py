# Page d'essai instrumentée pour tests/duo*.js, à partir de la page faite par page.py puis de l'instrumenteur du banc
# usage : python3 tools/duo/essai/accesseurs.py duo.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read(); a = "window.__W = () => ({ SHUT, WALKERS,"; assert s.count(a) == 1; i = s.index(a)
s = s[:i] + "window.__DUO = () => DUO; window.__EXT = () => ({ openMenu, hourNow, wxTarget });\n" + s[i:]; open(p, "w", encoding="utf-8").write(s)
