# V310.322 · Voix du réveil et son d'intro : fichiers libres de droits (choix de Thomas du 23.12.2026 à 15h11, carte de décision du • Réalisateur :
#   « Oui, mettre la nouvelle voix » · « Le • Développeur met la voix libre de droits déjà prête et retire le "Constancy" chuchoté de l'intro. Aucun achat. »)
#   Les 4 fichiers gardent leur nom : assets/voix/reveil.mp3, reveil_appel.mp3, reveil_fin.mp3 (voix Kokoro-82M, licence Apache 2.0, mêmes durées) et
#   assets/snd_intro.mp3 (son du jeu d'avant le 15.11, sans voix, 4,6 s). Ils sont remplacés dans le dépôt, ce script ne touche pas aux fichiers.
#   Ce que fait ce script : sur constancy.fr seulement, l'adresse de ces 4 fichiers porte le numéro de version (?v=GAME_V), pour qu'aucune copie gardée par
#   le navigateur ou par sw.js ne rejoue l'ancienne voix après la mise en ligne (sw.js sert d'abord sa copie des fichiers de assets/). Plateformes : adresses inchangées.
#   Aucune durée n'est lue par le code (les 4 battements du réveil restent calés à 0 · 1,05 · 2,0 · 2,95 s, le son d'intro part au premier toucher).
# usage : python3 tools/patch_v310_322_voix.py index.html   · à jouer après tools/patch_v310_322_defauts.py (qui remonte la ligne de GAME_V)
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
m = re.search(r'const GAME_V = "[^"]*"; /\* V310\.171 : version envoyée au tableau \(demande 4 de l\'expert\) \*/\n', s); assert m and s.count(m.group(0)) == 1
assert s.index("const PORTAL") < m.start(), "PORTAL doit être déclaré avant GAME_V"
s = s[:m.end()] + 'const ASSET_V = PORTAL ? "" : "?v=" + GAME_V; /* V310.322 : sur le site, l\'adresse des fichiers remplacés (voix du réveil, son d\'intro) suit la version, jamais une vieille copie */\n' + s[m.end():]
rep('fetch("assets/snd_intro.mp3")', 'fetch("assets/snd_intro.mp3" + ASSET_V)')
rep('new Audio("assets/voix/" + f + ".mp3")', 'new Audio("assets/voix/" + f + ".mp3" + ASSET_V)', 2)
rep('new Audio("assets/voix/reveil.mp3")', 'new Audio("assets/voix/reveil.mp3" + ASSET_V)')
open(p, "w", encoding="utf-8").write(s)
print("ok")
