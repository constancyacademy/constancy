# son du réel avionnuit2_b1 (le vieil avion à hélice rase l'avenue des arches de Noël la nuit) : hélice 4 cylindres avec Doppler sur les vraies distances (3 caméras), souffle du passage au-dessus de la caméra, rumeur de la ville, vent · sans musique ni voix
# usage : python3 son_avionnuit2_b1.py <dossier> -> <dossier>/mix.wav
import numpy as np, wave, subprocess, sys, os
from scipy.signal import butter, sosfilt
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
SR=48000; segs=[(0.0,1.45,0.0,'A'),(1.45,2.9,2.05,'B'),(2.9,5.2,3.3,'C')]; D=5.2; N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(5)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=2): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def plane(T): return np.array([3+0*T,14+np.maximum(0,T-1.6)*7,70-50*T])
def camp(k,T):
  if k=='A': return np.array([0+0*T,1.5+0*T,10+0*T])
  if k=='B': return np.array([-22+0*T,2.5+0*T,-42+3*T])
  p=plane(T); return p+np.array([-5,-5,24])[:,None]
def dist(k,T): return np.linalg.norm(plane(T)-camp(k,T),axis=0)
def PL(k,T,f0b=88):
  d=dist(k,T); d2=dist(k,T+1e-3); vr=-(d2-d)/1e-3
  f0=f0b*343/(343-np.clip(vr,-80,80)); ph=2*np.pi*np.cumsum(f0)/SR
  eng=(np.sign(np.sin(ph))*0.35+np.sin(ph)*0.5+0.35*np.sin(2*ph+0.3)+0.25*np.sin(3*ph)+0.15*np.sin(5*ph))*(1+0.35*np.sin(ph/2))
  rough=bp(rng.standard_normal(N),300,3000,2)*0.5*(0.6+0.4*np.sign(np.sin(ph)))
  amp=np.clip(22/d,0,1.5); w=np.clip((d-25)/120,0,1)
  return (lpf(eng+rough,4500,2)*(1-w)+lpf(eng+rough,900,2)*w)*amp*0.5
def ss(a): a=np.clip(a,0,1); return a*a*(3-2*a)
x=np.zeros(N)
for i,(a,b,r0,k) in enumerate(segs):
  T=t-a+r0; p=PL(k,T); w=ss((t-(a-0.05))/0.1)*(1-ss((t-(b-0.05))/0.1)) if i<len(segs)-1 else ss((t-(a-0.05))/0.1)
  if i==0: w=1-ss((t-(b-0.05))/0.1)
  x+=p*w
dA=dist('A',t); x+=bp(rng.standard_normal(N),200,5000,2)*np.exp(-((t-1.2)/0.2)**2)*0.35
x+=lpf(rng.standard_normal(N),220,2)*0.06+bp(rng.standard_normal(N),400,1400,2)*0.015+lpf(rng.standard_normal(N),380,2)*0.05
L=int(0.015*SR); x[:L]*=np.linspace(0,1,L)
L=int(0.35*SR); x[-L:]*=(np.sin(np.linspace(0,np.pi/2,L))[::-1])
x=x/np.max(np.abs(x))*0.8
wv=wave.open(OUT+'/raw.wav','wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((x*32767).astype(np.int16).tobytes()); wv.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',OUT+'/raw.wav','-af','loudnorm=I=-17:TP=-3:LRA=11,aresample=48000','-ac','2',OUT+'/mix.wav'],check=True)
print('OK dA min %.1f à %.2f s'%(dA.min(),t[dA.argmin()]))
