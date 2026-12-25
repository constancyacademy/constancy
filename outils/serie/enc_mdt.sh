# enc_mdt.sh <id> : aperçu léger MDT
I=/root/monteur/out/reel_$1_q.mp4; O=/root/w/mdt; mkdir -p $O; cd $O
for p in 1 2; do A="-c:a aac -b:a 96k"; T=$O/reel_$1_q.mp4; [ $p = 1 ] && A="-an" && T="-f null /dev/null"
nice ffmpeg -nostdin -v error -y -i $I -vf scale=720:1280,fps=30 -c:v libx264 -preset medium -b:v 1350k -pass $p -passlogfile $O/p$1 -pix_fmt yuv420p -movflags +faststart $A $T; done
ffmpeg -nostdin -v error -y -ss 0.5 -i $I -frames:v 1 -vf scale=360:640 -q:v 5 $O/p_reel_$1_q.jpg; ls -la $O | grep "$1.*\(mp4\|jpg\)"
