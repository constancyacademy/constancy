# dstop.sh dossier : arrête seulement ma page dd.js de ce dossier
for p in $(pgrep -f "^node dd.js /home/user/ultra/$1 "); do for c in $(pgrep -P $p); do pkill -9 -P $c; kill -9 $c; done; kill -9 $p; done 2>/dev/null; sleep 1; pgrep -fa "^node dd.js"
