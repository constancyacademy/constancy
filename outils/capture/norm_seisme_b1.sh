#!/bin/bash
# norm.sh in.wav out.wav : -18 LUFS, crêtes sous -3 dB
I=$(ffmpeg -v info -i "$1" -af ebur128 -f null - 2>&1 | grep -A3 "Integrated loudness" | grep " I:" | awk '{print $2}')
G=$(python3 -c "print(-16.9-($I))")
ffmpeg -v error -y -i "$1" -af "volume=${G}dB,alimiter=limit=0.56:attack=2:release=60:level=false" -ar 48000 -c:a pcm_s16le "$2"
ffmpeg -v info -i "$2" -af ebur128=peak=true -f null - 2>&1 | grep -A12 Summary | grep -E " I:| LRA:| Peak:"
