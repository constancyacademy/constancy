import sys,subprocess,numpy as np
from scipy.signal import butter,sosfilt
SR=48000
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
b=sosfilt(butter(4,[2000,8000],btype='band',fs=SR,output='sos'),a)
t0,t1=float(sys.argv[2]),float(sys.argv[3]); fr=int(0.02*SR)
out=[]
for i in range(int(t0*SR),int(t1*SR),fr):
  out.append('%.2f:%.0f'%(i/SR,20*np.log10(np.sqrt((b[i:i+fr]**2).mean())+1e-9)))
print(' '.join(out))
