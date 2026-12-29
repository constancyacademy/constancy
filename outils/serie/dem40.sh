# dem.sh <noms…> : relance des démons propres, prêts en 1080x1920
S=/root/rushes/outils/serie; cd /root/cap
for d in $*; do rm -rf $d; mkdir -p $d; VD=/root/vendor nohup setsid node capd_n40.js /root/cap/$d > $d.log 2>&1 </dev/null & done; sleep 45
for d in $*; do (timeout 100 python3 $S/evs.py $d "[innerWidth]" 1000 1800 >/dev/null; echo $d $(timeout 60 python3 $S/evs.py $d "(async()=>{window.dispatchEvent(new Event('resize'));await new Promise(r=>setTimeout(r,1500));return [innerWidth,innerHeight]})()" 1080 1920)) & done; wait
