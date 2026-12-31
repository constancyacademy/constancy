# suite3.sh b|c dossier : reprise de la V4 aux mêmes angles de roue, Ultra seul, page déjà préparée (sortie nb2 / nc2)
cd /home/user/ultra; X=$(echo $1 | tr bc BC);
for k in 1 2 3 4; do bash f.sh $2 0 graine clear film${X}0 libre clear film${X}0 libre roueV4$1 > $1.out 2>&1; rm -rf n${1}2; bash job.sh $2 film${X}3.js 7000 > t$1.out 2>&1; grep -q fini t$1.out && break; done; echo FIN >> t$1.out
