#!/bin/bash
# cuit tous les modèles d'un lot de pipe/modeles.tsv, un par un : vague.sh LOT [clés...]  → opt/final/mesures_v<LOT>.tsv (même forme que mesures_tout.tsv)
cd /home/user/t; lot=$1; shift; out=opt/final/mesures_v$lot.tsv; : > opt/final/erreurs_v$lot.log
if [ $# -gt 0 ]; then keys="$*"; else keys=$(awk -F'\t' -v l=$lot '!/^#/ && $13==l {print $1}' pipe/modeles.tsv); fi
for k in $keys; do
  grep -q "^$k	" $out 2>/dev/null && continue
  row=$(awk -F'\t' -v k=$k '$1==k' pipe/modeles.tsv | tail -1); IFS=$'\t' read -r key tris tex rel sm cr ms mt name q mc rc lt sp pj tr th <<< "$row"
  line=$(bash pipe/one.sh $key $tris $tex $rel $sm $cr $ms $mt $q $mc $rc ${sp:-0} ${pj:-0} ${tr:-0} ${th:-0} 2>> opt/final/erreurs_v$lot.log)
  IFS=$'\t' read -r a tb t v tx ro fo er il <<< "$line"
  if [ -s opt/final/$k.glb ] && [ -n "$t" ]; then printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$k" "$tb" "$t" "$v" "$tx" "$ro" "$fo" "$lt" "$name" >> $out; else echo "ÉCHEC $k : $line" >> opt/final/erreurs_v$lot.log; fi
done
echo fini > opt/final/fini_v$lot.txt
