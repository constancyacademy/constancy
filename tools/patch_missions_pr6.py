#!/usr/bin/env python3
# PR6 · Page « Records » dans le téléphone du jeu (lot LP) : saut, vitesse, dérapage, vol, série. ?pr6=0 = sans l'icône.
# usage : python3 tools/patch_missions_pr6.py index.html assets/i18n
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "missions"))
from commun import poser

poser("PR6", "const REC =", [
    ('["board", "🏆", "Classement", "linear-gradient(135deg,#f6c945,#ff9f1a)", 0],', '["board", "🏆", "Classement", "linear-gradient(135deg,#f6c945,#ff9f1a)", 0], REC.off ? null : ["records", "🏅", "Records", "linear-gradient(135deg,#ff3ea5,#3de0ff)", 0],'),
    ('else if (k === "board") openBoard();', 'else if (k === "board") openBoard(); else if (k === "records") openRecords();'),
    ("  if (rec) { P.bestJump = dist; P.cash += 100; }", "  if (t > (P.bestAir || 0)) P.bestAir = +t.toFixed(2); /* PR6 : plus long vol */\n  if (rec) { P.bestJump = dist; P.cash += 100; }"),
], js="pr6.js", tics="try { recTick(dt); } catch (e) {}", cles={
    "Records": ("Records", "Rekorde", "Récords", "Recordes", "Рекорды"),
    "Plus grand saut": ("Longest jump", "Weitester Sprung", "Salto más largo", "Maior salto", "Самый длинный прыжок"),
    "Vitesse max": ("Top speed", "Höchsttempo", "Velocidad máxima", "Velocidade máxima", "Макс. скорость"),
    "Plus gros dérapage": ("Biggest drift", "Bester Drift", "Mejor derrape", "Maior drift", "Лучший дрифт"),
    "Plus long vol": ("Longest air time", "Längste Flugzeit", "Más tiempo en el aire", "Mais tempo no ar", "Дольше всего в воздухе"),
    "Meilleure série": ("Best day streak", "Beste Tagesserie", "Mejor racha de días", "Melhor sequência de dias", "Лучшая серия дней"),
    "Bats-les. Ils restent dans ta sauvegarde.": ("Beat them. They stay in your save.", "Schlag sie. Sie bleiben in deinem Spielstand.", "Supéralos. Se quedan en tu partida.", "Supere-os. Eles ficam no seu save.", "Побей их. Они остаются в сохранении."),
    "Bats-les.": ("Beat them.", "Schlag sie.", "Supéralos.", "Supere-os.", "Побей их."),
    "Ils restent dans ta sauvegarde.": ("They stay in your save.", "Sie bleiben in deinem Spielstand.", "Se quedan en tu partida.", "Eles ficam no seu save.", "Они остаются в сохранении."),
})
