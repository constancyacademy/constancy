export NODE_PATH=/opt/node22/lib/node_modules; cd /home/user/w/s; mkdir -p /tmp/w/v20; rm -f /tmp/w/v20/*
j(){ n=$1; shift; echo "env T=$n SEM=${n//[^0-9]/} TXT=1 PORTAIL=y8 LG=en $* timeout 240 node m2.js ./trois.js > /tmp/w/v20/$n 2>&1"; }
{ for i in 1 2 3 4 5; do hz=30; [ $i -gt 2 ] && hz=$([ $i = 3 ] && echo 13 || echo 8); j pd$i PHONE=1 PORT=1 HZ=$hz PAGE=new/t.html "PARAMS='&tempete=1'"; j pc$i PHONE=1 HZ=$hz PAGE=new/t.html "PARAMS='&tempete=1'"; done
for i in 1 2 3 4 5 6 7 8 9 10; do hz=30; [ $i -gt 5 ] && hz=$([ $i -lt 9 ] && echo 13 || echo 8); j or$i HZ=$hz PAGE=new/t.html "PARAMS='&tempete=1'"; done
j bpd1 PHONE=1 PORT=1 PAGE=base/t.html; j bpc2 PHONE=1 PAGE=base/t.html; j bor3 PAGE=base/t.html; } | xargs -P 4 -I{} bash -c "{}"
echo FINI
