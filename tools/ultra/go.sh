# go.sh plan dossier images... : prépare puis rend des images d'essai
cd /home/user/ultra; . ./still.sh; pl=$1; d=$2; shift 2; bash seq.sh $pl $d > $pl.out 2>&1; S $pl $* > s$pl.js; MAX=600 bash job.sh $d s$pl.js 280 > s$pl.out 2>&1; echo FIN >> s$pl.out
