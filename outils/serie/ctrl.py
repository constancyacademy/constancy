# ctrl.py <id> : durée, débit, son, sol brûlé (max par image), planche toutes les 0,5 s dans /tmp/ctrl_<id>.jpg
import subprocess as sp,sys,re,numpy as np
i=sys.argv[1]; F=f'/root/monteur/out/reel_{i}_q.mp4'
print(sp.run(['ffprobe','-v','error','-show_entries','format=duration,bit_rate','-of','csv=p=0',F],capture_output=True,text=True).stdout.strip())
e=sp.run(['ffmpeg','-nostats','-hide_banner','-i',F,'-af','ebur128=peak=true:framelog=quiet','-vn','-f','null','-'],capture_output=True,text=True).stderr
print(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1],re.findall(r'Peak:\s+(-?[\d.]+)',e)[-1])
r=sp.run(['ffmpeg','-v','error','-i',F,'-vf','fps=4,scale=270:480,format=gray','-f','rawvideo','-'],capture_output=True).stdout
A=np.frombuffer(r,np.uint8).reshape(-1,480*270); a=(A>225).mean(1)*100; b=(A>250).mean(1)*100
print('brûlé >225 max %.2f à %.2f s · >250 max %.2f à %.2f s'%(a.max(),a.argmax()/4,b.max(),b.argmax()/4))
sp.run(['ffmpeg','-v','error','-y','-i',F,'-vf','fps=2,scale=216:-1,tile=8x4','-frames:v','1',f'/tmp/ctrl_{i}.jpg'])
