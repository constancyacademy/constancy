import subprocess,numpy as np,sys
f,ss=sys.argv[1],sys.argv[2]
p=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',ss,'-i',f,'-vf','fps=4','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
a=np.frombuffer(p,'u1').reshape(-1,1920,1080,3).min(3); c=[(round(float((x>225).mean()*100),1),round(float((x>250).mean()*100),1)) for x in a]; print('max clair',max(x[0] for x in c),'blanc pur',max(x[1] for x in c))
