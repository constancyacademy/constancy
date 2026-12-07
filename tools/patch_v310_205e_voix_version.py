#!/usr/bin/env python3
"""V310.205e (expert jeu, 7/12 14h30) · Décision du Directeur (boîte, 7/12 10h15) : le mot « Thomas » n'est plus entendu dans la voix du 1er soir.
La phrase « Je suis Thomas. » est coupée de la voix (assets/voix/prologue_2.mp3, de 0,32 s à 1,47 s, voir COUPE plus bas) et du sous-titre :
la ligne commence maintenant par « C'est moi qui écris ce jeu. ». Clés ajoutées dans les 4 assets/i18n (les anciennes restent, sans effet).
Version envoyée au tableau : 310.205.
Usage (racine du dépôt) : python3 tools/patch_v310_205e_voix_version.py   (s'arrête sans rien écrire si un morceau manque)
COUPE DE LA VOIX (déjà faite dans le dépôt, à refaire seulement depuis l'original de V310.204) :
  ffmpeg -i prologue_2_204.mp3 -filter_complex "[0:a]atrim=start=1.47,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.015[b];aevalsrc=0:d=0.30:s=44100:c=stereo[s];[s][b]concat=n=2:v=0:a=1[o]" -map "[o]" -ar 44100 -ac 2 -b:a 160k assets/voix/prologue_2.mp3
  (8,07 s → 6,90 s · la coupe tombe dans la queue de réverbération à −47 dB, fondu de 15 ms, aucun clic)
"""
import sys, os, json
root = sys.argv[1] if len(sys.argv) > 1 else "."
p = os.path.join(root, "index.html"); s = open(p, encoding="utf-8").read()
R = [('[4.24, 10.16, "Je suis Thoms. C\'est moi qui écris ce jeu. Avant que tout commence, je voulais te dire un mot."]',
      '[4.24, 10.16, "C\'est moi qui écris ce jeu. Avant que tout commence, je voulais te dire un mot."]'),
     ('const GAME_V = "310.204";', 'const GAME_V = "310.205";')]
for a, b in R:
    c = s.count(a)
    if c != 1: sys.exit("ARRÊT index.html : %d occurrence(s) de %s" % (c, a[:80]))
for a, b in R:
    s = s.replace(a, b)
FR = "C'est moi qui écris ce jeu. Avant que tout commence, je voulais te dire un mot."
EN = "I'm the one making this game. Before it all starts, I wanted to say a word."
X = {"es": "Soy quien hace este juego. Antes de que empiece todo, quería decirte algo.",
     "pt": "Sou eu que faço este jogo. Antes de tudo começar, queria dizer uma coisa.",
     "de": "Ich mache dieses Spiel. Bevor alles losgeht, wollte ich ein Wort sagen."}
out = {}
for l in ("en", "es", "pt", "de"):
    f = os.path.join(root, "assets", "i18n", l + ".json"); t = open(f, encoding="utf-8").read(); d = json.loads(t)
    k, v = (FR, EN) if l == "en" else (EN, X[l])
    if k in d: out[f] = t; continue
    t2 = t.rstrip()
    if not t2.endswith("}"): sys.exit("ARRÊT : %s ne finit pas par }" % f)
    t2 = t2[:-1].rstrip() + ",\n  " + json.dumps(k, ensure_ascii=False) + ": " + json.dumps(v, ensure_ascii=False) + "\n}\n"
    if json.loads(t2).get(k) != v: sys.exit("ARRÊT : %s invalide" % f)
    out[f] = t2
open(p, "w", encoding="utf-8").write(s)
for f, t in out.items():
    open(f, "w", encoding="utf-8").write(t)
print("OK V310.205e : sous-titre sans le nom, GAME_V 310.205, 4 fichiers i18n")
