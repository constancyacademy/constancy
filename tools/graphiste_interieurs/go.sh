cd /home/user/t; curl -s localhost:9001/quit -m 5 >/dev/null; sleep 1; (setsid nohup env DSF=${DSF:-1} node sess.js 9001 v324/ap.html "" ${1:-844} ${2:-390} 1 > /tmp/s1.log 2>&1 &)
for i in $(seq 1 50); do sleep 2; python3 -c "
import sys;sys.path.insert(0,'/home/user/t')
from ev import ev
print(ev('const G=__W().G;return G.car?1:0',9001,3))" 2>/dev/null | grep -q 1 && break; done; sleep ${3:-6}; echo pret $i; head -c 300 /tmp/s1.log
