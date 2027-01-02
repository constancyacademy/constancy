# construit.sh : refait three_direct.js (moteur.py, puis terser) · three@0.128.0 et terser dans /home/user/npm
cd "$(dirname "$0")"; python3 moteur.py /home/user/npm/node_modules/three/build/three.js /home/user/ultra/three_clair.js && (cd /home/user/npm && node node_modules/terser/bin/terser /home/user/ultra/three_clair.js -c -m --comments '/@license/' -o "$OLDPWD/three_direct.js")
