# bruitages sapinciel_b1 : vent du piqué (0 → TC), souffle de la voile qui freine (TC → TL), impact sourd à l'atterrissage (TL), carillon du cadeau du jour (TL+0,03), ambiance du parc
import sys,numpy as np,wave
T,TC,TL,out=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
SR=48000; N=int(T*SR); t=np.arange(N)/SR; rng=np.random.default_rng(11)
def lp(x,a): 
  y=np.zeros_like(x); s=0.0
  for i in range(len(x)): s+=a*(x[i]-s); y[i]=s
  return y
def bp(x,lo,hi):
  X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X[(f<lo)|(f>hi)]=0; return np.fft.irfft(X,len(x))
n=rng.standard_normal(N)
wind=bp(n,180,2600)
env=np.where(t<TC,0.55+0.45*(t/TC),np.where(t<TL,np.clip(1-(t-TC)/(TL-TC),0,1)*0.9+0.1,0.0))
flut=1+0.25*np.sin(2*np.pi*13*t)*(t<TL)
wind*=env*flut
whoosh=bp(rng.standard_normal(N),400,5000)*np.exp(-((t-TC)/0.18)**2)*0.9
thud=np.zeros(N); k=t>=TL; u=t[k]-TL
thud[k]=np.sin(2*np.pi*52*u)*np.exp(-u/0.16)*1.8+bp(rng.standard_normal(N),60,900)[k]*np.exp(-u/0.05)*0.8
ch=np.zeros(N); k2=t>=TL+0.03; u2=t[k2]-TL-0.03
for f0,a in ((1318.5,1),(1975.5,0.6),(2637,0.4),(3951,0.2)): ch[k2]+=a*np.sin(2*np.pi*f0*u2)*np.exp(-u2/0.7)
ch*=0.35
amb=bp(rng.standard_normal(N),150,1200)*0.08*(t>=TL)
L=wind+whoosh+thud+ch+amb; R=wind*0.95+whoosh+thud+ch*0.9+amb
m=np.stack([L,R],1); m/=np.abs(m).max()*1.25
with wave.open(out,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32767).astype('<i2').tobytes())
print('ok')
