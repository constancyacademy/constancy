# après na2 : plan B sur une page neuve
cd /home/user/ultra; until grep -q FIN ta.out 2>/dev/null; do sleep 3; done; grep -q fini ta.out || exit 1; sleep 8
bash stop1.sh j3; bash boot.sh j3 8767; bash seq.sh b j3 > b0.out 2>&1; bash suite3.sh b j3
