#!/bin/bash
# usage : one.sh clé triangles texture relief lissage pli lissage_reflets métal [qualité JPEG] [métal uniforme] [rugosité uniforme] [arêtes vives en degrés, 0 = non, négatif = faces plates : seules les grandes zones planes prennent leur normale exacte, le reste reste lisse (−60 par défaut pour le mobilier)] [projection le long de la normale, part de la diagonale, 0 = non] [objet rond refait au tour : tolérance du profil, 0 = non] [seul le haut est refait au tour, à partir de cette part de la hauteur (œuf dans son nid) · part négative = coupe plate (cuve sur un châssis) · 0 = tout l'objet]  → opt/final/clé.glb + une ligne de mesures
cd /home/user/t; k=$1; tris=$2; tex=$3; rel=$4; sm=$5; cr=$6; ms=$7; mt=$8; q=${9:-80}; mc=${10:--1}; rc=${11:--1}; sp=${12:-0}; pj=${13:-0}; tr=${14:-0}; th=${15:-0}
samples=1500000; [ "$tex" -ge 1024 ] && samples=3000000
if [ "$tr" != "0" ] && [ "$th" != "0" ]; then  # objet lisse sur un socle touffu (œuf dans son nid) : le haut au tour sur son propre axe, le reste allégé seul avec tout le budget de triangles
  bo=1; case "$th" in -*) bo=0; th=${th#-};; esac  # part négative : coupe plate au lieu du bout rond caché
  g=$(venv/bin/python -I pipe/tour_haut.py raw/$k.glb opt/${k}_tour.glb opt/${k}_reste.glb --haut $th --seg 24 --tol $tr --bout $bo 2>/dev/null | tail -1)
  node pipe/opt.mjs opt/${k}_tour.glb opt/${k}_tg.glb --tris 999999 --mode geo --smooth 0 --crease $cr --split 0 >/dev/null 2>&1
  node pipe/opt.mjs opt/${k}_reste.glb opt/${k}_rg.glb --tris $tris --mode geo --smooth $sm --crease $cr --split $sp >/dev/null 2>&1
  venv/bin/python -I pipe/joint.py opt/${k}_geo.glb opt/${k}_tg.glb opt/${k}_rg.glb >/dev/null 2>&1
elif [ "$tr" != "0" ]; then  # objet rond (silo, citerne) : maillage de révolution relevé sur le brut, le petit relief part dans la texture
  g=$(venv/bin/python -I pipe/tour.py raw/$k.glb opt/${k}_tour.glb --seg 24 --tol $tr --pct 50 2>/dev/null | tail -1)
  node pipe/opt.mjs opt/${k}_tour.glb opt/${k}_geo.glb --tris 999999 --mode geo --smooth 0 --crease $cr --split $sp >/dev/null 2>&1
else
  g=$(node pipe/opt.mjs raw/$k.glb opt/${k}_geo.glb --tris $tris --mode geo --smooth $sm --crease $cr --split $sp 2>/dev/null | tail -1)
fi
b=$(venv/bin/python -I pipe/bake.py raw/$k.glb opt/${k}_geo.glb opt/${k}_bk.glb --tex $tex --samples $samples --relief $rel --msmooth $ms --metal $mt --mconst $mc --rconst $rc --proj $pj 2>/dev/null | tail -1)
f=$(node pipe/opt.mjs opt/${k}_bk.glb opt/final/$k.glb --tris 999999 --mode tex --tex $tex --q $q 2>/dev/null | tail -1)
raw_o=$(stat -Lc %s raw/$k.glb); fin_o=$(stat -c %s opt/final/$k.glb)
echo "$k	$(echo "$g" | grep -o '"triangles_brut":[0-9]*' | cut -d: -f2)	$(echo "$f" | grep -o '"triangles":[0-9]*' | cut -d: -f2)	$(echo "$f" | grep -o '"sommets":[0-9]*' | cut -d: -f2)	$tex	$raw_o	$fin_o	$(echo "$g" | grep -o '"erreur":[0-9.]*' | cut -d: -f2)	$(echo "$b" | grep -o '"ilots": [0-9]*' | cut -d' ' -f2)"
