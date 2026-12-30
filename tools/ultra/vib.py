# vib.py fb2 fc2 : tremblement des roues à l'écran et au sol, d'après log.txt de chaque prise
import json, sys
for d in sys.argv[1:]:
    L = [json.loads(l) for l in open(d + '/log.txt') if l.startswith('{')]; L = [r for r in L if r.get('w')]; n = len(L)
    sol = [w[0] for r in L for w in r['w']]; print(d, n, 'images · bas du pneu mm', min(sol), max(sol), '· vitesse', min(r['v'] for r in L), max(r['v'] for r in L))
    for k in range(4):
        y = [r['w'][k][2] for r in L]; j = [abs(y[i-1] - 2*y[i] + y[i+1]) for i in range(1, n-1)]; rel = [r['w'][k][3] - r['w'][k][2] for r in L]; jr = [abs(rel[i-1] - 2*rel[i] + rel[i+1]) for i in range(1, n-1)]
        rot = [L[i+1]['w'][k][4] - L[i]['w'][k][4] for i in range(n-1)]; att = [L[i+1]['v'] / 30 / .384 for i in range(n-1)]; e = max(abs(a - b) / b for a, b in zip(rot, att))
        print('  roue', k, 'secousse verticale max px', round(max(j), 2), '· contre le sol px', round(max(jr), 2), '· écart rotation %', round(100 * e, 2))
