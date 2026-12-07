# V310.196 · LOT 1 « JEU LANCÉ PLUS VITE SUR TÉLÉPHONE » (Directeur 6/12 8h52 : lots livrables vers 10 s sur téléphone ×4 + 4G)
# Mesure V310.195 (tests/barre_fin.js, CrazyGames, téléphone) : 15,4 Mo avant loadingStop dont 5,4 Mo d'images (54), 4,7 Mo dans 37 images
# de plus de 512 px (ciels 2048, sols 1024, façades 768, vitrines, écrans, panneaux) · sur un écran de téléphone, le jeu réduisait déjà les sols
# à 512 px en les recalculant · ici : chaque image de plus de 512 px a une version téléphone dans assets/m/ (côté le plus long divisé par 2,
# jamais sous 512 px : ciels 1024, sols et façades 512, cockpit 768), fabriquée par tools/mk_mobtex.py · sur téléphone le jeu la prend
# (?hdtex=1 garde les images d'origine) · ordinateur inchangé.
import sys, os, re
P = 'index.html'; s = open(P, encoding='utf-8').read()
names = sorted(f for f in os.listdir('assets/m') if re.search(r'\.(jpe?g|webp|png)$', f))
if not names: sys.exit('assets/m vide : lancer tools/mk_mobtex.py')
a = 'const IMG_FILES = {'
if s.count(a) != 1: sys.exit('ancre IMG_FILES')
code = '/* V310.196 : images allégées sur téléphone (assets/m, tools/mk_mobtex.py) */ const MTEX = new Set(' + repr(names).replace("'", '"') + '); (() => { try { const L0 = THREE.ImageLoader.prototype.load; THREE.ImageLoader.prototype.load = function (u, ...a) { try { if (typeof u === "string" && TOUCH_DEV() && !/[?&]hdtex=1/.test(location.search)) { const n = u.replace(/^(\\.\\/)?assets\\//, ""); if (n !== u && MTEX.has(n)) { u = "assets/m/" + n; MTEX.n = (MTEX.n || 0) + 1; } } } catch (e) {} return L0.call(this, u, ...a); }; } catch (e) {} })();\n'
s = s.replace(a, code + a)
open(P, 'w', encoding='utf-8').write(s); print('V310.196 appliqué ·', len(names), 'images téléphone')
