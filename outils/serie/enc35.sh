# encode chaque plan complet puis retire ses images (dossier de travail du lot seulement)
cd /root/w/n35/f || exit 1
for i in $(seq 1 200); do reste=0
while read k n; do o=/root/monteur/src/l${k:0:2}_${k:2:1}.mp4; [ -f $o ] && continue; reste=1; c=$(ls ${k}_*.png 2>/dev/null | wc -l)
 if [ $c -ge $n ]; then sleep 2; ffmpeg -nostdin -v error -y -framerate 60 -i ${k}_%03d.png -c:v libx264 -preset fast -crf 12 -pix_fmt yuv420p /root/w/n35/m/$k.mp4 && mv /root/w/n35/m/$k.mp4 $o && find /root/w/n35/f -name "${k}_*.png" -delete && echo "encodé $k $c"; fi; done <<L
11A 196
11B 160
11C 184
11D 160
11E 280
14A 184
14B 166
14C 166
14D 132
14E 108
14F 184
12A 184
12D 160
13A 196
13B 108
13C 108
13D 136
13E 184
13F 178
13G 148
12B 148
12C 154
12E 148
12F 178
L
[ $reste = 0 ] && echo FINI && break; sleep 30; done
