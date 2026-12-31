# mku.sh : fabrique u.html (page d'essai de l'Ultra, jamais publiée) dans le dossier du jeu
cd /home/user/jeu && sh tests/mkt.sh index.html u.html && python3 - <<'PY'
s=open('u.html').read(); a='window.__W = () => ({ SHUT,'; assert s.count(a)==1
s=s.replace(a,'window.__W = () => ({ get winMats() { return winMats; }, LR2, lr2Add, lr2Key, get LR3() { return LR3; }, get TREEHI() { return TREEHI; }, lampPos, LAMPS, CARL, GFX, SNOW, get lampPoolMat() { return lampPoolMat; }, get lampGlowMat() { return lampGlowMat; }, get skyMat() { return skyMat; }, get hemi() { return hemi; }, get sun() { return sun; }, SHUT,'); open('u.html','w').write(s)
PY
