# monte6.sh [V5] : de dos (dv6), de trois quarts (dv7), de profil (dv8), mention incrustée, film + copie légère de 8 Mo au plus. Les premières images des plans rapprochés sont coupées (une auto d'en face y passe)
V=${1:-V5}; cd /tmp; rm -rf f6; mkdir f6; i=0; for f in $(ls /home/user/ultra/dv6/*.jpg) $(ls /home/user/ultra/dv7/*.jpg | tail -n +11) $(ls /home/user/ultra/dv8/*.jpg | tail -n +${DEB:-14}); do ln -s $f f6/$(printf %04d $i).jpg; i=$((i+1)); done
P="/mnt/project-files/• Prototypes"; N="• Graphiste · Ultra conduit, rue de nuit sous la pluie"
ffmpeg -y -loglevel error -framerate 30 -i f6/%04d.jpg -i /home/user/constancy/tools/ultra/direct/mention.png -filter_complex "[0:v]scale=1080:1920:flags=lanczos[a];[a][1:v]overlay=0:0,format=yuv420p" -c:v libx264 -crf 17 -preset slow -movflags +faststart /tmp/film.mp4
ffmpeg -y -loglevel error -i /tmp/film.mp4 -c:v libx264 -b:v 4700k -maxrate 6500k -bufsize 9000k -preset slow -movflags +faststart /tmp/filml.mp4
cp /tmp/film.mp4 "$P/$N [$V].mp4"; cp /tmp/filml.mp4 "$P/$N [$V, copie légère].mp4"; ls -la "$P" | grep "conduit.*$V"; ffprobe -v error -show_entries format=duration /tmp/film.mp4
