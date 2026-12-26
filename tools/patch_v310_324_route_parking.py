#!/usr/bin/env python3
"""V310.324 · Route des Pins : elle passait en pont par-dessus la rampe du parking souterrain du parc et cachait la file d'entrée (vu en images le 24.12.2026, demande de Thomas : « qu'on puisse y rentrer »)
La route contourne la rampe par le sud, au ras du sol, puis reprend son tracé.
Témoin : ?pinsparking=0. Usage : python3 tools/patch_v310_324_route_parking.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "pinsparking" in s:
    print("déjà posé"); sys.exit(0)
a = "[-150, -2578], [-58, -2595], "
assert s.count(a) == 1, s.count(a)
s = s.replace(a, "...(/[?&](pinsparking|parking)=0/.test(location.search) ? [[-150, -2578], [-58, -2595]] : [[-185, -2574], [-120, -2568.5], [-84, -2567.5], [-65, -2570], [-44, -2581], [-12, -2596]]), ")
open(f, "w", encoding="utf-8").write(s)
print("posé")
