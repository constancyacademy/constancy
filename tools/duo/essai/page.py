# Page d'essai en ligne du jeu à deux, à part du jeu des joueurs
# usage : python3 tools/duo/essai/page.py index.html essai-duo.html wss://<relais>
# · statistiques coupées, aucune demande d'e-mail ni achat (porte « sg », sans publicité), pas de cache hors ligne, page cachée des moteurs de recherche
import re, sys
src, dst, relais = sys.argv[1:4]; s = open(src, encoding="utf-8").read(); assert re.fullmatch(r"wss?://[a-z0-9.:-]+", relais), relais
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:90]); s = s.replace(a, b)
m = re.search(r"<head[^>]*>", s); i = m.end()
s = s[:i] + '<meta name="robots" content="noindex,nofollow"><script>window.CONSTANCY_PORTAIL="sg";try{localStorage.setItem("skipgc","t")}catch(e){}</script>' + s[i:]
rep('local: "", relais: ""', f'local: "{relais}", relais: "{relais}"')
rep(' + (DUO.local ? "&relais=" + encodeURIComponent(DUO.local) : "")', '')  # le lien reste court : la page connaît déjà son relais
open(dst, "w", encoding="utf-8").write(s); print("page d'essai :", dst, len(s))
