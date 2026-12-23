#!/bin/bash
# • Graphiste · personnages : gestes du chef cuisinier (Tripo, 32 gestes) + gestes des passants du jeu, selon le rôle · usage : gestes_role.sh [clés…]
# w6/persos.tsv : clé, nom du brut, nom livré, date du brut (22.12.2026 si absente)
cd /home/user/t
SRC=w6/raw/chef_anime32.glb
: ${TALKIE:='The character stands still and holds@0.8-3.4~'} ${HOSE:='The character stands with feet apart and knees slightly bent, h@0.3-4.7~'} ${STOP:='The character stands still with@0.3-3.7'}
BASE='greet_big=cheer@1.5-5.1!~;jump=The character stands in place and waves@0.6-1.9!~^0.32;take_box=The character steps forward@0-2.6;dance=dance_03@0-4.8!~;defeat=complain_01@0.8-5.2!~;thumb=agree@0.5-3.9*D'
ELEVE=${ELEVE:-'greet_big=cheer@1.5-5.1!~;jump=The character stands in place and waves@0.6-1.9!~^0.32;dance=dance_03@0-4.8!~;laugh=laugh_01@0.4-4.4!~;clap=clap@1-4.6!~;sit=The character sits on a chair with knees bent and feet on t.001@0.3-4.3~;_rire=The character sits on a chair with knees bent and feet on the f@0.3-4.7~'}
WATCH='watch=The character stands in place, raises the left@0-2.7'
PHOTO='photo=The character stands in place, raises a photo~'
role1() { case $1 in chef|grandpa|bride) echo "$BASE;$WATCH";; tourist) echo "$BASE;$WATCH;$PHOTO";; photo) echo "$BASE;$PHOTO";;
  depotboss|dispatch) echo "$BASE;talkie=${TALKIE};wait=wait~";;
  crewchef|crewbig|crewf) echo "$BASE;start=The character stands in place as a race@1.4-4.2;arms=fold_arms@4-8~";;
  fire) echo "$BASE;hose=${HOSE}";; cop) echo "$BASE;stop=${STOP};write=The character stands in place, holds a small@0-4~";; eleve*) echo "$ELEVE";; *) echo "$BASE";; esac; }
COM='idle=Idle_Loop~+;walk=Walk_Loop!~+'
role2() { case $1 in depotboss|dispatch) echo "$COM;talk=Idle_Talking_Loop~+";; medicf|medicm) echo "$COM;run=Jog_Fwd_Loop!~+;push=Push_Loop!~+";; fire) echo "$COM;run=Jog_Fwd_Loop!~+";; josette) echo "$COM;drive=Driving_Loop~;sit=Sitting_Idle_Loop~";; eleve*) echo "$COM;run=Jog_Fwd_Loop!~+";; driver) echo "$COM;phone=Talking_On_Phone@5-9~";; *) echo "$COM";; esac; }
garde() { case $1 in cyclist) echo "${SITHURT:-sit_hurt=The character sits on the ground with the right leg@0.4-4.6~}";; driver) echo "${COLD:-cold=The character stands in place@0.3-4.7!~}";; *) echo "";; esac; }   # gestes créés dans Tripo sur le personnage lui-même
couche() { case $1 in cyclist) echo "lie=idle;lie_thumb=idle|thumb|D";; *) echo "";; esac; }   # gestes joués allongé sur le dos (brancard)
mix() { case $1 in eleve*) echo "sit_clap=sit|clap|debout;sit_cheer=sit|greet_big|debout;sit_laugh=sit|_rire";; cyclist) echo "sit_thumb=sit_hurt|thumb|debout;sit_wave=sit_hurt|greet_big|debout";; *) echo "";; esac; }
OUT=${OUT:-w6/p3}; OUTL=${OUTL:-w6/leger4}; mkdir -p $OUT $OUTL
KS="$@"; [ -z "$KS" ] && KS=$(cut -f1 w6/persos.tsv)
for k in $KS; do raw=$(awk -F'\t' -v k=$k '$1==k{print $2}' w6/persos.tsv); d=$(awk -F'\t' -v k=$k '$1==k{print $4}' w6/persos.tsv); d=${d:-22.12.2026}
  node pipe/geste.mjs $SRC "w6/raw/• Personnage · $raw [$d].glb" $OUT/$k.glb --clips "$(role1 $k)" --source2 /tmp/anims_jeu.gltf --json /home/user/constancy/assets/anims_mixamo.json --clips2 "$(role2 $k)" --mix "$(mix $k)" --garde "$(garde $k)" --couche "$(couche $k)" --doigts 0 --tris ${TRIS:-7500} --tex 512 2>&1 | tail -1 | python3 -c "
import json,sys
r=json.loads(sys.stdin.read()); print('$k', r['octets'], len(r['clips']), ' '.join(c['nom'] for c in r['clips']))"
  case $k in chef|grandpa|bride|tourist|eleve*|cyclist|driver) node pipe/geste.mjs $SRC "w6/raw/• Personnage · $raw [$d].glb" $OUTL/$k.glb --clips "$(role1 $k)" --source2 /tmp/anims_jeu.gltf --json /home/user/constancy/assets/anims_mixamo.json --clips2 "$(role2 $k)" --mix "$(mix $k)" --garde "$(garde $k)" --couche "$(couche $k)" --doigts 0 --tris 3000 --tex 256 --couleur 1 2>&1 | tail -1 | python3 -c "
import json,sys
r=json.loads(sys.stdin.read()); print('$k léger', r['octets'], len(r['clips']))";; esac
done
