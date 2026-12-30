# stop.sh : arrête mes pages (d.js) et leurs navigateurs
for p in $(pgrep -f "^node d.js /home/user/ultra/"); do for c in $(pgrep -P $p); do pkill -9 -P $c; kill -9 $c; done; kill -9 $p; done 2>/dev/null; sleep 1; pgrep -fc "^node d.js" 
