import numpy as np,wave
from scipy.signal import butter,sosfilt
w=wave.open('/tmp/pp.wav'); sr=w.getframerate(); c=w.getnchannels(); x=np.frombuffer(w.readframes(-1),'<i2').reshape(-1,c).astype(float)/32768
if c==1: x=np.repeat(x,2,1)
rng=np.random.default_rng(5); N=len(x)
def boom(t,g,pan=0):
  n=int(1.4*sr); i=int(t*sr); q=np.arange(n)/sr
  s=sosfilt(butter(2,600,'lowpass',fs=sr,output='sos'),rng.standard_normal(n))*2.2*np.exp(-q*5)+0.5*np.sin(2*np.pi*(45+45*np.exp(-q*6))*q)*np.exp(-q*5)
  for k in range(22):
    j=int((0.35+rng.random()*0.8)*sr); s[j:j+300]+=rng.standard_normal(300)*0.14*np.exp(-np.arange(300)/60)
  m=min(n,N-i); x[i:i+m,0]+=s[:m]*g*(1-max(0,pan)); x[i:i+m,1]+=s[:m]*g*(1+min(0,pan))
for t,g,p in ((0.05,.25,-.3),(1.1,.5,-.2),(1.6,.35,-.5),(2.6,.45,.1),(3.2,.35,.2),(5.65,.5,.2),(6.3,.3,0)): boom(t,g,p)
f=int(.01*sr); x[:f]*=np.linspace(0,1,f)[:,None]; f=int(.35*sr); x[-f:]*=np.cos(np.linspace(0,np.pi/2,f))[:,None]
o=wave.open('/tmp/port.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr); x*=0.7/np.abs(x).max(); o.writeframes((x*32767).astype('<i2').tobytes()); o.close()
