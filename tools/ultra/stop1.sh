# stop1.sh dossier : arrête une seule de mes pages et son navigateur
for p in $(pgrep -f "^node d.js /home/user/ultra/$1"); do for c in $(pgrep -P $p); do pkill -9 -P $c; kill -9 $c; done; kill -9 $p; done 2>/dev/null; sleep 1; pgrep -fa "^node d.js"
