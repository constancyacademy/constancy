# encode les plans complets : enc25.sh
cd /root/w/n25/f
while read k n; do o=/root/monteur/src/l${k:0:1}_${k:1:1}.mp4; c=$(ls ${k}_*.png 2>/dev/null | wc -l); if [ $c -ge $n ] && [ ! -f $o ]; then sleep 1; ffmpeg -nostdin -v error -y -framerate 60 -i ${k}_%03d.png -c:v libx264 -preset fast -crf 12 -pix_fmt yuv420p /tmp/enc_$k.mp4 && mv /tmp/enc_$k.mp4 $o && echo "encodé $k $c"; fi; [ -f $o ] || echo "$k $c/$n"; done <<L
5F 180
5B 156
5C 156
5D 186
5E 84
6A 183
6B 252
6C 159
6D 141
7A 186
7B 174
7C 138
7D 138
7E 66
8A 240
8B 156
8C 162
8D 144
8E 72
L
