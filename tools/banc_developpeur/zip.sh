#!/bin/bash
# zip.sh <dossier de la version> <numéro> <sortie>
D=$1 V=$2 OUT=$3; cd $D; export NODE_PATH=/home/user/nm/node_modules OUT GM_ID=752r05rv8w60fmhhl035j1yc5nnd21eo PYTHONDONTWRITEBYTECODE=1
rm -rf $OUT; mkdir -p $OUT; python3 tools/patch_v310_266_1_numero.py index.html index.html $V; python3 tools/patch_gx_porte.py index.html index_gx.html
one() { src=index.html; [ $1 = gx ] && src=index_gx.html; python3 tools/mkportail.py $src $1 $V > $OUT/$1.log 2>&1 && echo "$1 $(tail -1 $OUT/$1.log | cut -c1-150)" || { echo "ECHEC $1"; tail -3 $OUT/$1.log; }; }
export -f one; export V; printf '%s\n' cg dc gj gm gx gp gs kg ng pg y8 itch pk | xargs -P 4 -I{} bash -c 'one {}'
python3 tools/mk_gm_light.py $OUT/build_gm "$OUT/Constancy · GameMonetize léger · $V.zip"; rm -f index_gx.html; ls -la $OUT
