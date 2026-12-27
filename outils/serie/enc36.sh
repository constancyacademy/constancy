# encode chaque plan complet puis retire ses images (dossier de travail du lot seulement)
cd /root/w/n36/f || exit 1
for i in $(seq 1 200); do reste=0
while read k n; do o=/root/monteur/src/l${k:0:2}_${k:2:1}.mp4; [ -f $o ] && continue; reste=1; c=$(ls ${k}_*.png 2>/dev/null | wc -l)
 if [ $c -ge $n ]; then sleep 2; ffmpeg -nostdin -v error -y -framerate 60 -i ${k}_%03d.png -c:v libx264 -preset fast -crf 12 -pix_fmt yuv420p /root/w/n36/m/$k.mp4 && mv /root/w/n36/m/$k.mp4 $o && find /root/w/n36/f -name "${k}_*.png" -delete && echo "encodé $k $c"; fi; done <<L
15A 190
15B 150
15C 145
15D 135
15E 175
15F 140
15G 160
16A 185
16B 160
16C 185
16D 160
16E 150
16F 160
17A 190
17B 150
17C 150
17D 165
17E 185
17F 165
18A 190
18B 150
18C 145
18D 170
18E 170
18F 185
L
[ $reste = 0 ] && echo FINI && break; sleep 30; done
