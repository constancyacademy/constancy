# son du réel avionplage_b1 : hélice et moteur 4 cylindres (Doppler, absorption), vagues, mouettes, vent de mer · sans musique ni voix
# usage : python3 son_avionplage_b1.py <dossier de sortie>  -> <dossier>/mix.wav (5,5 s, -17 LUFS, crêtes -3 dB)
import numpy as np, wave, subprocess, sys, os
from scipy.signal import butter, sosfilt
OUT=sys.argv[1] if len(sys.argv)>1 else '/root/t2/a2aud'; os.makedirs(OUT,exist_ok=True)
SR=48000; D=5.5; N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(11)
C1,C2=1.9,3.5
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=2): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def DA(U): return np.sqrt((22+30*U)**2+(9.7-2.2*np.minimum(1,U/1.8))**2)        # l'avion s'éloigne de la caméra posée sur le sable
def DB(U): return np.sqrt(30**2+5**2)+0*U                                          # caméra qui suit derrière
def DC(U): return np.sqrt(35**2+(12-12*U)**2+12**2)                               # il passe devant la grande roue
def PL(Dfun,UU,f0b=84):
  d=Dfun(UU); d2=Dfun(UU+1e-3); vr=-(d2-d)/1e-3
  f0=f0b*343/(343-np.clip(vr,-80,80))
  ph=2*np.pi*np.cumsum(f0)/SR
  eng=(np.sign(np.sin(ph))*0.35+np.sin(ph)*0.5+0.35*np.sin(2*ph+0.3)+0.25*np.sin(3*ph)+0.15*np.sin(5*ph))
  eng*=(1+0.35*np.sin(ph/2))
  rough=bp(rng.standard_normal(N),300,3000,2)*0.5*(0.6+0.4*np.sign(np.sin(ph)))
  amp=np.clip(30/d,0,1.4)
  x_near=lpf(eng+rough,4500,2); x_far=lpf(eng+rough,900,2)
  w=np.clip((d-30)/120,0,1)
  return (x_near*(1-w)+x_far*w)*amp*0.5
pA=PL(DA,t); pB=PL(DB,t-C1); pC=PL(DC,t-C2)
XF=0.12
def ss(a): a=np.clip(a,0,1); return a*a*(3-2*a)
wB=ss((t-(C1-XF/2))/XF); wC=ss((t-(C2-XF/2))/XF)
plane=pA*(1-wB)+pB*wB*(1-wC)+pC*wC
whoosh=bp(rng.standard_normal(N),200,5000,2)*np.exp(-((t-0.0)/0.35)**2)*0.12
# vagues : bruit grave qui gonfle et retombe (houle de ~2,6 s), écume aiguë sur la retombée
sw=0.55+0.45*np.sin(2*np.pi*t/2.6-1.0)
waves=lpf(rng.standard_normal(N),700,2)*sw*0.20+bp(rng.standard_normal(N),1800,6000,2)*np.clip(np.sin(2*np.pi*t/2.6+0.6),0,1)**3*0.05
wind=lpf(rng.standard_normal(N),300,2)*0.07
gulls=np.zeros(N)
for a in (0.9,2.4,4.3):
  L=int(0.32*SR); i=int(a*SR); u=np.arange(L)/SR; f=1500+700*np.exp(-u/0.08)
  s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*u/0.32)**0.7*(1+0.4*np.sin(2*np.pi*31*u))
  gulls[i:i+L]+=bp(s,900,4500,2)[:max(0,min(L,N-i))]*0.05
x=plane+whoosh+waves+wind+gulls
L=int(0.02*SR); x[:L]*=np.linspace(0,1,L)
L=int(0.3*SR); x[-L:]*=(np.linspace(0,1,L)**1.5)[::-1]
x=x/np.max(np.abs(x))*0.8
wv=wave.open(OUT+'/raw.wav','wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((x*32767).astype(np.int16).tobytes()); wv.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',OUT+'/raw.wav','-af','loudnorm=I=-17:TP=-3:LRA=11,aresample=48000','-ac','2',OUT+'/mix.wav'],check=True)
print('OK',OUT+'/mix.wav')
