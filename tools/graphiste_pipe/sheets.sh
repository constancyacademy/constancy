#!/bin/bash
# planches avant / après : une image par modèle (brut à gauche, allégé à droite). usage : sheets.sh table.tsv [clés...]
cd /home/user/t
t=${1:-pipe/models.tsv}; shift
if [ $# -gt 0 ]; then printf '%s\n' "$@"; else cut -f1 "$t"; fi | xargs -P 2 -I{} sh -c 'NODE_PATH=/opt/node22/lib/node_modules node vshot.js "raw/{}.glb|opt/final/{}.glb" out/sheets/{}.jpg 35 14 760 400 "&ortho=1&sp=2.5&ty=1.0" > /dev/null 2>&1'
echo fini > out/sheets/fini.txt
