# seq.sh plan(a|b|c) dossier : prépare une prise, vraie voiture vérifiée
cd /home/user/ultra; d=$2; for i in $(seq 200); do [ -f $d/READY ] && break; sleep 0.5; done
case $1 in a) R=route; P=prep; F=film0;; b) R=route; P=prepB; F=filmB0;; c) R=route; P=prepC; F=filmC0;; esac
bash f.sh $d 0 init inj $R $P beams clear
for k in 1 2 3 4 5 6; do bash f.sh $d 0 recar carq > /tmp/$d.q; cat /tmp/$d.q; grep -q '^\[6,' /tmp/$d.q && break; sleep 4; done
bash f.sh $d 0 $P beams clear rue$(echo $1 | tr abc ABC) $F libre
