# son du réel banderole_b1 (l'avion à banderole passe devant la caméra fixe, puis plan large au-dessus de la ville) : hélice et moteur 4 cylindres avec Doppler (distances calculées sur la vraie trajectoire de BANNER), claquement de la banderole, vent d'altitude, rumeur de la ville la nuit · sans musique ni voix
# usage : python3 son_banderole_b1.py <dossier> <coupe> <durée>  -> <dossier>/mix.wav (-17 LUFS, crêtes -3 dB)
import numpy as np, wave, subprocess, sys, os
from scipy.signal import butter, sosfilt
OUT=sys.argv[1]; C1=float(sys.argv[2]); D=float(sys.argv[3]); os.makedirs(OUT,exist_ok=True)
SR=48000; N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(7)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=2): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def PT(a): return np.array([np.cos(a)*736,92+np.sin(a*3)*6,np.sin(a)*576-40])
def NR(a):
  dx=-np.sin(a)*1.15; dz=np.cos(a)*0.9; l=np.hypot(dx,dz); return np.array([dz/l,0,-dx/l])
def cam(ac,off,dh): return PT(ac)+NR(ac)*off+np.array([0,dh,0])
def dist(a0,ac,off,dh,T):
  a=a0+0.055*(T-0.1); P=PT(a); return np.linalg.norm(P-cam(ac,off,dh)[:,None],axis=0)
dA=lambda U: dist(3.545,3.6,36,-5,U)
dE=lambda U: dist(3.92,3.95,95,-12,U)
def PL(df,UU,f0b=86):
  d=df(UU); d2=df(UU+1e-3); vr=-(d2-d)/1e-3
  f0=f0b*343/(343-np.clip(vr,-80,80)); ph=2*np.pi*np.cumsum(f0)/SR
  eng=(np.sign(np.sin(ph))*0.35+np.sin(ph)*0.5+0.35*np.sin(2*ph+0.3)+0.25*np.sin(3*ph)+0.15*np.sin(5*ph))*(1+0.35*np.sin(ph/2))
  rough=bp(rng.standard_normal(N),300,3000,2)*0.5*(0.6+0.4*np.sign(np.sin(ph)))
  amp=np.clip(30/d,0,1.4); w=np.clip((d-30)/120,0,1)
  return (lpf(eng+rough,4500,2)*(1-w)+lpf(eng+rough,900,2)*w)*amp*0.5, d
pA,dAv=PL(dA,t); pE,dEv=PL(dE,t-C1)
def ss(a): a=np.clip(a,0,1); return a*a*(3-2*a)
w=ss((t-(C1-0.06))/0.12); plane=pA*(1-w)+pE*w
# banderole : claquement du tissu quand elle passe près de la caméra (milieu à ~33 m derrière l'avion)
flap=bp(rng.standard_normal(N),150,2500,2)*(1+0.8*np.sign(np.sin(2*np.pi*9*t)))*0.5
dban=np.linalg.norm(PT(3.545+0.055*(t-0.1)-0.05)-cam(3.6,36,-5)[:,None],axis=0)
flap*=np.clip(20/dban,0,1)**1.5*(1-w)*0.5
wind=lpf(rng.standard_normal(N),380,2)*0.10
city=lpf(rng.standard_normal(N),220,2)*0.05+bp(rng.standard_normal(N),500,1500,2)*0.012
x=plane+flap+wind+city
L=int(0.015*SR); x[:L]*=np.linspace(0,1,L)
L=int(0.35*SR); x[-L:]*=(np.sin(np.linspace(0,np.pi/2,L))[::-1])
x=x/np.max(np.abs(x))*0.8
wv=wave.open(OUT+'/raw.wav','wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((x*32767).astype(np.int16).tobytes()); wv.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',OUT+'/raw.wav','-af','loudnorm=I=-17:TP=-3:LRA=11,aresample=48000','-ac','2',OUT+'/mix.wav'],check=True)
print('OK',OUT+'/mix.wav','dA min %.1f à %.2f s'%(dAv.min(),t[dAv.argmin()]))
