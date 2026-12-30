# tourne.sh a|b|c dossier : prépare une page neuve puis filme la prise entière
cd /home/user/ultra; bash seq.sh $1 $2 > $1.out 2>&1; bash suite.sh $1 $2
