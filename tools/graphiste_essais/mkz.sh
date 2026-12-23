# page de test du lot M3D : mkt.sh + accès aux objets internes utiles (jamais publié)
# usage : sh mkz.sh <index source> <page de sortie>   (à lancer depuis le dossier de la page, qui contient assets et node_modules)
sh /home/user/constancy/tests/mkt.sh "$1" "$2"
python3 - "$2" <<'PY'
import sys
p=sys.argv[1]; s=open(p).read(); a='window.__W = () => ({'
assert s.count(a)==1
z='window.__Z = () => ({ renderer, scene, camera, G, P, PROPC, ZONES, LM, LM_BLOCKS, BLOCK_BOXES, renderFrame0, updateCamera, addProp, collideProps, bC, bMin, bMax, rc, M3D: typeof M3D !== "undefined" ? M3D : null, LP1: typeof LP1 !== "undefined" ? LP1 : null, LT1: typeof LT1 !== "undefined" ? LT1 : null, CAFES, LIFEG, nightK: () => nightK, PHONE });\n'
s=s.replace(a,z+a)
open(p,'w').write(s)
PY
