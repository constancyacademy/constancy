cd /root/w/n24/load; mkdir -p n2; c="-pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
m(){ k=$1; vb=$2; if [ $k = v4 ]; then i="-i son.wav"; a="-c:a aac -b:a 48k -ac 1"; else i=""; a="-an"; fi
ffmpeg -v error -y -i ${k}_src.mp4 -c:v libx264 -profile:v main -preset medium -b:v $vb $c -pass 1 -passlogfile /tmp/h$k -an -f null - </dev/null
ffmpeg -v error -y -i ${k}_src.mp4 $i -c:v libx264 -profile:v main -preset medium -b:v $vb $c -pass 2 -passlogfile /tmp/h$k $a -movflags +faststart n2/$k.mp4 </dev/null; }
w(){ k=$1; if [ $k = v4 ]; then i="-i son.wav"; a="-c:a libopus -b:a 40k -ac 1"; else i=""; a="-an"; fi
v="-c:v libvpx-vp9 -row-mt 1 -tile-columns 2 -threads 4 -deadline good -g 240"
ffmpeg -v error -y -i ${k}_src.mp4 $v -cpu-used 4 -b:v 850k $c -pass 1 -passlogfile /tmp/w$k -an -f null - </dev/null
ffmpeg -v error -y -i ${k}_src.mp4 $i $v -cpu-used 3 -b:v 850k $c -pass 2 -passlogfile /tmp/w$k $a n2/$k.webm </dev/null; }
m v4 850k & m v3 900k & w v4 & w v3 & wait; echo FINI
