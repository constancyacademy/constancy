# attend la fin d'un plan puis encode, ombre, rendu : enc2.sh 15G 160 15
k=$1; n=$2; r=$3; cd /root/w/n36/f; S=/root/monteur/src
while [ $(ls ${k}_*.png | wc -l) -lt $n ] || pgrep -f "ep36.py.*$k" >/dev/null; do sleep 2; done; sleep 1
b=$S/l${k:0:2}_${k:2:1}; ffmpeg -nostdin -v error -y -framerate 60 -i ${k}_%03d.png -c:v libx264 -preset fast -crf 12 -pix_fmt yuv420p /root/w/n36/m/$k.mp4 || exit 1
mkdir -p $S/avant; mv ${b}_*.mp4 $S/avant/ 2>/dev/null; mv $b.mp4 $S/avant/l${k}_V1.mp4; mv /root/w/n36/m/$k.mp4 $b.mp4
cd /root/w/n36; python3 /root/rushes/outils/serie/ombre.py $k; mkdir -p /root/monteur/out/avant
for s in q jeu yt; do [ -f /root/monteur/out/avant/reel_livraison${r}_b1_V1_$s.mp4 ] || cp /root/monteur/out/reel_livraison${r}_b1_$s.mp4 /root/monteur/out/avant/reel_livraison${r}_b1_V1_$s.mp4; done
python3 /root/rushes/outils/serie/film.py spec$r.json && echo FINI $r
