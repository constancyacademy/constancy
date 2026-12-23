#!/bin/bash
# • Graphiste · LR3 : passants réalistes (bruts Tripo riggés) → version proche (7 500 triangles, textures 512) avec les gestes des passants du jeu, sous les mêmes noms de clips que le jeu (animHuman et setClip les jouent sans changement)
# usage : passants.sh [clés…]
cd /home/user/t
CL='Idle_Loop=Idle_Loop~+;Walk_Loop=Walk_Loop!~+;Jog_Fwd_Loop=Jog_Fwd_Loop!~+;Sprint_Loop=Sprint_Loop!~+;Idle_Talking_Loop=Idle_Talking_Loop~+;Phone_Loop=Talking_On_Phone@5-9~'
KS="$@"; [ -z "$KS" ] && KS="pm6 pm5 pm4 pm3 pm2 pm1 pf6 pf3 pf2 pf1 pf4 pf5"
for k in $KS; do
  node pipe/geste.mjs w6/raw/chef_anime32.glb w10/raw/$k.glb w10/p/$k.glb --clips "" --source2 /tmp/anims_jeu.gltf --json /home/user/constancy/assets/anims_mixamo.json --clips2 "$CL" --doigts 0 --tris ${TRIS:-7500} --tex 512 2>&1 | tail -1 | python3 -c "
import json,sys
t=sys.stdin.read()
try:
    r=json.loads(t); print('$k', r['octets'], len(r['clips']), ' '.join(c['nom'] for c in r['clips']), flush=True)
except Exception as e: print('$k ERREUR', t[:400], flush=True)"
done
