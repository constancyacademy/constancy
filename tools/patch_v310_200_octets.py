# V310.200 · LOT 4 « JEU LANCÉ PLUS VITE » (Directeur 6/12) · moins d’octets et moins de travail avant le début du jeu sur les plateformes
# 1) SONS : sur les plateformes sans e-mail, les sons de moteur (course, moto, scooter, V8) et l’ambiance de la ville arrivent après l’entrée en jeu,
#    comme les vagues et les mouettes (−0,4 Mo avant le début du jeu, ils démarrent dès qu’ils sont là) · le son d’intro de l’écran « Touchez pour
#    entrer » n’est plus téléchargé sur les plateformes (il n’y joue jamais : −0,17 Mo)
# 2) PORTRAIT DE THOMAS SUR LES GRANDS ÉCRANS : sa photo est prise par un 2e moteur 3D (0,6 s sur téléphone ×4 avant l’entrée) · sur les
#    plateformes, elle est prise 8 s après l’entrée en jeu (les écrans montrent leur texte seul jusque-là)
# 3) index.html des plateformes minifié par tools/mkportail.py (tools/minifie.js : −0,2 Mo compressé)
# ESSAYÉ ET ÉCARTÉ : grilles de relief des terres après l’entrée en jeu (2,8 s sur téléphone ×4) · avant l’entrée, la plage du sud, la vie des
# campagnes et la mer lisent le relief des terres : sans grille, les tirages des terres changent (terres-ecart), le monde ne serait plus le même
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ancre (%d) : %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('CG_SND_LATER = /^(theme|siren|waves|gull|gymamb|door|weight|cheer|splash)$/', 'CG_SND_LATER = /^(theme|siren|waves|gull|gymamb|door|weight|cheer|splash|race|moto|scoot|v8|city)$/')
rep('const INTRO_P = (typeof fetch === "function" ? fetch("assets/snd_intro.mp3")', 'const INTRO_P = (typeof fetch === "function" && !PORTAL ? fetch("assets/snd_intro.mp3")')
rep('function thomasPortrait() { if (BIGS.thImg !== undefined) return BIGS.thImg; if (!HQ.ready) return null;',
    'function thomasPortrait() { if (BIGS.thImg !== undefined) return BIGS.thImg; if (!HQ.ready) return null; if (PORTAL && !LIGHT) { const n = performance.now(); if (typeof G === "undefined" || G.mode !== "play" || document.getElementById("plLoad")) { BIGS.thT = 0; return null; } if (!BIGS.thT) BIGS.thT = n; if (n - BIGS.thT < 8000) return null; } /* V310.200 */')
s = s.replace('const GAME_V = "310.199";', 'const GAME_V = "310.200";')
open(P, 'w', encoding='utf-8').write(s); print('V310.200 appliqué')
