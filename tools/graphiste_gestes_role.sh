#!/bin/bash
# • Graphiste · Recette des gestes par rôle (établi du Graphiste : Les chemins w6/… et pipe/… sont ceux de son atelier, l'outil est tools/graphiste_geste.mjs)
# Source 1 : « • Personnage · Chef cuisinier avec 27 gestes [23.12.2026].glb » (bruts du Contexte) · Source 2 : assets/anims.json copié en .gltf, avec assets/anims_mixamo.json
cd /home/user/t
SRC=w6/raw/chef_anime27.glb
: ${TALKIE:='The character stands still and holds@0.8-3.4~'} ${HOSE:='The character stands upright@1.5-4.9~'} ${STOP:='The character stands still with@0.3-3.7'}
BASE='greet_big=cheer@1.5-5.1!~;jump=The character stands in place and waves@0.6-1.9!~^0.32;take_box=The character steps forward@0-2.6;dance=dance_03@0-4.8!~;defeat=complain_01@0.8-5.2!~;thumb=agree@0.5-3.9*D'
WATCH='watch=The character stands in place, raises the left@0-2.7'
PHOTO='photo=The character stands in place, raises a photo~'
role1() { case $1 in chef|grandpa|bride) echo "$BASE;$WATCH";; tourist) echo "$BASE;$WATCH;$PHOTO";; photo) echo "$BASE;$PHOTO";;
  depotboss|dispatch) echo "$BASE;talkie=${TALKIE};wait=wait~";;
  crewchef|crewbig|crewf) echo "$BASE;start=The character stands in place as a race@1.4-4.2;arms=fold_arms@4-8~";;
  fire) echo "$BASE;hose=${HOSE}";; cop) echo "$BASE;stop=${STOP};write=The character stands in place, holds a small@0-4~";; *) echo "$BASE";; esac; }
COM='idle=Idle_Loop~+;walk=Walk_Loop!~+'
role2() { case $1 in depotboss|dispatch) echo "$COM;talk=Idle_Talking_Loop~+";; medicf|medicm) echo "$COM;run=Jog_Fwd_Loop!~+;push=Push_Loop!~+";; fire) echo "$COM;run=Jog_Fwd_Loop!~+";; *) echo "$COM";; esac; }
OUT=${OUT:-w6/p3}; OUTL=${OUTL:-w6/leger4}; mkdir -p $OUT $OUTL
KS="$@"; [ -z "$KS" ] && KS=$(cut -f1 w6/persos.tsv)
for k in $KS; do raw=$(awk -F'\t' -v k=$k '$1==k{print $2}' w6/persos.tsv)
  node pipe/geste.mjs $SRC "w6/raw/• Personnage · $raw [22.12.2026].glb" $OUT/$k.glb --clips "$(role1 $k)" --source2 /tmp/anims_jeu.gltf --json /home/user/constancy/assets/anims_mixamo.json --clips2 "$(role2 $k)" --doigts 0 --tris 7500 --tex 512 2>&1 | tail -1 | python3 -c "
import json,sys
r=json.loads(sys.stdin.read()); print('$k', r['octets'], len(r['clips']), ' '.join(c['nom'] for c in r['clips']))"
  case $k in chef|grandpa|bride|tourist) node pipe/geste.mjs $SRC "w6/raw/• Personnage · $raw [22.12.2026].glb" $OUTL/$k.glb --clips "$(role1 $k)" --source2 /tmp/anims_jeu.gltf --json /home/user/constancy/assets/anims_mixamo.json --clips2 "$(role2 $k)" --doigts 0 --tris 3000 --tex 256 --couleur 1 2>&1 | tail -1 | python3 -c "
import json,sys
r=json.loads(sys.stdin.read()); print('$k léger', r['octets'], len(r['clips']))";; esac
done
