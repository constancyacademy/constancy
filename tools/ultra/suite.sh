# suite.sh a|b|c dossier : page déjà préparée, redépart (jusqu'à 4 fois si une voiture du jeu bloque) puis prise
cd /home/user/ultra; case $1 in a) P=film0;F=film2;D=f2;; b) P=filmB0;F=filmB2;D=fb2;; c) P=filmC0;F=filmC2;D=fc2;; esac
for k in 1 2 3 4; do bash f.sh $2 0 graine clear $P libre clear $P libre > $1.out 2>&1; rm -rf $D; bash job.sh $2 $F.js 7000 > t$1.out 2>&1; grep -q fini t$1.out && break; done; echo FIN >> t$1.out
