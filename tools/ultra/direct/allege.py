# allege.py : copies des modèles de la rue, sans la carte de matière inutilisée, relief en WebP. Géométrie inchangée.
import json, struct, io, os, sys
from PIL import Image
S, O = '/home/user/ultra/raw/', os.path.dirname(os.path.abspath(__file__)) + '/m/'; os.makedirs(O, exist_ok=True); tot = 0
for n in ['c1','c2','c3','c4','c6','c7'] + ['f%d' % i for i in range(1, 8)] + ['p%d' % i for i in range(1, 15)]:
    b = open(S + n + '.glb', 'rb').read(); L = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20+L]); B = b[28+L:]
    keep = set(); 
    for m in j['materials']:
        p = m.get('pbrMetallicRoughness', {}); p.pop('metallicRoughnessTexture', None); m.pop('occlusionTexture', None); m.pop('emissiveTexture', None); m.pop('extensions', None)
        for t in (p.get('baseColorTexture'), m.get('normalTexture')):
            if t: keep.add(j['textures'][t['index']]['source'])
    iv = {im['bufferView']: i for i, im in enumerate(j['images'])}; out = bytearray(); bv = []
    for k, v in enumerate(j['bufferViews']):
        d = B[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']]
        if k in iv:
            i = iv[k]
            if i not in keep: d = b'\0\0\0\0'
            elif j['images'][i]['mimeType'] == 'image/png' or len(d) > 400000:
                im = Image.open(io.BytesIO(d)); f = io.BytesIO(); im.convert('RGB').save(f, 'WEBP', quality=93, method=6); d = f.getvalue(); j['images'][i]['mimeType'] = 'image/webp'
        while len(out) % 4: out.append(0)
        v['byteOffset'] = len(out); v['byteLength'] = len(d); out += d
    # texture WebP lue comme une image ordinaire par le chargeur du jeu (type MIME seulement)
    j['images'] = [im if i in keep else {**im, 'mimeType': 'image/png'} for i, im in enumerate(j['images'])]; used = {}
    j.pop('extensionsUsed', None); j.pop('extensionsRequired', None)
    while len(out) % 4: out.append(0)
    j['buffers'] = [{'byteLength': len(out)}]; J = json.dumps(j, separators=(',', ':')).encode(); J += b' ' * (-len(J) % 4)
    z = struct.pack('<III', 0x46546C67, 2, 28 + len(J) + len(out)) + struct.pack('<II', len(J), 0x4E4F534A) + J + struct.pack('<II', len(out), 0x004E4942) + bytes(out)
    open(O + n + '.glb', 'wb').write(z); tot += len(z); print(n, len(b)//1000, '->', len(z)//1000)
print('total Mo', tot / 1e6)
