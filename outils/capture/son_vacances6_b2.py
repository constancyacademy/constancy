import numpy as np, scipy.signal as ss, soundfile as sf, sys
sr=48000; D=7.2; HIT=float(sys.argv[1]); END=3.7
rng=np.random.default_rng(7)
x=np.zeros((int(D*sr),2))
# coup de batte : bruit bref filtré + petit corps grave
n=int(0.09*sr); t=np.arange(n)/sr
cr=rng.standard_normal(n)*np.exp(-t/0.012)
b,a=ss.butter(2,[1500,5200],'band',fs=sr); cr=ss.lfilter(b,a,cr)
cr+=0.6*np.sin(2*np.pi*420*t)*np.exp(-t/0.02)
cr/=np.abs(cr).max(); i0=int(HIT*sr)
for c in range(2): x[i0:i0+n,c]+=0.55*cr
# foule qui se lève : bruit rosé passe-bande 650 Hz, montée 0,35 s, tenue, fondu avant la coupe
m=int((END-HIT)*sr); t=np.arange(m)/sr
for c in range(2):
  w=rng.standard_normal(m); w=np.convolve(w,np.ones(6)/6,'same')
  b,a=ss.butter(2,[350,1800],'band',fs=sr); w=ss.lfilter(b,a,w)
  env=np.minimum(1,t/0.35)*np.exp(-np.maximum(0,t-0.6)/1.4)
  fo=np.clip((END-HIT-t)/0.25,0,1); fo=np.sin(fo*np.pi/2)
  w=w/np.abs(w).max()*env*fo
  x[i0+int(0.05*sr):i0+int(0.05*sr)+m,c]+=0.32*w[:len(x)-i0-int(0.05*sr)]
sf.write('/root/w/j6/a/sfx.wav',x,sr)
