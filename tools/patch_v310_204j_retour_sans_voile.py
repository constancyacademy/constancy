#!/usr/bin/env python3
"""V310.204j (mesure sur le vrai outil CrazyGames de l'iMac, sonde tools/perf_probe.py) : le joueur qui REVIENT
attendait 15 s de trop. « Continuer » (cliqué tout seul sous l'écran de chargement) ouvrait le voile
« La ville se construit » et attendait les quartiers proches, mais depuis V310.195 les quartiers ne se
construisent jamais sous l'écran de chargement des plateformes : le voile tombait au bout de 15 s (plafond),
l'écran de chargement partait par la sortie de secours (portail-libere) et gameplayStart arrivait 15 s après
« Continuer » (Load time de l'outil = sdkInit → gameplayStart). Sous l'écran de chargement d'une plateforme,
« Continuer » démarre maintenant tout de suite, comme un nouveau joueur ; les quartiers se construisent après
l'écran (runDeferred déjà lancé au départ), comme pour tout le monde."""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
a = 'next = () => { if (!(DEFER.on && !DEFER.done)) { next0(); return; }'
b = 'next = () => { if (!(DEFER.on && !DEFER.done) || (PORTAL && document.getElementById("plLoad"))) { next0(); return; } /* V310.204j : sous l\'écran de chargement d\'une plateforme, pas de voile (les quartiers attendent la fin de l\'écran) */'
if b not in s:
    assert s.count(a) == 1, "ancre cont"
    s = s.replace(a, b)
s = s.replace('const GAME_V = "310.204"', 'const GAME_V = "310.204"')
open(p, "w", encoding="utf-8").write(s)
print("204j ok")
