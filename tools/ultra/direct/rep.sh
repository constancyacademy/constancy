# rep.sh "touches" : répète le trajet sans dessin
sed -i "s#^const T = .*#const T = $1; let n = 0; const log = [];#" e10.js e10r.js; rm -rf dvr dx/*.done; cp e10r.js dx/1_r.js; for i in $(seq 40); do [ -f dx/1_r.js.done ] && break; sleep 2; done; python3 -c "
import json; j=json.load(open('dvr/journal.json'))
for i in list(range(0,len(j),15))+[len(j)-1]: print(i,j[i])
print('chute max', max((round(j[i-1][2]-j[i][2],1),i) for i in range(1,len(j))))"
