# • Graphiste · accessoire tenu en main : met un modèle allégé à l'échelle réelle, origine à la prise, face vers +Z, sans toucher au maillage (seul le nœud change)
# usage : python prop_norm.py entrée.glb sortie.glb --origine x,y,z (repère du brut) --echelle s --lacet degrés
import sys, json, struct, math, argparse
ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('dst'); ap.add_argument('--origine', default='0,0,0'); ap.add_argument('--echelle', type=float, default=1.0); ap.add_argument('--lacet', type=float, default=0.0); ap.add_argument('--nom', default='accessoire')
a = ap.parse_args(); b = open(a.src, 'rb').read(); jl = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + jl]); rest = b[20 + jl:]
n = j['nodes'][j['scenes'][j.get('scene', 0)]['nodes'][0]]; assert 'matrix' not in n and 'rotation' not in n and 'mesh' in n, n
t0 = n.get('translation', [0, 0, 0]); s0 = n.get('scale', [1, 1, 1]); assert abs(s0[0] - s0[1]) < 1e-6 and abs(s0[0] - s0[2]) < 1e-6
o = [float(x) for x in a.origine.split(',')]; th = math.radians(a.lacet); c, s = math.cos(th), math.sin(th)
d = [t0[i] - o[i] for i in range(3)]; r = [d[0] * c + d[2] * s, d[1], -d[0] * s + d[2] * c]
n['translation'] = [round(a.echelle * x, 6) for x in r]; n['rotation'] = [0, round(math.sin(th / 2), 6), 0, round(math.cos(th / 2), 6)]; n['scale'] = [round(a.echelle * s0[0], 6)] * 3; n['name'] = a.nom
js = json.dumps(j, separators=(',', ':'), ensure_ascii=False).encode(); js += b' ' * ((4 - len(js) % 4) % 4)
out = b'glTF' + struct.pack('<II', 2, 12 + 8 + len(js) + len(rest)) + struct.pack('<I', len(js)) + b'JSON' + js + rest
open(a.dst, 'wb').write(out); print(a.dst, len(out), n['translation'], n['rotation'], n['scale'])
