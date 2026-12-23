# Réemballe tous les modèles allégés (texture WebP, comme les modèles déjà dans le jeu) et écrit la table de mesures complète.
# usage : packall.py [clés...]   (sans clé : tout)   → opt/final/<clé>.glb + opt/final/mesures_tout.tsv
import json, struct, subprocess, sys, os
T = '/home/user/t'
def info(f):
    b = open(f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); tris = verts = 0
    for m in j.get('meshes', []):
        for p in m['primitives']:
            tris += j['accessors'][p['indices']]['count'] // 3; verts += j['accessors'][p['attributes']['POSITION']]['count']
    return tris, verts, len(b)
rows = [l.rstrip('\n').split('\t') for l in open(f'{T}/pipe/modeles.tsv', encoding='utf-8') if l.strip() and not l.startswith('#')]
keys = set(sys.argv[1:])
out = []
for c in rows:
    k, tex, q = c[0], int(c[2]), int(c[9])
    bk, fin, raw = f'{T}/opt/{k}_bk.glb', f'{T}/opt/final/{k}.glb', f'{T}/raw/{k}.glb'
    if not os.path.exists(bk): print('MANQUE', k, file=sys.stderr); continue
    if not keys or k in keys:
        r = subprocess.run(['node', f'{T}/pipe/opt.mjs', bk, fin, '--tris', '999999', '--mode', 'tex', '--tex', str(tex), '--q', str(q), '--fmt', 'webp'], capture_output=True, text=True, cwd=T)
        if r.returncode: print('ECHEC', k, r.stderr[-300:], file=sys.stderr); continue
    rt, rv, rb = info(raw); ft, fv, fb = info(fin)
    out.append('\t'.join(map(str, [k, rt, ft, fv, tex, rb, fb, c[12], c[8]])))
open(f'{T}/opt/final/mesures_tout.tsv', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(out), 'modèles', sum(int(l.split('\t')[6]) for l in out), 'octets au total')
