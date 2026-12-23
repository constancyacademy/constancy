#!/bin/bash
# livrer.sh <id_ver> <fichier message>
N=$1; cd ~/medias; git fetch -q --depth 5 origin medias; git reset -q --hard FETCH_HEAD; mkdir -p media/b4; if git cat-file -e FETCH_HEAD:media/b4/reel_${N}_q.mp4 2>/dev/null; then echo "EXISTE DEJA $N"; exit 1; fi
cp /root/monteur/out/reel_${N}_{jeu,q,yt}.mp4 /root/monteur/cov/out/cover_reel_$N.png media/b4/; cp /root/w/tk/tiktok_cover_$N.png media/b4/
F="media/b4/reel_${N}_jeu.mp4 media/b4/reel_${N}_q.mp4 media/b4/reel_${N}_yt.mp4 media/b4/cover_reel_$N.png media/b4/tiktok_cover_$N.png"
git config user.name "Monteur Constancy"; git config user.email "monteur@constancy.fr"
git add --sparse $F && git status --short | head && git commit -q -F "$2" -- $F && git push -q origin HEAD:medias && git log -1 --stat --format='%h %s' | cut -c1-160
