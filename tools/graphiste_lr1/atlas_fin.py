# planche de passants : couleur prolongée hors des silhouettes (pas de liseré sombre), WebP avec transparence
import sys, numpy as np, cv2
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
im = np.array(Image.open(src).convert('RGBA')); a = im[..., 3]; rgb = im[..., :3].astype(np.float32); known = a > 128
col = np.where(known[..., None], rgb, 0); k = known.astype(np.float32)
for _ in range(6):
    s = cv2.blur(col * 1.0, (3, 3)); w = cv2.blur(k, (3, 3)); fill = s / np.maximum(w[..., None], 1e-6)
    newk = (w > 0.01); col = np.where(known[..., None], col, np.where(newk[..., None], fill, 0)); col = np.where(k[..., None] > 0, col, col); k = np.maximum(k, newk.astype(np.float32)); known = k > 0
out = np.dstack([np.clip(col, 0, 255).astype(np.uint8), a])
Image.fromarray(out, 'RGBA').save(dst, 'WEBP', quality=86, method=6, exact=True)
print(dst, out.shape)
