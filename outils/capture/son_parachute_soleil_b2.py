import numpy as np, wave
SR=48000; D=8.1; N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(11)
def lp(x,a):
  from scipy.signal import lfilter
  return lfilter([a],[1,-(1-a)],x)
def bp(x,lo,hi):
  from scipy.signal import butter,sosfilt
  return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def env(a,b,fi,fo):
  e=np.zeros(N); m=(t>=a)&(t<b); e[m]=1
  e*=np.clip((t-a)/max(fi,1e-3),0,1)*np.clip((b-t)/max(fo,1e-3),0,1); return e
n1=rng.standard_normal(N); n2=rng.standard_normal(N)
# vent : léger dans l'avion, plus fort sous la voile, bouffées lentes
gust=0.6+0.4*np.sin(2*np.pi*0.37*t+1)*np.sin(2*np.pi*0.11*t+0.3)
wind=bp(n1,250,2200)*gust*(0.35+0.65*np.clip((t-1.8)/0.4,0,1))*0.5
# moteur de l'avion (0-1,8 s) : ronronnement grave avec battement d'hélice
f0=92+3*np.sin(2*np.pi*0.7*t)
ph=2*np.pi*np.cumsum(f0)/SR
eng=(np.sin(ph)+0.5*np.sin(2*ph)+0.3*np.sin(3*ph+0.4))*(0.6+0.4*np.sin(2*np.pi*23*t))*0.22
eng=eng*env(0,2.05,0.05,0.35)
eng+=bp(n2,80,400)*0.25*env(0,2.05,0.05,0.35)
# souffle du saut sur la coupe 1,8 s : balayage de bruit 1,78-2,55 s, éteint avant 2,7 s
u=t-1.15; sw=np.where((u>0)&(u<1.45),np.sin(np.pi*np.clip(u/1.45,0,1))**1.2,0)
whoosh=bp(n2,400,5000)*sw*0.5
# claquement de la voile qui s'ouvre (2,25 s)
k=int(2.25*SR); L=int(0.18*SR); flap=np.zeros(N)
flap[k:k+L]=bp(rng.standard_normal(L),90,900)*np.exp(-np.arange(L)/(0.05*SR))*1.4
sfx=wind+eng+whoosh+flap
# dégage le chuchoté « Constancy dot F R » : -9 dB de 2,8 à 3,8 s, remontée douce
g=np.ones(N); a=10**(-9/20)
g=np.where(t<2.7,1,np.where(t<2.85,1-(1-a)*(t-2.7)/0.15,np.where(t<3.8,a,np.where(t<4.4,a+(1-a)*(t-3.8)/0.6,1))))
sfx*=g
st=np.stack([sfx,sfx*0.97],1)
st/=np.abs(st).max()*1.3
with wave.open('sfx.wav','wb') as w:
  w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes())
print('ok')
