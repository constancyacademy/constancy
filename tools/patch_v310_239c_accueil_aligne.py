# V310.239c (Thomas, 9/12 10h15, écran de départ de constancy.fr : « Enlève cette phrase… trop d'éléments, ça fait cheap · tu laisses Constancy, le jeu, tu le remontes · interligne moins grand · tout aligné à la verticale et à l'horizontale »)
# · plus de phrase sous « Le jeu » (toutes sources) · « Constancy » et « LE JEU » rapprochés et remontés · textes espacés recentrés (l'espacement des lettres laissait un vide à droite, le texte penchait à gauche)
import sys
f = sys.argv[1]; s = open(f, encoding="utf-8").read()
if "V310.239c" in s: print("déjà appliqué"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep("""<p class="bootsub">${LANG === "en" ? "The game" : "Le jeu"}</p>${PORTAL ? "" : '<p class="bootph">' + srcLine() + '</p>'}<button class="bootgo" id="bootGo\"""",
    """<p class="bootsub">${LANG === "en" ? "The game" : "Le jeu"}</p><button class="bootgo" id="bootGo\"""")
css = ("/* V310.239c : écran de départ épuré et aligné */"
       ".panel.boot .bootlogo,.panel.boot .bootline,.panel.boot .bootsub{position:relative;top:-6vh}.panel.boot .bootlogo{white-space:nowrap}"
       ".panel.boot .bootline{margin-top:6px!important}"
       ".panel.boot .bootsub{margin-top:8px!important;top:calc(-6vh - 22px);padding-left:.42em;text-align:center}"
       ".bootgo b.bgT{padding-left:.38em}.bootgo small{padding-left:.3em}.bootgo{text-align:center}")
i = s.find("</style>"); assert i > 0
s = s[:i] + css + s[i:]
open(f, "w", encoding="utf-8").write(s); print("V310.239c appliqué", f)
