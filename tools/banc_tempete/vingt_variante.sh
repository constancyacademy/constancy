export NODE_PATH=/opt/node22/lib/node_modules TXT=1 PORTAIL=y8 LG=en; cd /home/user/w/s; rm -rf /tmp/w/v20v; mkdir -p /tmp/w/v20v/j
j(){ n=$1; shift; { echo "export T=$n SEM=${n//[^0-9]/}"; for a in "$@"; do echo "export ${a%%=*}='${a#*=}'"; done; echo "timeout 400 node m2.js ./trois.js > /tmp/w/v20v/$n 2>&1"; } > /tmp/w/v20v/j/$n.sh; echo /tmp/w/v20v/j/$n.sh; }
N="PAGE=new/t.html PARAMS=&tempete=1&tornade2=1"
{ for i in 1 2 3 4 5; do hz=30; [ $i = 3 ] && hz=13; [ $i -gt 3 ] && hz=8; j pd$i PHONE=1 PORT=1 HZ=$hz $N; j pc$i PHONE=1 HZ=$hz $N; done
for i in 1 2 3 4 5 6 7 8 9 10; do hz=30; [ $i -gt 5 ] && hz=13; [ $i -gt 8 ] && hz=8; j or$i HZ=$hz $N; done
} | xargs -P 4 -n 1 bash
echo FINI
