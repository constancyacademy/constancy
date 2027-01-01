# file.sh dossier "options" script1 script2… : relance la page, puis dépose les scripts dans l'ordre une fois la page prête
d=$1; o=$2; shift 2; cd /home/user/ultra; bash dstop.sh $d; rm -rf q_$d; mkdir q_$d; i=10; for s in "$@"; do cp "$s" q_$d/${i}_$(basename "$s"); i=$((i+1)); done; : > $d.log; bash dgo.sh $d 8801 ${LW:-540} ${LH:-960} "$o"; sleep 5
for i in $(seq 250); do grep -qa "LOG PRET" $d.log && break; sleep 2; done; cp q_$d/* $d/
