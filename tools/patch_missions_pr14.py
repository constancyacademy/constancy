#!/usr/bin/env python3
# PR14 · Police de l'inertie adoucie (oui de Thomas du 23.12.2026 à 10h04) : À 1 minute sans bouger, le talkie rappelle le joueur.
#   La police ne vient qu'à 3 minutes, les étoiles suivent au même rythme qu'avant (20 s). ?pr14=0 = police à 1 minute, comme avant.
# usage : python3 tools/patch_missions_pr14.py index.html assets/i18n
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "missions"))
from commun import poser

poser("PR14", "const M14 =", [
    ("""  if (G.idle >= 60 && G.stars === 0) { G.stars = 1; spawnPolice(); help("1 minute sans bouger. La <b>police de l'inertie</b> arrive. Remets-toi en mouvement !", 6); }""",
     """  if (M14) { if (G.idle < 1) G.m14 = 0; else if (G.idle >= 60 && !G.m14 && G.stars === 0) { G.m14 = 1; m14Say("Toujours là ? Bouge un peu, la ville t'attend."); } } /* PR14 : le talkie d'abord, la police à 3 minutes */
  if (G.idle >= (M14 ? 180 : 60) && G.stars === 0) { G.stars = 1; spawnPolice(); help(M14 ? "3 minutes sans bouger. La <b>police de l'inertie</b> arrive. Remets-toi en mouvement !" : "1 minute sans bouger. La <b>police de l'inertie</b> arrive. Remets-toi en mouvement !", 6); }"""),
    ("G.stars < 5 && G.idle >= 60 + G.stars * 20)", "G.stars < 5 && G.idle >= (M14 ? 180 : 60) + G.stars * 20)"),
], js="pr14.js", cles={
    "Toujours là ? Bouge un peu, la ville t'attend.": ("Still there? Get moving, the city is waiting for you.", "Noch da? Beweg dich, die Stadt wartet auf dich.", "¿Sigues ahí? Muévete un poco, la ciudad te espera.", "Ainda aí? Mexa-se um pouco, a cidade espera por você.", "Ты ещё здесь? Двигайся, город ждёт тебя."),
    "Toujours là ?": ("Still there?", "Noch da?", "¿Sigues ahí?", "Ainda aí?", "Ты ещё здесь?"),
    "Bouge un peu, la ville t'attend.": ("Get moving, the city is waiting for you.", "Beweg dich, die Stadt wartet auf dich.", "Muévete un poco, la ciudad te espera.", "Mexa-se um pouco, a cidade espera por você.", "Двигайся, город ждёт тебя."),
    "# minutes sans bouger. La": ("# minutes without moving. The", "# Minuten ohne Bewegung. Die", "# minutos sin moverte. La", "# minutos sem se mexer. A", "# минуты без движения. Едет"),
})
