#!/bin/bash
# tournage 1080x1920 de l'épisode 4, trois démons en parallèle
cd /root/rushes/outils/serie; export W=1080 H=1920 W9=9000; O=/root/w/t46/f3; mkdir -p $O/{a,b,c,d,o}
p(){ JD=$1 PRE=$2 timeout 600 python3 ep46.py $O/$3 $4; }
case $1 in
r1) p r1 270 a citadine:R:72:1; HA=-0.2 HH=100 p r1 531 b citadine:H:82:1; p r1 17 a nacre:R:132:1; RA=-0.34 RR=33 RH=3.2 p r1 270 o citadine:R:80:1;;
r2) p r2 270 a coupe:R:58:1; HA=0.6 HH=100 p r2 531 b coupe:H:82:1; HA=-0.3 HH=102 p r2 149 b nacre:H:138:1;;
r3) p r3 270 a gt:R:58:1; HA=2.6 HH=100 p r3 531 b gt:H:82:1; RR=45 RH=5.4 p r3 287 c nacre:R:92:1;;
esac
case $1 in
r2) p r2 270 a hyper:R:58:1;;
r3) HA=-1.5 HH=100 p r3 531 b hyper:H:82:1; HA=-0.3 HH=122 p r3 379 d nacre:H:64:1;;
esac
echo fini $1
