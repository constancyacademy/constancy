f=/root/monteur/out/reel_livraison$1_b1_q.mp4; bash /root/w/n28/qc.sh $f /tmp/t/x.jpg
ffmpeg -nostdin -v error -y -i $f -vf "fps=1.05,scale=250:-1,tile=8x2" -frames:v 1 /tmp/t/p$1.jpg
python3 - $f <<'P'
import subprocess,numpy as np,sys
p=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",sys.argv[1],"-vf","fps=4,scale=270:480","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
a=np.frombuffer(p,np.uint8).reshape(-1,480,270,3); print([round(float((f.min(2)>225).mean()*100),1) for f in a])
P
