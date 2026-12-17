set -e
cd /home/user/repo
export NODE_PATH=/home/user/nm/node_modules OUT=/home/user/build/p292.1 GM_ID=752r05rv8w60fmhhl035j1yc5nnd21eo
rm -rf $OUT; mkdir -p $OUT
python3 tools/patch_gx_porte.py index.html index_gx.html
for p in cg dc gj gm gx gp gs kg ng pg y8 itch pk; do echo "== $p"; src=index.html; [ $p = gx ] && src=index_gx.html; python3 tools/mkportail.py $src $p 310.292.1 2>&1 | tail -1; done
[ -n "$GD_ID" ] && { echo "== gd"; python3 tools/mkportail.py index.html gd $(grep -o 'GAME_V = "[0-9.]*"' index.html | grep -o '[0-9.]*') 2>&1 | tail -1; } # V310.292.1 : zip GameDistribution seulement avec GD_ID=<32 caractères>
python3 tools/mk_gm_light.py $OUT/build_gm "$OUT/Constancy · GameMonetize léger · 310.292.1.zip"
unzip -p "$OUT/$(ls $OUT | grep Discord | head -1)" index.html > dc/index.html && echo "dc/index.html à jour" # V310.292.1.1 : le Testeur contrôle dc/index.html
echo FINI
