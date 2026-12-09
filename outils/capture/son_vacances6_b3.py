# vacances6_b3 : ambiance du Constancy Club sous le plan 2 (basses étouffées à 126 BPM + foule qui danse), fondus aux coupes
import numpy as np, scipy.signal as ss, soundfile as sf, sys
sr=48000; D=7.2; A=float(sys.argv[1]); B=float(sys.argv[2]); out=sys.argv[3]
rng=np.random.default_rng(11); x=np.zeros((int(D*sr),2))
n=int(0.22*sr); t=np.arange(n)/sr
f=55+90*np.exp(-t/0.03); kick=np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t/0.09)
b,a=ss.butter(2,180,'low',fs=sr); kick=ss.lfilter(b,a,kick); kick/=np.abs(kick).max()
bt=A+0.03
while bt<B-0.05:
  i=int(bt*sr); m=min(n,len(x)-i)
  for c in range(2): x[i:i+m,c]+=0.9*kick[:m]
  bt+=60/126
m=int((B-A)*sr); tt=np.arange(m)/sr
for c in range(2):
  w=rng.standard_normal(m); b,a=ss.butter(2,[300,2200],'band',fs=sr); w=ss.lfilter(b,a,w); w/=np.abs(w).max()
  x[int(A*sr):int(A*sr)+m,c]+=0.18*w
env=np.ones(len(x)); i0,i1=int(A*sr),int(B*sr); fd=int(0.06*sr)
env[:i0]=0; env[i1:]=0; env[i0:i0+fd]=np.linspace(0,1,fd); env[i1-fd:i1]=np.linspace(1,0,fd)
x*=env[:,None]; x/=np.abs(x).max()
sf.write(out,x*0.5,sr)
