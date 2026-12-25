#!/bin/bash
# leger.sh <video> <sortie.mp4> : copie d'affichage pour la conversation (iPhone), 7 Mo visés, 8 Mo au plus, lecture dès le début du téléchargement
set -e
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); K=$(python3 -c "print(int(min(5000,7*8192/float('$D')-128)))"); L=$(mktemp -u)
for p in 1 2; do
  [ $p = 1 ] && S=(-an -f mp4 /dev/null) || S=(-c:a aac -b:a 128k -ar 48000 -ac 2 -movflags +faststart "$2")
  ffmpeg -nostdin -v error -y -i "$1" -vf "scale=1080:1920,fps=30,format=yuv420p" -c:v libx264 -preset slow -profile:v high -level 4.0 -b:v ${K}k -maxrate $((K*3/2))k -bufsize $((K*2))k -g 60 -pass $p -passlogfile $L "${S[@]}"
done
rm -f $L*
O=$(stat -c %s "$2"); [ $O -le 8000000 ] || { echo "TROP LOURD $O"; exit 1; }
python3 - "$2" <<'P'
import sys
d=open(sys.argv[1],'rb').read(); a,b=d.find(b'moov'),d.find(b'mdat'); print('index en tête' if a<b else 'INDEX A LA FIN',round(len(d)/1e6,1),'Mo')
P
