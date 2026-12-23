#!/usr/bin/env python3
# FILE · I8 · Un peu de nuit quand on prend l'avion
# Usage : python3 tools/patch_file_nuit_avion.py index.html
# Demande : Gameplay de Thomas du 21.12 (« un peu de nuit quand on prend l'avion », plus joli avec Noël).
# Après : Au décollage de jour, le ciel glisse en 16 s vers le crépuscule (19h20) : La ville s'allume sous l'avion. Au sol, le jour
# revient en 12 s. Seul le ciel change : L'heure affichée, la journée et les missions ne bougent pas. De nuit, rien ne change.
# Témoin : ?nuitavion=0. 0 dessin de plus, 0 texte neuf.
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "FILE · I8" in s:
    print("I8 : déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('let nightK = 0;\nfunction applySky(h) {', '''let nightK = 0;
/* FILE · I8 (Thomas, 21.12 : « un peu de nuit quand on prend l'avion ») : en vol, le ciel glisse vers le crépuscule, la ville s'allume · l'heure du jeu ne bouge pas · ?nuitavion=0 pour couper */
const FLYN = { on: !/[?&]nuitavion=0\\b/.test(location.search), k: 0 };
function flyHour(h, dt) { if (!FLYN.on) return h; const f = !G.onFoot && G.ride && isPlane(G.ride.kind) && !G.inside && G.car && (G.car.alt || 0) > 12; FLYN.k = clamp(FLYN.k + (f ? dt / 16 : -dt / 12), 0, 1); if (!FLYN.k || h < 6 || h >= 19.33) return h; const e = FLYN.k * FLYN.k * (3 - 2 * FLYN.k); return h + (19.33 - h) * e; }
function applySky(h) {''')
rep('applySky(hourNow()); updateHud(dT6);', 'applySky(flyHour(hourNow(), dT6)); updateHud(dT6);')
open(p, "w", encoding="utf-8").write(s)
print("I8 : posé (2 remplacements) · témoin ?nuitavion=0")
