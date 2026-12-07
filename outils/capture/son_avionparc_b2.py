# son du réel avionparc_b2 : hélice et moteur 4 cylindres (Doppler, absorption), souffle de passage, insectes, oiseaux, vent, appel lointain d'un dinosaure
import numpy as np, wave, subprocess, sys
from scipy.signal import butter, sosfilt
SR=48000; D=7.1; N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(7)
C1,C2=2.35,4.25; UB0,UC0=0.35,0.65
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=2): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
A=t<C1; B=(t>=C1)&(t<C2); C=t>=C2
U=np.where(A,t,np.where(B,t-C1+UB0,t-C2+UC0))
def dist(U):
  la=28*(U-1.25); dA=np.sqrt(55**2+28.4**2+la**2)
  al=130-40*U; dB=np.sqrt(al**2+18**2+10**2)
  lc=-26*(U-1.6); ac=46+0.012*lc**2; dC=np.sqrt(ac**2+22.4**2+lc**2)
  return np.where(A,dA,np.where(B,dB,dC))
d=dist(U); d2=dist(U+1e-3); vr=-(d2-d)/1e-3   # >0 quand l'avion se rapproche
f0=82*343/(343-np.clip(vr,-80,80))
ph=2*np.pi*np.cumsum(f0)/SR
eng=(np.sign(np.sin(ph))*0.35+np.sin(ph)*0.5+0.35*np.sin(2*ph+0.3)+0.25*np.sin(3*ph)+0.15*np.sin(5*ph))
eng*=(1+0.35*np.sin(ph/2))
rough=bp(rng.standard_normal(N),300,3000,2)*0.5*(0.6+0.4*np.sign(np.sin(ph)))
amp=np.clip(30/d,0,1.4)
x_near=lpf(eng+rough,4500,2); x_far=lpf(eng+rough,900,2)
w=np.clip((d-30)/120,0,1)
plane=(x_near*(1-w)+x_far*w)*amp*0.5
whoosh=bp(rng.standard_normal(N),200,5000,2)*np.exp(-((d-22)/12)**2)*B*0.45
ins=bp(rng.standard_normal(N),4500,8000,2)*(0.5+0.5*np.sin(2*np.pi*23*t)**2)*0.05
wind=lpf(rng.standard_normal(N),400,2)*0.18
birds=np.zeros(N)
for k in range(9):
  a=rng.uniform(0,D-0.3); L=int(0.12*SR); i=int(a*SR); u=np.arange(L)/SR; f=rng.uniform(2600,4200)
  s=np.sin(2*np.pi*(f+900*np.sin(2*np.pi*14*u))*u)*np.sin(np.pi*u/0.12)
  birds[i:i+L]+=s[:max(0,min(L,N-i))]*0.05
roar=np.zeros(N); i=int(4.3*SR); L=int(1.4*SR); u=np.arange(L)/SR
r=(np.sin(2*np.pi*(70+25*np.sin(2*np.pi*1.3*u))*u)+0.4*bp(rng.standard_normal(L),80,500,2))*np.sin(np.pi*u/1.4)**2
roar[i:i+L]+=lpf(r,600,2)[:max(0,min(L,N-i))]*0.22
x=plane+whoosh+ins+wind+birds+roar
for c in (C1,C2):
  k=int((c-0.06)*SR); L=int(0.12*SR); u=np.arange(L)/SR
  x[k:k+L]*=1-0.2*np.sin(np.pi*u/0.12)**2
# raccord de boucle sans clac : fondu croisé de 60 ms début / fin
L=int(0.06*SR); f=np.linspace(0,1,L); x[:L]*=f; x[-L:]*=f[::-1]
x=x/np.max(np.abs(x))*0.8
wv=wave.open('/root/w/vj/ab/raw.wav','wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((x*32767).astype(np.int16).tobytes()); wv.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','/root/w/vj/ab/raw.wav','-af','loudnorm=I=-17:TP=-3:LRA=11,aresample=48000','-ac','2','/root/w/vj/ab/mix.wav'],check=True)
print('ok')
