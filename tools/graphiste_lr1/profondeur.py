# profondeur par boutique (cadre compris), recalée sur la bande entière, puis carte de relief en mètres pour une bande de 5 m
import numpy as np, cv2, sys
from PIL import Image
exec(open('/home/user/t/w10/prof.py').read().split("if __name__")[0].replace("modeles/", "/home/user/t/w10/modeles/"))
A = '/home/user/constancy/assets/'
# x des vitres (texture 1024x512) et limites des boutiques (milieu des piliers)
SH = { 'shopfront1': { 'vit': [(7, 303), (365, 664), (725, 1017)], 'y': (146, 501), 'nom': ['cafe', 'luma', 'sole'] },
       'shopfront2': { 'vit': [(49, 234), (302, 483), (550, 731), (798, 975)], 'y': (142, 481), 'nom': ['varente', 'livoro', 'alterra', 'velox'] } }
def disp(f):
    im = Image.open(A + f + '.jpg').convert('RGB'); W, H = im.size; S = SH[f]; n = len(S['vit'])
    acc = np.zeros((H, W), np.float64); wsum = np.zeros((H, W), np.float64)
    for k, (x0, x1) in enumerate(S['vit']):
        c = (x0 + x1) / 2; half = max(190, (x1 - x0) / 2 + 60); a = int(round(c - half)); b = int(round(c + half))
        # la texture se répète : on prend la fenêtre avec bouclage
        xs = np.arange(a, b) % W; crop = np.asarray(im)[:, xs]; d = prof(Image.fromarray(crop), 518, 518)
        d = cv2.resize(d, (b - a, H), interpolation=cv2.INTER_CUBIC)
        w = np.hanning(b - a + 2)[1:-1][None, :] + 1e-3
        np.add.at(acc, (slice(None), xs), 0); 
        for j, x in enumerate(xs): acc[:, x] += d[:, j] * w[0, j]; wsum[:, x] += w[0, j]
        np.save(f'/home/user/t/w10/d_{S["nom"][k]}.npy', d)
    return acc / np.maximum(wsum, 1e-6)
if __name__ == '__main__':
    for f in SH:
        d = disp(f); np.save(f'/home/user/t/w10/disp_{f}.npy', d.astype(np.float32)); n = (d - d.min()) / (d.max() - d.min())
        Image.fromarray((n * 255).astype(np.uint8)).save(f'/tmp/disp_{f}.png'); print(f, d.shape, d.min(), d.max())
