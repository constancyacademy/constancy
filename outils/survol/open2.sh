# fmt daemon n every out
cd /root/w/n24; export DTP=840 PXZ=${XZ:-0.6,-87.6} PE=${PE:-0.4,1.6} PA=${PA:-1.0} PLC=${PLC:-"2.2+1.4*e"} PH=${PH:-0.62} PK=${PK:-'[[0,1.1,-0.5,0.5,1]]'} PLB=${PLB:--0.1} SV=3
if [ $1 = L ]; then PLEIN=1 W=${W:-1920} H=${H:-1080} PCAM=${PC:-7.0,0.5,40,2.2} JD=$2 python3 hv.py $5 Phn:$3:$4; else W=${W:-1080} H=${H:-1620} PCAM=${PC:-8.6,0.5,42,5.0} JD=$2 python3 hv.py $5 Phn:$3:$4; fi
