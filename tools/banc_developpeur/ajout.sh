#!/bin/bash
# ajoute les lots neufs sur $1 -> $2
set -e; cd /home/user/constancy; cp "$1" "$2"
for x in patch_v310_323_apparitions patch_physique_herbe patch_physique_apparitions patch_graphiste_m3d_lp1 patch_graphiste_m3d_lt1; do echo "== $x"; python3 tools/$x.py "$2"; done
